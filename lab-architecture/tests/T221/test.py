"""T221 (own assumption): each red heading is the password of the text under it. The heading is printed as runes (it looks like
ciphertext), and its rune string, hashed, keys the body that follows. Same stream/rule/coin family and kernel as T220; the
body is decoded from the first rune after the red run (and, as a variant, from the heading's own first rune)."""
import sys, os, json, time, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T220')
sys.argv_saved = sys.argv; sys.argv = ['x', 'none']
import test as T
sys.argv = sys.argv_saved
from bench import lm
OUT = '/mnt/project-files/lab-architecture/tests/T221/'
red = np.array([float(r['red'] or 0) > 0.5 for r in T.LP2R])
RUNS = []; i = 0
while i < len(red):
    if red[i]:
        j = i
        while j < len(red) and red[j]: j += 1
        RUNS.append((i, j)); i = j
    else: i += 1
def sources_for(a, b):
    S = {}
    for f, v in T.text_forms(T.LP2R[a:b]).items(): S['heading_' + f] = v
    return S
def sweep(ct=T.C):
    res = []
    for a, b in RUNS:
        for start in (b, a):
            if start + T.W > len(ct): continue
            c = np.ascontiguousarray(ct[start:start + T.W], dtype=np.int32)
            for sname, seed in sources_for(a, b).items():
                for alg, mode, typ, d in T.streams(seed):
                    rules = [(r, T.H.tables(d, r)) for r in T.H.RULES] if typ == 'hex' else [(r, T.tables_byte(d, r)) for r in T.BYTE_RULES]
                    for rule, (K, A) in rules:
                        for sg in ('vig', 'beau', 'varb'):
                            sc, ei, ej = T.H.score0(c, K, A, sg)
                            res.append((sc, a, b, start, sname, alg, mode, rule, sg))
    return res
if __name__ == '__main__':
    rng = np.random.default_rng(221); ok = 0
    for k in range(4):
        a, b = RUNS[int(rng.integers(0, len(RUNS)))]; S = sources_for(a, b); sname = list(S)[k % len(S)]
        st = T.streams(S[sname]); alg, mode, typ, d = st[int(rng.integers(0, len(st)))]
        rule = list(T.H.RULES)[k % 4]
        if typ != 'hex': alg, mode, typ, d = [x for x in st if x[2] == 'hex'][0]
        pc, _ = T.H6.program(lm.heldout_text(T.W, rng), d, rule, 0, 0, 'beau', int(T.C[b - 1]), keep=(2, 7, 11))
        ct = T.C.copy(); ct[b:b + T.W] = pc
        r = max(x for x in sweep(ct) if x[1] == a)
        good = r[0] >= T.BAR and r[4] == sname and r[5:7] == (alg, mode); ok += good
        print('CONTROL', a, b, sname, alg, mode, rule, round(r[0], 1), r[4:], 'PASS' if good else 'FAIL', flush=True)
    t = time.time(); res = sorted(sweep(), reverse=True)
    json.dump(dict(runs=len(RUNS), n=len(res), controls=int(ok), top=[list(map(str, x)) for x in res[:20]], logged=[list(map(str, x)) for x in res if x[0] >= T.LOG]), open(OUT + 'run.json', 'w'), indent=1)
    print('red runs', len(RUNS), 'alignments', len(res), 'controls', ok, 'best', [round(res[0][0], 1)] + list(res[0][1:]), '>=25:', sum(x[0] >= T.LOG for x in res), round(time.time() - t), 's')
