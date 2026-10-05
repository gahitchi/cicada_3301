"""Regression checks for the bench. Run from lab-architecture/:  python3 -m bench.golden
Every check encodes a fact we already paid for; a failure means the bench is broken, not that LP2 changed."""
import sys, numpy as np
from . import data, gp, lm, cipher, nulls, controls, run

CHECKS = []


def check(f):
    CHECKS.append(f); return f


@check
def loader_counts():
    L = data.lp2()
    assert L.n == 12956, L.n
    assert list(L.word_lens) == data.word_lengths_csv(), 'rune loader words differ from words.csv (wrapped-word bug?)'
    assert len(L.word_lens) == 2896
    r = L.doubles() / (L.n - 1) * 29
    assert 0.17 < r < 0.21, f'doublet ratio {r:.3f} (C2 says 0.19)'
    return f'{L.n} runes, {len(L.word_lens)} words = words.csv, doublet ratio {r:.3f}'


@check
def solved_keys_consistent():
    s = data.solved()
    assert ((s['c'] - s['p']) % 29 == s['key'] % 29).all()
    return f"{len(s['c'])} solved runes, key = c - p everywhere"


@check
def scorer_scale():
    T = lm.trigram(); rng = np.random.default_rng(0)
    e = np.mean([T.score(lm.heldout_text(300, rng)) for _ in range(20)])
    r = np.mean([T.score(rng.integers(0, 29, 300)) for _ in range(20)])
    x = T.score(data.lp2().c)
    assert -2.6 < e < -2.0 and r < -4.2 and x < -4.2, (e, r, x)
    return f'held-out English {e:.2f}, random {r:.2f}, LP2 ciphertext {x:.2f}'


@check
def cipher_roundtrip():
    rng = np.random.default_rng(1); n = 0
    for coin in cipher.COINS:
        for sign in ('vig', 'beau', 'varb'):
            p = lm.heldout_text(300, rng); src = cipher.KeySource(draws=rng.random(1000))
            c, used, ev = cipher.encrypt(p, src, coin=coin, sign=sign, rng=rng)
            d = cipher.decrypt(c, src, coin=coin, sign=sign)
            assert d['p'] is not None and (d['p'] == p).all(), (coin, sign)
            n += 1
    return f'{n} coin x sign cases decrypt exactly'


@check
def wrong_key_scores_low():
    rng = np.random.default_rng(2)
    p = lm.heldout_text(300, rng); src = cipher.KeySource(draws=rng.random(1000))
    c, _, _ = cipher.encrypt(p, src, rng=rng)
    d = cipher.decrypt(c, cipher.KeySource(draws=rng.random(1000)))
    assert d['lm'] < -4.0, d['lm']
    return f"wrong key scores {d['lm']:.2f}"


@check
def planted_control_recovered():
    rng = np.random.default_rng(3); src = cipher.KeySource(draws=rng.random(2000))
    ct, p, used = controls.plant(src, start=4833, n=300, coin='same', rng=rng)
    d = cipher.decrypt(ct[4833:4833 + 300], src, coin='same', prev=int(ct[4832]))
    assert controls.recovered(p, d['p']), 'plant not recovered'
    return f"plant at 4833 (coin from the same generator) recovered, LM {d['lm']:.2f}"


@check
def uniform_null_refused_on_skewed_stream():
    pr = [2]; x = 3
    while len(pr) < 3000:
        if all(x % q for q in pr if q * q <= x): pr.append(x)
        x += 2
    gaps = np.diff(pr) % 29
    try:
        nulls.draw('uniform', stream=gaps); raise AssertionError('guard did not fire')
    except nulls.SkewedStreamError:
        pass
    assert nulls.choose(gaps) == 'per_stream'
    return f'prime-gap stream (skew P {nulls.skew_p(gaps):.1e}) gets the per-stream null (T190 lesson)'


@check
def t192_reproduces():
    def chi(L, W, K=10):
        n = len(L) // W; b = np.minimum(L[:n * W].reshape(n, W), K)
        t = np.stack([(b == k).sum(1) for k in range(1, K + 1)], 1).astype(float)
        e = t.sum(1, keepdims=True) * t.sum(0, keepdims=True) / t.sum()
        return ((t - e) ** 2 / np.maximum(e, 1e-9)).sum()
    L = np.minimum(np.array(data.word_lengths_csv(), float), 13)
    r = np.random.default_rng(5); x = chi(L, 100)
    nl = np.array([chi(r.permutation(L), 100) for _ in range(2000)])
    z = (x - nl.mean()) / nl.std()
    assert abs(x - 211.45) < 0.01 and abs(z - (-1.44)) < 0.01, (x, z)
    return f'T192 LP2 chi100 {x:.2f}, z {z:.2f} (report: 211.45, -1.44)'


@check
def generators_match_languages():
    import random
    from . import gens
    W = gens.raw('py3', gens.init_words('py3', 12345), 8)
    r = random.Random(12345); ref = [r.getrandbits(32) for _ in range(8)]
    assert [int(x) for x in W] == ref, 'MT engine differs from CPython'
    assert (gens._B.REAL == data.lp2().c).all(), 'the T120 engine and the bench load different streams'
    return 'C engine MT = CPython random for seed 12345; T120 engine and bench see the same stream'


@check
def contract_refuses_null_without_controls():
    import os, shutil
    d = run.LAB + 'tests/_golden/'
    os.makedirs(d, exist_ok=True); open(d + 'prereg.md', 'w').write('golden self-test')
    t = run.Test('_golden', 'golden', thread='-', coverage={'key_class': ['prng']}, instrument=['english_trigram'],
                 null='per_stream', overwrite=True)
    t.real(0.0, list(np.random.default_rng(0).normal(size=100)))
    try:
        t.finish(); raise AssertionError('finished without controls')
    except run.DoctrineError:
        pass
    finally:
        shutil.rmtree(d)
    return 'NULL without planted controls is refused'


def main():
    bad = 0
    for f in CHECKS:
        try:
            print(f'ok   {f.__name__}: {f()}')
        except Exception as e:
            bad += 1; print(f'FAIL {f.__name__}: {e!r}')
    print(f'{len(CHECKS) - bad}/{len(CHECKS)} golden checks pass')
    return bad


if __name__ == '__main__':
    sys.exit(main())
