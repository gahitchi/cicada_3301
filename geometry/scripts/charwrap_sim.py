"""Artifact check v2 for R29: the real layout is GREEDY CHARACTER WRAP (words break across lines; atomic REPORT §4), not word wrap.
Re-wrap the real LP2 character stream (runes, word dots, clause marks, digits) with the real glyph advances; validate that re-wrapping the
real runes reproduces the real line breaks; then replace runes by random ciphertext (skip rule) and measure the line-start statistics."""
import csv, json, collections, numpy as np, sys
sys.path.insert(0, '/mnt/project-files/geometry/scripts')
from geolib import REAL, N
adv = json.load(open('/mnt/project-files/atomic/glyph_metrics.json'))['adv']
RUNES = 'ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ'
WR = np.array([adv[r] for r in RUNES])
R = sorted([r for r in csv.DictReader(open('/mnt/project-files/atomic/chars.csv')) if 15 <= int(r['page']) <= 70], key=lambda r: int(r['gid']))
lines = collections.OrderedDict()
for r in R: lines.setdefault(r['line_gid'], []).append(r)
# token stream per line; forced break after a line if it is the last of its page or visibly short (paragraph end)
TOK = []; FORCED = []; INDENT = []
for l in lines.values():
    body = [r for r in l if r['kind'] not in ('line_end', 'page_end', 'paragraph_end', 'segment_end')]
    if not body: continue
    w = sum(adv.get(r['ch'], 0) for r in body)
    TOK.append([(r['kind'] == 'rune', adv.get(r['ch'], 0)) for r in body])
    FORCED.append(any(r['kind'] in ('page_end', 'paragraph_end', 'segment_end') for r in l) or w < 1100)
    INDENT.append(int(body[0]['x'] or 600) - 600 if body[0]['kind'] == 'rune' else 0)
# paragraphs = runs of lines ended by a forced break
PARAS = []; cur = []
for t, f, ind in zip(TOK, FORCED, INDENT):
    cur.append((t, ind))
    if f: PARAS.append(cur); cur = []
if cur: PARAS.append(cur)
def wrap(rune_vals, Lmax):
    """returns column (rune index in line) per rune, and line break positions as rune indices"""
    col = np.zeros(N, int); ri = 0; starts = []
    for para in PARAS:
        toks = [x for t, _ in para for x in t]; ind = para[0][1]
        cur = ind; c = 0; first = True
        for is_r, a in toks:
            if is_r: a = WR[rune_vals[ri]]
            if not first and cur + a > Lmax:
                cur = 0; c = 0
                if not is_r: continue          # a separator at a break is dropped
            if is_r:
                if c == 0: starts.append(ri)
                col[ri] = c; c += 1; ri += 1
            cur += a; first = False
    return col, set(starts)
if __name__ == '__main__':
    from geolib import C
    real_starts = set(np.nonzero(C == 0)[0])
    best = None
    for L in np.arange(1190, 1225, 1.0):
        col, st = wrap(REAL, L); agree = len(st & real_starts) / len(real_starts)
        if best is None or agree > best[1]: best = (L, agree, (col == C).mean())
    print('best Lmax', best[0], 'line starts reproduced', round(best[1], 3), 'columns identical', round(best[2], 3))
    L = best[0]
    import fplib as Fp
    def stats(v, col):
        out = []
        for m, lab in (((col <= 1), col), (np.ones(N, bool), col % 2)):
            vv = v[m]; ll = lab[m]
            t = np.bincount(ll * 29 + vv, minlength=58).reshape(2, 29).astype(float); e = t.sum(0) * t.sum(1)[:, None] / t.sum()
            out.append(((t - e) ** 2 / e).sum())
        return out
    print('real', [round(x, 1) for x in stats(REAL, C)], 'real rewrapped', [round(x, 1) for x in stats(REAL, wrap(REAL, L)[0])])
    rng = np.random.default_rng(31); S = []
    for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 300):
        v = np.zeros(N, int); v[0] = rng.integers(29)
        for i in range(1, N):
            x = rng.integers(29)
            while x == v[i - 1] and rng.random() < 0.81: x = rng.integers(29)
            v[i] = x
        S.append(stats(v, wrap(v, L)[0]))
    S = np.array(S); r = stats(REAL, C)
    for j, nm in enumerate(('cols 0-1 contrast', 'whole-line parity')):
        print(nm, 'real', round(r[j], 1), 'sim mean', round(S[:, j].mean(), 1), '95%', round(np.quantile(S[:, j], .95), 1), 'P', round((1 + (S[:, j] >= r[j]).sum()) / (1 + len(S)), 4))
