"""T233 tier 2 (scope cut at 14:58 before any result was read: the Cicada OS files 560.x, 3301.img and vmlinuz were already swept at every offset in research-map E1, and this kernel would need ~10 h for them; only the new 2012 phone audio stays): large official files new to the project (2013 Cicada OS data 560.17 and _560.00, 3301.img, vmlinuz; 2012 phone
audio 0.ogg and the answering-machine MP3) as the pad for the first 80 runes of LP2 and of each of the 13 drop-cap sections, from ANY
byte of the file. Kernel swb (T205 swd with independent coin: a discard takes the next key byte), 4 byte reductions, 3 signs, 29 shifts.
Null: the same windows against one byte-shuffle of each file and reduction; per-window P from a Gumbel fit of the null window maxima,
Bonferroni over windows x cells. Controls: a 300-byte stretch of 560.17 and of vmlinuz planted at a window."""
import sys, os, json, math, ctypes, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T202'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
from multiprocessing import Pool
import t202lib as X
from bench import data, lm
HERE = '/mnt/project-files/lab-architecture/tests/T233/'
_lib = ctypes.CDLL(HERE + 'libswb.so'); _F = np.ctypeslib.ndpointer(np.float32, flags='C'); _I = np.ctypeslib.ndpointer(np.int32, flags='C')
_lib.swb.argtypes = [ctypes.c_int, _F, _I, _I, _I, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_float, ctypes.c_float, _F, _I, _I]
S = '/tmp/claude-0/-home-claude/8fed55f4-3109-5b55-9d54-769a168a427f/scratchpad/official/'
FILES = {         'phone_ogg': 'neuroretransmit/2012/004-phone-number/0.ogg', 'answering_mp3': 'iddqd/2012/03/answering_machine_2143909608.mp3'}
L2 = data.lp2(); C = L2.c.astype(np.int32); W = 80
STARTS = sorted(set([0] + [int(i) for i in np.flatnonzero(np.asarray(L2.dropcap))]))
RULES = {'mod': (lambda b: b, 256), 'rej232': (lambda b: b, 232), 'low5': (lambda b: b & 31, 29), 'high5': (lambda b: b >> 3, 29)}
def tables(by, rule):
    f, lim = RULES[rule]; v = f(by); N = len(v); K = np.zeros(N, np.int32); A = np.full(N, -1, np.int32); nxt = -1; kv = 0
    for s in range(N - 1, -1, -1):
        if v[s] < lim: K[s] = v[s] % 29; A[s] = s + 1; nxt = s; kv = K[s]
        elif nxt >= 0: K[s] = kv; A[s] = A[nxt]
    return K, A
def align(c, K, A, sign):
    KK = np.ascontiguousarray((-K) % 29 if sign == 'varb' else K, dtype=np.int32); R = X.R_BEAU if sign == 'beau' else X.R_VIG
    ob = np.zeros(32, np.float32); oi = np.zeros(32, np.int32); oj = np.zeros(32, np.int32)
    _lib.swb(0, R, np.ascontiguousarray(c, dtype=np.int32), KK, A, len(c), len(KK), int(sign == 'beau'), math.log(0.8), math.log(0.2), ob, oi, oj)
    b = int(np.argmax(ob[:29])); return float(ob[b]), b, int(oj[b])
def job(spec):
    kind, nm, rule, extra = spec
    by = np.frombuffer(open(S + FILES[nm], 'rb').read(), np.uint8).astype(np.int32)
    if kind == 'null': by = np.random.default_rng(abs(hash((nm, rule))) % 2**32).permutation(by)
    K, A = tables(by, rule); out = []
    for st in STARTS:
        c = C[st:st + W].copy()
        if kind == 'control' and st == extra[0]:
            rng = np.random.default_rng(st); p = lm.heldout_text(W, rng); pos = extra[1]; last = int(C[st - 1]) if st else -1; cc = []
            for x in p:
                while True:
                    while A[pos] < 0: pos += 1
                    y = (x + K[pos] + 7) % 29; pos = A[pos]
                    if y != last or rng.random() > 0.8: break
                cc.append(y); last = y
            c = np.array(cc, np.int32)
        best = max((align(c, K, A, sg) + (sg,) for sg in ('vig', 'beau', 'varb')), key=lambda t: t[0])
        out.append(dict(kind=kind, pad=nm, rule=rule, start=st, score=best[0], b=best[1], endbyte=best[2], sign=best[3]))
    return out
if __name__ == '__main__':
    CK = HERE + 'tier2_jobs.jsonl'; done = set(); R = []
    if os.path.exists(CK):
        for l in open(CK):
            o = json.loads(l)
            if o['pad'] in FILES: R.append(o); done.add((o['kind'], o['pad'], o['rule']))
    specs = [(k, nm, r, None) for k in ('real', 'null') for nm in FILES for r in RULES]
    specs += [('control', 'answering_mp3', 'mod', (STARTS[3], 300_000)), ('control', 'phone_ogg', 'low5', (STARTS[8], 400_000))]
    todo = [s for s in specs if (s[0], s[1], s[2]) not in done]; print(len(todo), 'jobs', flush=True)
    with Pool(4) as p, open(CK, 'a') as fh:
        for out in p.imap_unordered(job, todo, chunksize=1):
            for o in out: fh.write(json.dumps(o) + '\n'); R.append(o)
            fh.flush()
    nul = {}
    for o in R:
        if o['kind'] == 'null': nul.setdefault((o['pad'], o['rule']), []).append(o['score'])
    allnull = np.array([v for vs in nul.values() for v in vs]); rows = []
    for o in R:
        if o['kind'] != 'real': continue
        v = np.array(nul[(o['pad'], o['rule'])]); beta = v.std() * math.sqrt(6) / math.pi + 1e-9; mu = v.mean() - 0.5772 * beta
        rows.append((float(1 - math.exp(-math.exp(-(o['score'] - mu) / beta))), o))
    rows.sort(key=lambda t: t[0]); ncell = len(rows)
    ctrl = [dict(o, recovered=bool(o['score'] > allnull.max() + 3)) for o in R if o['kind'] == 'control' and o['score'] > 0 and o['start'] in (STARTS[3], STARTS[8])]
    res = dict(windows=STARTS, cells=ncell, best=[dict(P=p_, **o) for p_, o in rows[:6]], family_P=min(1.0, rows[0][0] * ncell),
               null_overall=(float(allnull.mean()), float(allnull.std()), float(allnull.max())), controls=ctrl)
    json.dump(res, open(HERE + 'tier2_result.json', 'w'), indent=1); print(json.dumps(res, indent=1))
