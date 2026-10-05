"""T207: own assumptions on HOW LP2 avoided doubled runes, decided key-free with simulated power.
B1 null-rune insertion: on a would-be doublet the encrypter inserts a filler rune (plaintext waits) -> lag-2 repeats rise.
B2 swap: on a would-be doublet the encrypter swaps the next two plaintext letters -> lag-2 / lag-1 pattern shifts.
B3 shuffled-deck key (each value once per 29 draws, discards draw the next card): weighted lag statistic, sharper than T204-A4.
B4 encryption order = printed reading order, across lines and pages (doublets suppressed equally across line breaks)."""
import sys, csv, math, json; sys.path.insert(0, '/mnt/project-files/lab-architecture')
import numpy as np
from bench import lm, data
v = data.lp2().c; n = len(v); rng = np.random.default_rng(207)
f = np.bincount(v, minlength=29) / n; p0 = float((f ** 2).sum())
def lagr(c, L): return float((c[L:] == c[:-L]).mean() / p0)

def enc_skip(p, keys, q=0.8):
    c = np.zeros(len(p), int); j = 0
    for i, x in enumerate(p):
        while True:
            y = (x + keys[j]) % 29; j += 1
            if i == 0 or y != c[i - 1] or rng.random() > q: break
        c[i] = y
    return c
def enc_null(p, keys, q=0.8):
    out = []; j = 0
    for x in p:
        y = (x + keys[j]) % 29; j += 1
        if out and y == out[-1] and rng.random() < q:
            out.append(int(rng.integers(0, 29)))  # filler
            # re-encrypt the same letter with the next key after the filler
            y = (x + keys[j]) % 29; j += 1
            # (if it still repeats the filler, accept)
        out.append(y)
    return np.array(out[:n])
def enc_swap(p, keys, q=0.8):
    p = list(p); out = []; j = 0; i = 0
    while i < len(p):
        y = (p[i] + keys[j]) % 29
        if out and y == out[-1] and i + 1 < len(p) and rng.random() < q:
            p[i], p[i + 1] = p[i + 1], p[i]; y = (p[i] + keys[j]) % 29
        out.append(y); j += 1; i += 1
    return np.array(out)
res = {}
sims = {nm: [] for nm in ('skip', 'null', 'swap')}
for t in range(20):
    p = lm.heldout_text(n + 500, rng); k = rng.integers(0, 29, 4 * n)
    sims['skip'].append((lagr(enc_skip(p[:n], k), 1), lagr(enc_skip(p[:n], k), 2)))
    sims['null'].append((lagr(enc_null(p, k), 1), lagr(enc_null(p, k), 2)))
    sims['swap'].append((lagr(enc_swap(p[:n], k), 1), lagr(enc_swap(p[:n], k), 2)))
res['B1_B2'] = dict(real=(lagr(v, 1), lagr(v, 2)), **{nm: dict(mean=np.mean(s, 0).tolist(), sd=np.std(s, 0).tolist()) for nm, s in sims.items()})

# B3: weighted deck statistic; weight w_L = (29-L)/29 = chance two runes L apart share a deck block (ignoring drift)
W = {L: (29 - L) / 29 for L in range(2, 29)}
def wstat(c): return sum(W[L] * (float((c[L:] == c[:-L]).sum()) - (len(c) - L) * p0) for L in W)
def deck(m): return np.concatenate([rng.permutation(29) for _ in range(m // 29 + 1)])[:m]
sd_, sr_ = [], []
for t in range(40):
    p = lm.heldout_text(n, rng)
    sd_.append(wstat(enc_skip(p, deck(4 * n)))); sr_.append(wstat(enc_skip(p, rng.integers(0, 29, 4 * n))))
real = wstat(v)
# likelihood ratio with normal fits
def ll(x, m, s): return -0.5 * ((x - m) / s) ** 2 - math.log(s)
res['B3'] = dict(real=real, deck=(float(np.mean(sd_)), float(np.std(sd_))), random=(float(np.mean(sr_)), float(np.std(sr_))),
                 log_LR_random_over_deck=ll(real, np.mean(sr_), np.std(sr_)) - ll(real, np.mean(sd_), np.std(sd_)),
                 power_deck_rejected_at_P01=float(np.mean(np.array(sd_) < np.quantile(sr_, 0.01))))
# B4: reading order fact
line = np.array([r['line_gid'] for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part'] == 'LP2' and r['kind'] == 'rune' and r['solved'] == 'False'])
cr = line[1:] != line[:-1]; d = v[1:] == v[:-1]
res['B4'] = dict(across_lines=f'{int(d[cr].sum())}/{int(cr.sum())}', within=f'{int(d[~cr].sum())}/{int((~cr).sum())}',
                 expected_across_if_no_rule=float(cr.sum() / 29))
json.dump(res, open('/mnt/project-files/lab-architecture/tests/T207/result.json', 'w'), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
