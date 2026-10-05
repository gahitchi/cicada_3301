"""Null distributions, and the guard that retires the T190 bug.

The T190 lesson: a candidate key stream with a skewed value distribution (prime gaps, digits, totients mod 29)
beats a *uniform* random null by construction. Its null must preserve the stream's own value distribution
(per-stream shuffle). `choose()` picks the right null and `guard()` refuses a uniform null on a skewed stream.
"""
import numpy as np
from . import gp


def skew_p(stream):
    """Chi-square P that the stream's values are uniform mod 29 (small P = skewed)."""
    s = np.asarray(stream) % gp.M; n = len(s)
    h = np.bincount(s, minlength=gp.M); e = n / gp.M
    x = float(((h - e) ** 2 / e).sum())
    return _chi2_sf(x, gp.M - 1)


def _chi2_sf(x, k):
    # regularised upper incomplete gamma via series/continued fraction (no scipy needed)
    import math
    a, x2 = k / 2.0, x / 2.0
    if x2 <= 0:
        return 1.0
    if x2 < a + 1:
        s = t = 1.0 / a; n = a
        for _ in range(500):
            n += 1; t *= x2 / n; s += t
            if abs(t) < abs(s) * 1e-12: break
        return max(0.0, 1.0 - s * math.exp(-x2 + a * math.log(x2) - math.lgamma(a)))
    b = x2 + 1 - a; c = 1e300; d = 1 / b; h = d
    for i in range(1, 500):
        an = -i * (i - a); b += 2; d = an * d + b; d = 1e-300 if abs(d) < 1e-300 else d
        c = b + an / c; c = 1e-300 if abs(c) < 1e-300 else c; d = 1 / d; dl = d * c; h *= dl
        if abs(dl - 1) < 1e-12: break
    return float(h * math.exp(-x2 + a * math.log(x2) - math.lgamma(a)))


class SkewedStreamError(ValueError):
    pass


def guard(stream, null_kind):
    if null_kind == 'uniform' and skew_p(stream) < 0.01:
        raise SkewedStreamError('stream is skewed (P %.2g); a uniform null would give fake hits (T190). Use per_stream.'
                                % skew_p(stream))


def draw(kind, stream=None, n=None, rng=None, block=None, units=None):
    """One null sample. kinds:
       uniform     i.i.d. uniform values (only for unskewed streams; guarded)
       per_stream  permutation of the candidate stream's own values (keeps its distribution)
       resample    i.i.d. draws from the stream's own histogram
       block       permutation of fixed-size blocks of the stream (keeps local structure)
       units       permutation of whole units (pages, words...) given as a list of index arrays"""
    rng = rng or np.random.default_rng()
    if kind == 'uniform':
        if stream is not None:
            guard(stream, 'uniform')
        return rng.integers(0, gp.M, n if n is not None else len(stream))
    s = np.asarray(stream)
    if kind == 'per_stream':
        return rng.permutation(s)
    if kind == 'resample':
        return rng.choice(s, size=n or len(s), replace=True)
    if kind == 'block':
        b = [s[i:i + block] for i in range(0, len(s), block)]
        return np.concatenate([b[i] for i in rng.permutation(len(b))])
    if kind == 'units':
        return np.concatenate([s[u] for u in (units[i] for i in rng.permutation(len(units)))])
    raise ValueError(kind)


def choose(stream):
    """Default null for a candidate key stream."""
    return 'uniform' if skew_p(stream) >= 0.01 else 'per_stream'


def gate(real, null_values, higher_is_better=True):
    """Empirical P with +1 correction, and z against the null."""
    nv = np.asarray(null_values, dtype=float)
    k = (nv >= real).sum() if higher_is_better else (nv <= real).sum()
    sd = nv.std() or 1e-12
    return dict(P=float((k + 1) / (len(nv) + 1)), z=float((real - nv.mean()) / sd * (1 if higher_is_better else -1)),
                null_mean=float(nv.mean()), null_max=float(nv.max() if higher_is_better else nv.min()), n_null=int(len(nv)))
