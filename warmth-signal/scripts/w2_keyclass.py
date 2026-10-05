"""W2 key-class meter (key-free, graded): which KIND of source could LP2's key values come from?
A key whose values are not flat (bytes mod 29, digits, letters, text) leaves a shape in the ciphertext: the ciphertext distribution is
the plaintext distribution convolved with the key distribution (and the skip rule on top). For each class we simulate the full
cipher (English letter-spelling plaintext, skip rule q=0.807) and score LP2's ciphertext by log-likelihood ratio against a flat key.
Graded output per class: observed LLR (nats; negative = colder than a flat key), the LLR expected if the class were true, and P."""
import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import data, lm, gp
M = 29; Q = 0.807
rng = np.random.default_rng(240)
L = data.lp2(); C = L.c; N = L.n
P_TRAIN = lm.corpus_stream('2701.txt')          # Moby Dick, letter spelling (closest W3 text)
P_TEST = lm.corpus_stream('1661.txt')           # Holmes for the power simulations

def modvals(lo, hi):   # uniform integers lo..hi, mod 29
    h = np.bincount(np.arange(lo, hi + 1) % M, minlength=M).astype(float); return h / h.sum()
def text_bytes():
    t = ''.join(open('/mnt/project-files/cipher-fingerprint/corpus/' + f, errors='ignore').read()[5000:] for f in ('pp.txt', '2701.txt'))
    return np.frombuffer(t.encode('ascii', 'ignore'), dtype=np.uint8).astype(np.int64)
IID = {
    'flat (true random, floats, big integers)': np.full(M, 1 / M),
    'bytes mod 29 (0-255)': modvals(0, 255),
    'printable ASCII codes mod 29 (32-126)': modvals(32, 126),
    'uppercase ASCII codes mod 29 (65-90)': modvals(65, 90),
    'lowercase ASCII codes mod 29 (97-122)': modvals(97, 122),
    'letter index A-Z (0-25)': modvals(0, 25),
    'hex digit (0-15)': modvals(0, 15),
    'decimal digit (0-9)': modvals(0, 9),
    'two decimal digits mod 29 (00-99)': modvals(0, 99),
    'three decimal digits mod 29 (000-999)': modvals(0, 999),
    'base64 index mod 29 (0-63)': modvals(0, 63),
    'card from 52-card deck mod 29': modvals(0, 51),
    'two dice 6x6 index mod 29 (0-35)': modvals(0, 35),
    'GP prime of a random rune, mod 29': np.bincount(np.array(gp.PRIME) % M, minlength=M) / 29.,
}
SERIAL = {
    'English text as running key (runes)': lambda n, r: P_TEST[(a := int(r.integers(0, max(1, len(P_TEST) - n)))):a + n],
    'English text ASCII bytes mod 29': lambda n, r: (lambda b: b[(a := int(r.integers(0, len(b) - n - 1))):a + n] % M)(TB),
    'GP primes of English runes mod 29': lambda n, r: np.array(gp.PRIME)[P_TEST[(a := int(r.integers(0, len(P_TEST) - min(n, len(P_TEST) - 1)))):a + n]] % M,
}
TB = text_bytes()

def encrypt(p, k, sign):
    out = np.empty(len(p), np.int64); j = 0; last = -1; nk = len(k)
    rnd = rng.random(4 * len(p)); ri = 0
    for i in range(len(p)):
        x = p[i]
        while True:
            kk = k[j % nk]; j += 1
            y = (x + kk) % M if sign == 'vig' else (kk - x) % M if sign == 'beau' else (x - kk) % M
            if y != last: break
            ri += 1
            if rnd[ri] >= Q: break
        out[i] = y; last = y
    return out

def feats(c):   # unigram counts; lag-1 differences excluding 0 (the skip rule's own bin)
    u = np.bincount(c, minlength=M); d = np.bincount((c[1:] - c[:-1]) % M, minlength=M)
    return u, d

def keystream(name, n, r):
    if name in IID: return r.choice(M, size=n, p=IID[name])
    return SERIAL[name](n, r)

def model(name, sign, nsim=600000):
    p = P_TRAIN[:nsim]; c = encrypt(p, keystream(name, int(nsim * 1.2), rng), sign)
    u, d = feats(c)
    pu = (u + 1) / (u + 1).sum(); pd = (d[1:] + 1) / (d[1:] + 1).sum()
    return np.log(pu), np.log(pd)

def llr(c, m, base):
    u, d = feats(c)
    return float((u * (m[0] - base[0])).sum() + (d[1:] * (m[1] - base[1])).sum())

if __name__ == '__main__':
    base = model('flat (true random, floats, big integers)', 'vig', 1500000)
    res = []
    names = (list(IID) + list(SERIAL)) if len(sys.argv) < 2 else list(SERIAL)
    for name in names:
        best = None
        for sign in ('vig', 'beau', 'varb'):
            m = model(name, sign)
            obs = llr(C, m, base)
            if best is None or obs > best['obs']: best = dict(sign=sign, obs=obs, m=m)
        m = best['m']
        # calibration: LLR on LP2-sized samples generated under a flat key (null) and under the class itself (power)
        null, alt = [], []
        for t in range(40):
            a = int(rng.integers(0, len(P_TEST) - N - 1)); p = P_TEST[a:a + N]
            null.append(llr(encrypt(p, rng.integers(0, M, int(N * 1.2)), best['sign']), m, base))
            alt.append(llr(encrypt(p, keystream(name, int(N * 1.2), rng), best['sign']), m, base))
        null, alt = np.array(null), np.array(alt)
        z = (best['obs'] - null.mean()) / (null.std() + 1e-9)
        res.append(dict(cls=name, sign=best['sign'], llr_obs=round(best['obs'], 2), llr_if_true=round(float(alt.mean()), 1),
                        llr_if_flat=round(float(null.mean()), 2), sd_flat=round(float(null.std()), 2), z_vs_flat=round(float(z), 2),
                        separable=bool(alt.mean() - null.mean() > 3 * max(null.std(), alt.std()))))
        print('%-42s %-4s obs %8.2f | if flat %7.2f+-%.2f | if this class %9.1f | z %6.2f %s' % (
            name, best['sign'], best['obs'], null.mean(), null.std(), alt.mean(), z, 'separable' if res[-1]['separable'] else 'NO POWER'), flush=True)
    json.dump(res, open('../results/w2_keyclass%s.json' % ('' if len(sys.argv) < 2 else '_serial'), 'w'), indent=1)
