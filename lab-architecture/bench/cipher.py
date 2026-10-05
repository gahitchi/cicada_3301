"""The LP2 cipher family as fixed by T91: additive key mod 29 on the continuous stream, plus the skip rule
(when the output would repeat the previous output rune, the key value is discarded with probability q ~ 0.8).

A key source is a sequence of raw draws u_j in [0, 1) (a generator's floats) and a key map (default floor(29 u)).
Pass integer keys instead with `keys=` when there is no generator (math streams, pads).

Coin models (where the discard decision comes from):
  independent  a separate coin with P(discard) = q                (all sweeps before T120 assumed this)
  same         the next draw of the same generator: discard if u_{j+1} < q (consumes one draw per collision)
  rigid        always discard (no survivors; excluded by C2 but kept for controls)
  none         never discard (plain additive stream)
  pair         independent coin, but a discard burns TWO key values (Dukotah's skip_by_two loop; added 12 Oct 2026)
Not modelled yet: locked doublet rule (T190 M2b), counting escapes (T150). Add them here, not in a test script.

Signs: vig c = p + k, beau c = k - p, varb c = p - k (all mod 29).
"""
import numpy as np
from . import gp

M = gp.M
COINS = ('independent', 'same', 'rigid', 'none', 'pair')


def _enc1(p, k, sign):
    return (p + k) % M if sign == 'vig' else (k - p) % M if sign == 'beau' else (p - k) % M


def _dec1(c, k, sign):
    return (c - k) % M if sign == 'vig' else (k - c) % M if sign == 'beau' else (c + k) % M


class KeySource:
    def __init__(self, draws=None, keys=None, keymap=None):
        if keys is not None:
            self.k = np.asarray(keys, dtype=np.int64) % M; self.u = None
        else:
            self.u = np.asarray(draws, dtype=np.float64)
            self.k = (keymap(self.u) if keymap else np.floor(self.u * M)).astype(np.int64) % M

    def __len__(self):
        return len(self.k)


def encrypt(p, src, coin='independent', q=0.8, sign='vig', rng=None, prev=None):
    """Returns (c, draws_used, events) with events = dict(discards, escapes)."""
    if coin == 'same' and src.u is None:
        raise ValueError("coin 'same' needs raw draws")
    rng = rng or np.random.default_rng()
    c = np.zeros(len(p), dtype=np.int64); j = 0; last = prev; ev = dict(discards=0, escapes=0)
    for i, x in enumerate(p):
        while True:
            y = _enc1(x, src.k[j], sign)
            if last is None or y != last:
                j += 1; break
            if coin in ('independent', 'pair'):
                d = rng.random() < q
                if coin == 'pair' and d: j += 1
            elif coin == 'same':
                d = src.u[j + 1] < q; j += 1
            else:
                d = coin == 'rigid'
            j += 1
            if d:
                ev['discards'] += 1; continue
            ev['escapes'] += 1; break
        c[i] = y; last = y
    return c, j, ev


def decrypt(c, src, coin='independent', q=0.8, sign='vig', lm=None, prev=None, beam=64, max_chain=3):
    """Most likely plaintext of c given the key source, following every discard/escape branch the rule allows
    (Viterbi over the draw index, trigram-scored). Returns dict(p, score, lm, draws_used, discards, escapes)."""
    from .lm import trigram
    L = (lm or trigram()).L3
    lq, l1q = np.log(q), np.log(1 - q)
    K = src.k; nK = len(K)
    # state: draw index j -> (total logp, p1, p2, history list)
    states = {0: (0.0, -1, -1, None, 0, 0)}   # history is a linked (x, parent) chain
    for i, ci in enumerate(c):
        cp = prev if i == 0 else c[i - 1]
        new = {}

        def push(j2, tot, p1, p2, hist, nd, ne):
            if j2 >= nK:
                return
            old = new.get(j2)
            if old is None or tot > old[0]:
                new[j2] = (tot, p1, p2, hist, nd, ne)

        for j, (tot, p1, p2, hist, nd, ne) in states.items():
            # chains of m discards (m = 0..max_chain) then one accepted key
            jj, extra, chain = j, 0.0, []
            for m in range(max_chain + 1):
                if jj >= nK:
                    break
                k = K[jj]; x = _dec1(ci, k, sign)
                ok = all(_enc1(x, kd, sign) == cp for kd in chain)
                if ok:
                    lp = L[p2, p1, x] if p2 >= 0 else (L[0, p1, x] if p1 >= 0 else L[0, 0, x])
                    if cp is not None and ci == cp:          # escape: the collision was kept
                        if coin in ('independent', 'pair'):
                            push(jj + 1, tot + extra + l1q + lp, x, p1, (x, hist), nd + m, ne + 1)
                        elif coin == 'same' and src.u is not None and jj + 1 < nK and src.u[jj + 1] >= q:
                            push(jj + 2, tot + extra + lp, x, p1, (x, hist), nd + m, ne + 1)
                        elif coin == 'none':
                            push(jj + 1, tot + extra + lp, x, p1, (x, hist), nd + m, ne)
                    else:
                        push(jj + 1, tot + extra + lp, x, p1, (x, hist), nd + m, ne)
                # extend the chain: key jj is discarded
                if coin == 'none':
                    break
                chain = chain + [K[jj]]
                if coin == 'independent':
                    extra += lq; jj += 1
                elif coin == 'pair':
                    extra += lq; jj += 2
                elif coin == 'rigid':
                    jj += 1
                else:  # same
                    if src.u is None or jj + 1 >= nK or not (src.u[jj + 1] < q):
                        break
                    jj += 2
        if not new:
            return dict(p=None, score=-99.0, lm=-99.0, draws_used=None, discards=None, escapes=None, died_at=i)
        if len(new) > beam:
            new = dict(sorted(new.items(), key=lambda kv: -kv[1][0])[:beam])
        states = new
    j, (tot, p1, p2, hist, nd, ne) = max(states.items(), key=lambda kv: kv[1][0])
    out = []
    while hist is not None:
        out.append(hist[0]); hist = hist[1]
    p = np.array(out[::-1], dtype=np.int64)
    lmv = (lm or trigram()).score(p)
    return dict(p=p, score=float(tot / len(c)), lm=lmv, draws_used=j, discards=nd, escapes=ne)
