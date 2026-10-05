"""W1 fraction-right meter: how much of a candidate decrypt is right, instead of pass/fail.
Two-state hidden Markov model over the decrypt: R (key right here: English trigram emissions) and W (key wrong: flat 1/29).
Outputs: f = expected share of runes in R, longest stretch with P(R) > 0.5, and LLR = log P(decrypt | R/W model) - log P(decrypt | all W) in nats.
The meter is graded: a guess right on 0%, 5%, 20%, 100% of runes gives a matching f, so near misses become visible."""
import sys, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import lm
M = 29
TRI = lm.trigram('letters')

def emis(d):
    d = np.asarray(d, np.int64); e = np.empty(len(d))
    e[0] = TRI.L1[d[0]]; e[1] = TRI.L2[d[0], d[1]]
    e[2:] = TRI.L3[d[:-2], d[1:-1], d[2:]]
    return e

def meter(d, switch=0.01, prior_r=0.01):
    """Forward-backward in log space. switch = per-rune chance of leaving a state."""
    eR = emis(d); eW = np.full(len(d), -np.log(M)); n = len(d)
    ls, lk = np.log(switch), np.log1p(-switch)
    fa = np.empty((n, 2)); fa[0] = [np.log(prior_r) + eR[0], np.log1p(-prior_r) + eW[0]]
    for i in range(1, n):
        a, b = fa[i - 1]
        fa[i, 0] = np.logaddexp(a + lk, b + ls) + eR[i]
        fa[i, 1] = np.logaddexp(a + ls, b + lk) + eW[i]
    ba = np.zeros((n, 2))
    for i in range(n - 2, -1, -1):
        r, w = ba[i + 1] + [eR[i + 1], eW[i + 1]]
        ba[i, 0] = np.logaddexp(lk + r, ls + w); ba[i, 1] = np.logaddexp(ls + r, lk + w)
    tot = np.logaddexp(*fa[-1]); post = np.exp(fa[:, 0] + ba[:, 0] - tot)
    llr = float(tot - eW.sum())
    on = post > 0.5; best = cur = 0
    for v in on:
        cur = cur + 1 if v else 0; best = max(best, cur)
    return dict(f=float(post.mean()), longest=int(best), llr=llr, post=post)

def old_score(d):
    """What pass/fail sweeps used: mean trigram log-probability per rune over the whole stream."""
    return TRI.score(d)

import json as _json
_CR = _json.load(open('/mnt/project-files/cribs/cribs_lp2.json'))['cribs']

def crib_hits(d):
    """Word-order-free check: share of LP2's 83 one-rune words (A/I) and 4 contraction endings (S/T/D) the decrypt gets right.
    A random key hits about 2/29 (one-rune) or 3/29 (endings); returns (hits, n, expected_if_random, binomial P)."""
    from math import comb
    hits = sum(int(d[c['i']]) in c['plain'] for c in _CR); n = len(_CR)
    p0 = sum(len(c['plain']) for c in _CR) / 29 / n
    P = sum(comb(n, k) * p0 ** k * (1 - p0) ** (n - k) for k in range(hits, n + 1))
    return hits, n, round(p0 * n, 1), P


def meter_key(c, k, max_off=600, switch=0.01, discard=0.03):
    """Drift-tolerant version for a candidate KEY STREAM k (raw draws, before the skip rule).
    Under the skip rule the key index runs ahead of the rune index by the number of discards so far, so the right key read
    1:1 drifts after the first discard. States R_o (key right, running o draws ahead, o = 0..max_off, o only grows) and W.
    Emission in R_o: English bigram of the decrypt at that offset. Returns f, longest R stretch, LLR vs all-W, final offset."""
    c = np.asarray(c, np.int64); k = np.asarray(k, np.int64) % M; n = len(c); D = max_off + 1
    if len(k) < n + D: k = np.r_[k, np.zeros(n + D - len(k), np.int64)]
    idx = np.arange(n)[:, None] + np.arange(D)[None, :]
    dec = (c[:, None] - k[idx]) % M                                     # n x D decrypts
    eR = np.empty((n, D)); eR[0] = TRI.L1[dec[0]]; eR[1:] = TRI.L2[dec[:-1], dec[1:]]
    eW = -np.log(M)
    ls, lstay, ldis = np.log(switch), np.log1p(-switch - discard), np.log(discard)
    lin = ls - np.log(D)
    R = np.full(D, np.log(0.01 / D)) + eR[0]; W = np.log(0.99) + eW
    post_on = np.empty(n); fR = np.empty((n, D)); fW = np.empty(n); fR[0] = R; fW[0] = W
    for i in range(1, n):
        shifted = np.full(D, -np.inf); shifted[1:] = R[:-1] + ldis
        Rn = np.logaddexp(np.logaddexp(R + lstay, shifted), W + lin) + eR[i]
        Wn = np.logaddexp(np.logaddexp.reduce(R) + ls, W + np.log1p(-switch)) + eW
        R, W = Rn, Wn; fR[i] = R; fW[i] = W
    tot = np.logaddexp(np.logaddexp.reduce(R), W)
    # backward pass for posteriors
    bR = np.zeros(D); bW = 0.0; pon = np.empty(n)
    for i in range(n - 1, -1, -1):
        z = np.logaddexp(np.logaddexp.reduce(fR[i] + bR), fW[i] + bW)
        pon[i] = np.exp(np.logaddexp.reduce(fR[i] + bR) - z)
        if i == 0: break
        nR = bR + eR[i]; nW = bW + eW
        stay = nR + lstay; adv = np.full(D, -np.inf); adv[:-1] = nR[1:] + ldis
        bR_new = np.logaddexp(np.logaddexp(stay, adv), nW + ls)
        bW = np.logaddexp(np.logaddexp.reduce(nR + lin), nW + np.log1p(-switch)); bR = bR_new
    on = pon > 0.5; best = cur = 0
    for v in on:
        cur = cur + 1 if v else 0; best = max(best, cur)
    return dict(f=float(pon.mean()), longest=int(best), llr=float(tot - n * eW), final_offset=int(np.argmax(fR[-1])))
