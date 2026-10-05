"""English scorers on rune streams. Score = mean natural-log probability per rune under an interpolated trigram.

Scale (checked in golden.py): held-out English about -2.1 to -2.4, uniform random about -3.6 or lower.
Training: Pride and Prejudice + Moby Dick. Sherlock Holmes (1661) is held out for planted controls.
Blind spot G1: English only; a non-English or heavily respelled plaintext scores low even with the right key.
"""
import re, functools
import numpy as np
from . import gp

CORPUS = '/mnt/project-files/cipher-fingerprint/corpus/'
TRAIN = ('pp.txt', '2701.txt')
HELDOUT = '1661.txt'


def corpus_words(name):
    txt = open(CORPUS + name, errors='ignore').read()
    a = txt.find('*** START')
    return re.findall(r"[A-Za-z]+", txt[a if a > 0 else 0:])[200:]


def corpus_stream(name, spelling='letters'):
    f = gp.SPELL[spelling]
    out = []
    for w in corpus_words(name):
        out += f(w)
    return np.array(out, dtype=np.int64)


class Trigram:
    def __init__(self, spelling='letters', lam=(0.6, 0.3, 0.1)):
        s = np.concatenate([corpus_stream(n, spelling) for n in TRAIN])
        M = gp.M
        c3 = np.zeros((M, M, M)); np.add.at(c3, (s[:-2], s[1:-1], s[2:]), 1)
        c2 = np.zeros((M, M)); np.add.at(c2, (s[:-1], s[1:]), 1)
        c1 = np.bincount(s, minlength=M).astype(float)
        p1 = (c1 + 1) / (c1.sum() + M)
        p2 = (c2 + 0.1) / (c2.sum(1, keepdims=True) + 0.1 * M)
        p3 = (c3 + 0.01) / (c3.sum(2, keepdims=True) + 0.01 * M)
        self.L3 = np.log(lam[0] * p3 + lam[1] * p2[None, :, :] + lam[2] * p1[None, None, :])
        self.L2 = np.log(0.8 * p2 + 0.2 * p1[None, :])
        self.L1 = np.log(p1)
        self.spelling = spelling

    def score(self, p):
        """Mean log-probability per rune of plaintext p (values 0-28)."""
        p = np.asarray(p, dtype=np.int64)
        if len(p) < 3:
            return float(self.L1[p].mean())
        tot = self.L1[p[0]] + self.L2[p[0], p[1]] + self.L3[p[:-2], p[1:-1], p[2:]].sum()
        return float(tot / len(p))


@functools.lru_cache(None)
def trigram(spelling='letters'):
    return Trigram(spelling)


def heldout_text(n, rng, spelling='letters'):
    """n runes of held-out English (Holmes) from a random place; rng is a numpy Generator."""
    s = _held(spelling)
    a = int(rng.integers(0, len(s) - n - 1))
    return s[a:a + n].copy()


@functools.lru_cache(None)
def _held(spelling):
    return corpus_stream(HELDOUT, spelling)


def ioc(c):
    """Index of coincidence x 29 (1.0 = flat)."""
    c = np.asarray(c); n = len(c); h = np.bincount(c, minlength=gp.M)
    return float((h * (h - 1)).sum() / (n * (n - 1)) * gp.M)
