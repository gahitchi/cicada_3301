"""R29 artifact test v3: under greedy character wrap the first rune of a line is the first glyph that did not fit, so its expected
distribution is the book unigram truncated to glyphs wider than the gap left at the end of the previous line. Compare observed col-0 runes."""
import csv, json, collections, numpy as np, sys
sys.path.insert(0, '/mnt/project-files/geometry/scripts')
from geolib import REAL
adv = json.load(open('/mnt/project-files/atomic/glyph_metrics.json'))['adv']
RUNES = 'ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ'; WR = np.array([adv[r] for r in RUNES])
U = np.bincount(REAL, minlength=29) / len(REAL)
R = sorted([r for r in csv.DictReader(open('/mnt/project-files/atomic/chars.csv')) if 15 <= int(r['page']) <= 70], key=lambda r: int(r['gid']))
lines = collections.OrderedDict()
for r in R: lines.setdefault(r['line_gid'], []).append(r)
L = list(lines.values()); gaps = []; obs = []
for a, b in zip(L[:-1], L[1:]):
    ba = [r for r in a if r['kind'] in ('rune', 'word_sep', 'clause_sep')]; bb = [r for r in b if r['kind'] in ('rune', 'word_sep', 'clause_sep')]
    if not ba or not bb or a[0]['page'] != b[0]['page'] or not ba[-1]['x'] or bb[0]['kind'] != 'rune': continue
    end = int(ba[-1]['x']) + adv[ba[-1]['ch']]
    if end < 1700: continue           # short line: paragraph end, not a wrap
    gaps.append(end); obs.append(RUNES.index(bb[0]['ch']))
gaps = np.array(gaps); obs = np.array(obs)
print('wrap breaks with a rune at the next line start:', len(obs))
def expected(Rr, soft=1.5):
    E = np.zeros(29)
    for e in gaps:
        pfail = 1 / (1 + np.exp(-((e + WR) - Rr) / soft))      # P(glyph would not fit)
        w = U * pfail
        if w.sum() > 0: E += w / w.sum()
    return E
o = np.bincount(obs, minlength=29).astype(float)
for Rr in (1799, 1801, 1803):
    E = expected(Rr); chi = ((o - E) ** 2 / E).sum()
    e0 = len(obs) * U; chi0 = ((o - e0) ** 2 / e0).sum()
    # parametric bootstrap P under the truncation model
    rng = np.random.default_rng(Rr); sims = []
    P = []
    for e in gaps:
        pf = 1 / (1 + np.exp(-((e + WR) - Rr) / 1.5)); w = U * pf; P.append(w / w.sum())
    P = np.array(P)
    for _ in range(2000):
        s = np.array([rng.choice(29, p=p) for p in P]); so = np.bincount(s, minlength=29); sims.append(((so - E) ** 2 / E).sum())
    sims = np.array(sims)
    print(f'R={Rr}: chi2 vs untruncated unigram {chi0:.1f}; vs truncation model {chi:.1f} (model sims mean {sims.mean():.1f}, P {(1 + (sims >= chi).sum()) / 2001:.3f})')
E = expected(1801)
print('rune  obs  exp_trunc  exp_plain  width')
for i in np.argsort(-(o - E)): print(RUNES[i], int(o[i]), round(E[i], 1), round(len(obs) * U[i], 1), round(WR[i]))
