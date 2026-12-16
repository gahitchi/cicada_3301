"""Pipeline null (method review, 15 Dec 2026): simulate the inferred build of LP2 step by step.

  plaintext stand-in -> word reorder -> additive stream mod 29 with the doublet-skip coin -> word breaks/frames

Stand-in: LP1 solved plaintext (runes with a plain value, img 0-16 and 73-74), an ASSUMPTION to name in every report.
Reorder modes: 'none', 'book' (book-wide shuffle), 'fixed12' (one order of `block` applied to every block),
'perblock' (new order inside each block). Frames (clause ids) stay on positions; words are refilled.
Use: words, clauses = lp1_plain(); out = build(words, 'fixed12', rng) -> list of cipher words (rune values).
Word-length statistics only need reorder(); the cipher stage matters for rune-level statistics (lags, doublets).
"""
import csv, collections, numpy as np
from . import cipher

A = '/mnt/project-files/atomic/'


def lp1_plain():
    W = collections.OrderedDict()
    for r in csv.DictReader(open(A + 'runes.csv')):
        if r['kind'] == 'rune' and (int(r['img']) <= 16 or int(r['img']) >= 73) and r['plain_value'] != '':
            W.setdefault(r['word_gid'], ([], r['clause_gid']))[0].append(int(r['plain_value']))
    words = [w for w, _ in W.values()]; clauses = np.array([int(c) for _, c in W.values()])
    return words, clauses


def reorder(words, mode, rng, block=12):
    n = len(words); idx = np.arange(n)
    if mode == 'book':
        idx = rng.permutation(n)
    elif mode in ('fixed12', 'perblock'):
        perm = rng.permutation(block)
        for i in range(0, n - block + 1, block):
            idx[i:i + block] = i + (perm if mode == 'fixed12' else rng.permutation(block))
    elif mode != 'none':
        raise ValueError(mode)
    return [words[i] for i in idx]


def build(words, mode, rng, q=0.8, coin='independent', block=12):
    ws = reorder(words, mode, rng, block)
    flat = np.array([v for w in ws for v in w], dtype=np.int64)
    src = cipher.KeySource(keys=rng.integers(0, 29, size=3 * len(flat) + 100))
    c, _, ev = cipher.encrypt(flat, src, coin=coin, q=q, rng=rng)
    out, k = [], 0
    for w in ws:
        out.append(list(c[k:k + len(w)])); k += len(w)
    return out, ev
