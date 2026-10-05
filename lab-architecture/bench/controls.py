"""Planted controls: put known English, encrypted by a known key source and coin model, into the real stream."""
import numpy as np
from . import data, lm, cipher


def plant(src, start, n=300, coin='independent', q=0.8, sign='vig', rng=None, spelling='letters', ct=None):
    """Returns (ciphertext with the planted stretch, plaintext, draws used). The rune before `start` stays real,
    so the skip rule sees the true previous output."""
    rng = rng or np.random.default_rng()
    base = data.lp2().c if ct is None else np.asarray(ct)
    p = lm.heldout_text(n, rng, spelling)
    prev = int(base[start - 1]) if start > 0 else None
    c, used, ev = cipher.encrypt(p, src, coin=coin, q=q, sign=sign, rng=rng, prev=prev)
    out = base.copy(); out[start:start + n] = c
    return out, p, used


def recovered(p_true, p_found, min_frac=0.9):
    return p_found is not None and len(p_found) == len(p_true) and float((p_found == p_true).mean()) >= min_frac
