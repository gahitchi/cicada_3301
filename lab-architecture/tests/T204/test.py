"""T204: five new assumptions about how LP2's skip rule and key were made, each decided key-free from LP2's own runes,
with simulated power (English encrypted under each assumption, same length, same statistic)."""
import sys, csv, math, json, itertools; sys.path.insert(0, '/mnt/project-files/lab-architecture')
import numpy as np
from bench import lm, cipher
R = [r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part'] == 'LP2' and r['kind'] == 'rune' and r['solved'] == 'False']
v = np.array([int(r['value']) for r in R]); n = len(v)
word = np.array([r['word_gid'] for r in R]); line = np.array([r['line_gid'] for r in R]); page = np.array([r['page'] for r in R])
dropc = [i for i in range(n) if R[i]['dropcap'] == 'True']; pages = [i for i in range(n) if i == 0 or page[i] != page[i - 1]]
rng = np.random.default_rng(204); out = {}

def enc(p, keys, escape_fn):
    """additive mod 29; on a would-be doublet, discard the key unless escape_fn(i, k) says keep."""
    c = np.zeros(len(p), int); j = 0
    for i, x in enumerate(p):
        while True:
            y = (x + keys[j]) % 29
            if i == 0 or y != c[i - 1] or escape_fn(i, keys[j]): j += 1; break
            j += 1
        c[i] = y
    return c

# A1: escape decided by position (word / line / page boundary): doublet rate across vs within boundaries
def rates(c, b):
    cr = b[1:] != b[:-1]; d = c[1:] == c[:-1]
    return d[cr].sum(), cr.sum(), d[~cr].sum(), (~cr).sum()
for nm, b in (('word', word), ('line', line), ('page', page)):
    dx, nx, dw, nw = rates(v, b)
    # under "rule applies only within the unit", across-unit doublets occur at 1/29
    lam = nx / 29; p_low = sum(math.exp(-lam) * lam ** k / math.factorial(k) for k in range(dx + 1))
    out['A1_' + nm] = dict(across=f'{dx}/{nx}', within=f'{dw}/{nw}', P_if_rule_within_only=p_low)

# A2: escape only at one or a few special key values -> doublet values follow shifted English
def chi2_doublets(c):
    d = c[1:][c[1:] == c[:-1]]; f = np.bincount(c, minlength=29) / len(c); e = len(d) * f
    return float((((np.bincount(d, minlength=29) - e) ** 2) / e).sum()), len(d)
real_chi, nd = chi2_doublets(v)
pw = {}
for size in (1, 2, 3, 4):
    hits = 0
    for t in range(40):
        E = set(rng.choice(29, size, replace=False).tolist()); p = lm.heldout_text(n, rng)
        c = enc(p, rng.integers(0, 29, 4 * n), lambda i, k: k in E)
        # thin to LP2's doublet count by computing chi2 on a random subset
        d_idx = np.nonzero(c[1:] == c[:-1])[0] + 1
        if len(d_idx) > nd: d_idx = rng.choice(d_idx, nd, replace=False)
        dvals = c[d_idx]; f = np.bincount(c, minlength=29) / n; e = len(dvals) * f
        chi = (((np.bincount(dvals, minlength=29) - e) ** 2) / e).sum()
        hits += chi > 48.3  # chi2 df 28, P 0.01
    pw[size] = hits / 40
out['A2'] = dict(real_chi2=real_chi, doublets=nd, bar_P01=48.3, power_by_number_of_special_values=pw)

# A3: window rule (no repeat within W runes) -> lags 2..W suppressed like lag 1
f = np.bincount(v, minlength=29) / n; p0 = (f ** 2).sum()
lag = {L: (int((v[L:] == v[:-L]).sum()), (n - L) * p0) for L in range(1, 61)}
out['A3'] = dict(lag1_ratio=lag[1][0] / lag[1][1], lag2_ratio=lag[2][0] / lag[2][1], lag3_ratio=lag[3][0] / lag[3][1],
                 lags2_60_z=[round((lag[L][0] - lag[L][1]) / math.sqrt(lag[L][1]), 2) for L in range(2, 61)])

# A4: key drawn from a shuffled deck of 29 (each value once per block of 29 draws)
def deck(m):
    return np.concatenate([rng.permutation(29) for _ in range(m // 29 + 1)])[:m]
def deficit(c):
    return sum(int((c[L:] == c[:-L]).sum()) - (len(c) - L) * p0 for L in range(2, 29))
real_def = deficit(v)
sims_deck = [deficit(enc(lm.heldout_text(n, rng), deck(4 * n), lambda i, k: rng.random() < 0.2)) for _ in range(15)]
sims_rand = [deficit(enc(lm.heldout_text(n, rng), rng.integers(0, 29, 4 * n), lambda i, k: rng.random() < 0.2)) for _ in range(15)]
out['A4'] = dict(real=real_def, deck_mean=float(np.mean(sims_deck)), deck_sd=float(np.std(sims_deck)), random_mean=float(np.mean(sims_rand)), random_sd=float(np.std(sims_rand)))

# A5: the same key stream restarts at every section (drop caps, pages), optionally shifted by a constant per section
W = 30
def sec_stat(c, S):
    t = [np.bincount((c[a:a + W] - c[b:b + W]) % 29, minlength=29).max() for a, b in itertools.combinations(S, 2)]
    return float(np.mean(t))
res = {}
for nm, S in (('drop caps', dropc), ('pages', pages)):
    S = [s for s in S if s + W < n]; real = sec_stat(v, S)
    nul = [sec_stat(v, sorted(rng.choice(n - W, len(S), replace=False))) for _ in range(40)]
    # power: plant English with one key restarted at each start, plus a random per-section shift
    pl = []
    for t in range(10):
        c = v.copy(); key = rng.integers(0, 29, 4 * W)
        for s in S:
            sh = int(rng.integers(0, 29)); p = lm.heldout_text(W + 5, rng)
            c[s:s + W] = enc(p, (key + sh) % 29, lambda i, k: rng.random() < 0.2)[:W]
        pl.append(sec_stat(c, S))
    res[nm] = dict(real=real, null_mean=float(np.mean(nul)), null_sd=float(np.std(nul)), z=(real - np.mean(nul)) / np.std(nul),
                   planted_mean=float(np.mean(pl)), planted_z=(np.mean(pl) - np.mean(nul)) / np.std(nul))
out['A5'] = res
json.dump(out, open('/mnt/project-files/lab-architecture/tests/T204/result_raw.json', 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
