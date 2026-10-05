"""T235: the 19 questions of Cicada's 2013 fourth onion (exact-originals/questions_2013.txt) as LP2 key material.
A (hash of X): each question's id, text, upper-case text, letters-only text, id+text, and the whole set, hashed by T220's 4 hashes x
chain/counter, hex and byte rules, scored on the first 80 runes of every LP2 page and drop-cap section (T220 bar 30).
B (running key): the questions in Gematria runes (book spelling), in file order and reversed, as a running key from any letter at any
LP2 rune, a*x+b (a 1..28), 3 signs, skip rule (sw4); null 6 shuffles of the key letters (Gumbel); controls 2 plants."""
import sys, json, re, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T205'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T202'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
import importlib.util as _iu; _sp = _iu.spec_from_file_location('t220test', '/mnt/project-files/lab-architecture/tests/T220/test.py'); T = _iu.module_from_spec(_sp); _sp.loader.exec_module(T)
from multiprocessing import Pool
import t202lib as X
from bench import gp, cipher, controls
OUT = '/mnt/project-files/lab-architecture/tests/T235/'
Q = [l.rstrip('\n').split('\t', 1) for l in open('/mnt/project-files/exact-originals/questions_2013.txt') if not l.startswith('#') and '\t' in l]
assert len(Q) == 19, len(Q)
def srcs():
    S = {}
    for qid, t in Q:
        S[qid + ':id'] = qid.encode(); S[qid + ':text'] = t.encode(); S[qid + ':upper'] = t.upper().encode()
        S[qid + ':letters'] = re.sub('[^A-Za-z]', '', t).upper().encode(); S[qid + ':idtext'] = (qid + ' ' + t).encode()
    S['all:text'] = '\n'.join(t for _, t in Q).encode(); S['all:lines'] = '\n'.join(q + '\t' + t for q, t in Q).encode()
    return S
SRC = srcs()
def partA(u):
    kind, img, i = u; c = np.ascontiguousarray(T.C[i:i + T.W], dtype=np.int32); res = []
    for sname, seed in SRC.items():
        for alg, mode, typ, d in T.streams(seed):
            rules = [(r, T.H.tables(d, r)) for r in T.H.RULES] if typ == 'hex' else [(r, T.tables_byte(d, r)) for r in T.BYTE_RULES]
            for rule, (K, A) in rules:
                for sg in ('vig', 'beau', 'varb'): res.append((T.H.score0(c, K, A, sg)[0], kind, img, i, sname, alg, mode, rule, sg))
    return max(res)
def runes(t): return np.array([int(x) for w in re.findall(r"[A-Za-z]+", t) for x in gp.letters(w.upper())], np.int64)
KEY = np.concatenate([runes(t) for _, t in Q]); C = T.C.astype(np.int64)
def partB(spec):
    kind, rev, k = spec; K = KEY[::-1].copy() if rev else KEY.copy(); rng = np.random.default_rng(2350 + k + 100 * rev); c = C
    if kind == 'null': K = rng.permutation(K)
    if kind == 'control':
        at = int(rng.integers(10, len(C) - 300)); off = int(rng.integers(0, len(K) - 300))
        c, _, _ = controls.plant(cipher.KeySource(keys=(3 * K[off:off + 300] + 4) % 29), at, n=120, rng=rng, sign=('vig', 'beau')[k % 2])
    r = X.best_affine4(c, K); return dict(kind=kind, rev=rev, k=k, score=r['score'], end=r['end'])
if __name__ == '__main__':
    with Pool(4) as p:
        RA = sorted(p.map(partA, T.UNITS), reverse=True)
        RB = p.map(partB, [('real', r, 0) for r in (0, 1)] + [('null', r, k) for r in (0, 1) for k in range(6)] + [('control', 0, k) for k in range(2)])
    nul = np.array([o['score'] for o in RB if o['kind'] == 'null']); beta = nul.std() * np.sqrt(6) / np.pi; mu = nul.mean() - 0.5772 * beta
    real = [dict(o, P=float(1 - np.exp(-np.exp(-(o['score'] - mu) / beta)))) for o in RB if o['kind'] == 'real']
    out = dict(key_letters=int(len(KEY)), A=dict(units=len(T.UNITS), best=[list(map(str, x)) for x in RA[:5]], passed=bool(RA[0][0] >= T.BAR)),
               B=dict(real=real, family_P=min(1.0, 2 * min(r['P'] for r in real)), null=(float(nul.mean()), float(nul.std()), float(nul.max())),
                      controls=[dict(o, recovered=bool(o['score'] > nul.max() + 3)) for o in RB if o['kind'] == 'control']))
    json.dump(out, open(OUT + 'result.json', 'w'), indent=1, default=str); print(json.dumps(out, indent=1, default=str))
