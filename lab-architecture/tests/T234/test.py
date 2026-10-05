"""T234: re-run of T220's image sources on the byte-exact LP page JPEGs (the shared folder had inserted a 5,771-byte C2PA segment
into every page image, so T220's 'prev_image_file' hashes were of altered files), plus a new own assumption on the same pristine
files: the raw bytes of a page image (its own page, or the previous page) are the pad for that page's first 80 runes, from any byte
of the image, 4 byte reductions, 3 signs, all 29 shifts, skip rule with a coin byte read on discard (swd).
Part A gate: T220's fixed bar 30 (80 runes). Part B: per (rule) null from one byte-shuffle per page image, Gumbel family P over cells."""
import sys, os, json, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T220'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T205')
from multiprocessing import Pool
import importlib.util as _iu; _sp = _iu.spec_from_file_location('t220test', '/mnt/project-files/lab-architecture/tests/T220/test.py'); T = _iu.module_from_spec(_sp); _sp.loader.exec_module(T)
import t205lib as D
PR = '/tmp/claude-0/-home-claude/8fed55f4-3109-5b55-9d54-769a168a427f/scratchpad/lp_pristine/%02d.jpg'
T.IMG = PR; OUT = '/mnt/project-files/lab-architecture/tests/T234/'
PAGES = [u for u in T.UNITS if u[0] == 'page']
def partA(u):
    kind, img, i = u; c = np.ascontiguousarray(T.C[i:i + T.W], dtype=np.int32); res = []
    if not os.path.exists(PR % (img - 1)): return res
    seed = open(PR % (img - 1), 'rb').read()
    for alg, mode, typ, d in T.streams(seed):
        rules = [(r, T.H.tables(d, r)) for r in T.H.RULES] if typ == 'hex' else [(r, T.tables_byte(d, r)) for r in T.BYTE_RULES]
        for rule, (K, A) in rules:
            for sg in ('vig', 'beau', 'varb'): res.append((T.H.score0(c, K, A, sg)[0], kind, img, i, alg, mode, rule, sg))
    return res
def partB(spec):
    kind, img, i, which, shuf = spec; f = PR % (img if which == 'own' else img - 1)
    if not os.path.exists(f): return []
    by = np.frombuffer(open(f, 'rb').read(), np.uint8).astype(np.int32)
    if shuf: by = np.random.default_rng(img * 7 + (which == 'own')).permutation(by)
    c = np.ascontiguousarray(T.C[i:i + T.W], dtype=np.int32); out = []
    for rule in T.BYTE_RULES:
        K, A = T.tables_byte(by, rule); r = D.best(c, K, A); out.append(dict(img=img, i=i, which=which, shuf=shuf, rule=rule, score=r['score'], sign=r['sign'], b=r['b']))
    return out
if __name__ == '__main__':
    with Pool(4) as p:
        RA = sorted([x for r in p.map(partA, PAGES) for x in r], reverse=True)
        RB = [x for r in p.map(partB, [(k, im, i, w, s) for k, im, i in PAGES for w in ('own', 'prev') for s in (0, 1)]) for x in r]
    real = [x for x in RB if not x['shuf']]; nul = {}
    for x in RB:
        if x['shuf']: nul.setdefault(x['rule'], []).append(x['score'])
    rows = []
    for x in real:
        v = np.array(nul[x['rule']]); beta = v.std() * np.sqrt(6) / np.pi; mu = v.mean() - 0.5772 * beta
        rows.append((float(1 - np.exp(-np.exp(-(x['score'] - mu) / beta))), x))
    rows.sort(key=lambda t: t[0])
    out = dict(A=dict(n=len(RA), best=[list(map(str, x)) for x in RA[:5]], passed=bool(RA[0][0] >= T.BAR)),
               B=dict(cells=len(rows), best=[dict(P=p_, **x) for p_, x in rows[:5]], family_P=min(1.0, rows[0][0] * len(rows)),
                      null={k: (float(np.mean(v)), float(np.std(v)), float(np.max(v))) for k, v in nul.items()}))
    json.dump(out, open(OUT + 'result.json', 'w'), indent=1, default=str); print(json.dumps(out, indent=1, default=str))
