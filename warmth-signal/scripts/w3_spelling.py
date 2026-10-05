"""Does LP2 fit better if the plaintext was spelled in Gematria Primus runes (TH, NG, EA... one rune each) rather than letter by letter?"""
import re, numpy as np, corpora
from w3_lengths import hist, G
DIG = ['ING', 'TH', 'EO', 'NG', 'OE', 'AE', 'IA', 'IO', 'EA']
def gp_len(w):
    w = w.upper().replace('QU', 'CW').replace('Q', 'CW'); n = i = 0
    while i < len(w):
        for d in DIG:
            if w.startswith(d, i): i += len(d); break
        else: i += 1
        n += 1
    return n
def words(path):
    t = corpora.strip_pg(open(path, errors='ignore').read()).replace("'", '').replace('’', '')
    return re.findall(r"[A-Za-z]+", t)
lp2 = np.array(corpora.lp2()); o = hist(lp2)
R = corpora.ROOT
for name, p in [('mobydick', R + 'cipher-fingerprint/corpus/2701.txt'), ('emerson', R + 'directions/sources/extra_emerson_essays.txt'),
                ('whitman', R + 'warmth-signal/corpora_extra/whitman-leaves.txt'), ('sherlock', R + 'cipher-fingerprint/corpus/1661.txt'),
                ('kjv', R + 'warmth-signal/corpora_extra/bible-kjv.txt'), ('liberal', R + 'directions/sources/liber_al_vel_legis_sacredtexts.txt')]:
    W = words(p)
    for lab, L in (('letters', [len(w) for w in W]), ('gp-runes', [gp_len(w) for w in W])):
        h = hist(np.array(L)); print('%-9s %-9s G %6.1f  1L %.3f 2L %.3f mean %.2f' % (name, lab, G(o, (h + .5) / (h + .5).sum()), h[0] / h.sum(), h[1] / h.sum(), np.mean(L)))
