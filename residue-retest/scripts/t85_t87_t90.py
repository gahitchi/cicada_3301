"""T85 cumulative-key IoC of differences; T87 Fibonacci lags 34/55/89; T90 split-half lag-1 difference residuals."""
import json, re, glob, numpy as np
from rlib import C, N0, dg, Q
s0 = C[:N0]; out = {}
def ioc_nz(x):
    x = x[x != 0]; b = np.bincount(x, minlength=29)[1:]; n = len(x); return 28 * (b * (b - 1)).sum() / (n * (n - 1))
def diffs(s, k):
    for _ in range(k): s = (s[1:] - s[:-1]) % 29
    return s
def lageq(s, L): return (s[L:] == s[:-L]).mean() * 29
# English letter-level plaintext for controls
txt = open('/tmp/claude-0/-home-claude/ab0698cc-4c3d-5b65-9eb5-a9a8f9527d29/scratchpad/eng.txt').read()  # Pride and Prejudice, GITenberg
L1 = {'F':0,'U':1,'V':1,'O':3,'R':4,'C':5,'K':5,'Q':5,'G':6,'W':7,'H':8,'N':9,'I':10,'J':11,'P':13,'X':14,'S':15,'Z':15,'T':16,'B':17,'E':18,'M':19,'L':20,'D':23,'A':24,'Y':26}
P = np.array([L1[ch] for ch in txt.upper() if ch in L1], np.int64)
print('control plaintext letters', len(P))
def encrypt(p, key, q=Q, seed=0):
    rng = np.random.default_rng(seed); c = np.empty(len(p), np.int64); j = 0; prev = -1
    for i in range(len(p)):
        while True:
            x = (p[i] + key[j]) % 29; j += 1
            if x != prev or rng.random() > q: break
        c[i] = x; prev = x
    return c
# T85
null = {k: np.array([ioc_nz(diffs(dg(N0, 40000 + i), k)) for i in range(1000)]) for k in (1, 2, 3)}
real = {k: ioc_nz(diffs(s0, k)) for k in (1, 2, 3)}
pred = {}
for k in (1, 2, 3):
    vals = []
    for t in range(5):
        a = P[t * 30000: t * 30000 + N0 + 20]; kt = P[200000 + t * 30000: 200000 + t * 30000 + 2 * N0]
        key = kt.copy()
        for _ in range(k): key = np.cumsum(key) % 29
        vals.append(ioc_nz(diffs(encrypt(a[:N0], key, seed=t), k)))
    pred[k] = float(np.mean(vals))
for k in (1, 2, 3):
    sd = null[k].std()
    out[f'T85_diff{k}'] = dict(real=float(real[k]), null_mean=float(null[k].mean()), null_sd=float(sd),
                               z_vs_null=float((real[k] - null[k].mean()) / sd), predicted_if_cumulative=pred[k],
                               sigma_from_prediction=float((pred[k] - real[k]) / sd))
print(out)
# T87
nl = {L: np.array([lageq(dg(N0, 50000 + i), L) for i in range(2000)]) for L in (34, 55, 89)}
kp = P[300000:300034]; key = np.tile(kp, 2 * N0 // 34 + 2)
ctl = encrypt(P[:N0], key, seed=9)
for L in (34, 55, 89):
    r = lageq(s0, L); c = lageq(ctl, L); v = nl[L]
    out[f'T87_lag{L}'] = dict(real=float(r), null_mean=float(v.mean()), null_sd=float(v.std()), P=float((1 + (v >= r).sum()) / 2001),
                              control=float(c), control_P=float((1 + (v >= c).sum()) / 2001))
print({k: v for k, v in out.items() if 'T87' in k})
# T90
def resid(s):
    d = (s[1:] - s[:-1]) % 29; b = np.bincount(d, minlength=29)[1:].astype(float); e = b.sum() / 28
    return (b - e) / np.sqrt(e)
def chi(s): r = resid(s); return (r ** 2).sum()
h = N0 // 2; rc_real = float(np.corrcoef(resid(s0[:h]), resid(s0[h:]))[0, 1]); ch_real = float(chi(s0))
rc, cc = [], []
for i in range(20000):
    s = dg(N0, 60000 + i); x = chi(s)
    if x >= ch_real: rc.append(np.corrcoef(resid(s[:h]), resid(s[h:]))[0, 1])
    cc.append(x)
rc = np.array(rc)
out['T90'] = dict(chi2_real=ch_real, P_chi2_DG=float((1 + (np.array(cc) >= ch_real).sum()) / 20001), halves_corr=rc_real,
                  conditioned_null_n=len(rc), conditioned_null_mean=float(rc.mean()), P=float((1 + (rc >= rc_real).sum()) / (len(rc) + 1)))
print(out['T90'])
json.dump(out, open('../results/t85_t87_t90.json', 'w'), indent=1)
