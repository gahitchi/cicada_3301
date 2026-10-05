import sys, os, json, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T251'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
from multiprocessing import Pool
from bench import data
from wordhead import gibbs
STARTS = json.loads(os.environ.get('STARTS', '[0, 729, 1874, 3603, 5506, 6527, 7960, 9640, 12648]')); WW = int(os.environ.get('WW', '36'))
exec(open('/mnt/project-files/lab-architecture/tests/T251/smoke_w.py').read().split('for kind, sd in')[0].replace('U, W = 13, int(sys.argv[1]) if len(sys.argv) > 1 else 24', 'U, W = len(STARTS), WW'))
L2 = data.lp2(); C = L2.c.astype(np.int64); N = len(C)
STARTS = json.loads(os.environ.get('STARTS', '[0, 729, 1874, 3603, 5506, 6527, 7960, 9640, 12648]')); DC = STARTS
TAG = os.environ.get('TAG', 'red9')
def lp2_heads():
    H = []; SEG = []
    for s in DC:
        h = C[s:s + W]; wid = L2.word[s:s + W]; segs = []
        for w in np.unique(wid):
            idx = np.flatnonzero(wid == w); a, b = idx[0], idx[-1] + 1
            full = np.sum(L2.word == w) == (b - a)
            if full: segs.append((int(a), int(b)))
        H.append(h); SEG.append(segs)
    return np.array(H), SEG
RH, RSEG = lp2_heads()
def rand_heads(rng):
    H = []
    for u in range(U):
        out = []; last = -1
        for _ in range(W):
            while True:
                y = int(rng.integers(0, 29))
                if y != last or rng.random() > 0.8: break
            out.append(y); last = y
        H.append(out)
    return np.array(H)
def job(spec):
    kind, sign, seed = spec; rng = np.random.default_rng(seed)
    if kind == 'real': H, SEG = RH, RSEG
    elif kind == 'N1': H, SEG = rand_heads(rng), RSEG
    else: H, SEG, _ = heads(rng, kind == 'control')
    if sign == 'beau': H = (-H) % 29
    tot, K, R = gibbs(H, SEG, rng, sweeps=300, chains=12, b1=2.0)
    return dict(kind=kind, sign=sign, seed=seed, score=tot, K=K.tolist(), R=R.tolist())
if __name__ == '__main__':
    specs = [('real', s, 0) for s in ('vig', 'beau')] + [('control', 'vig', 26000 + k) for k in range(5)] + [('N2', 'vig', 26100 + k) for k in range(20)] + [('N1', 'vig', 26200 + k) for k in range(100)]
    CK = '/mnt/project-files/lab-architecture/tests/T260/jobs_' + TAG + '.jsonl'
    R = [json.loads(l) for l in open(CK)] if os.path.exists(CK) else []
    done = {(r['kind'], r['sign'], r['seed']) for r in R}; todo = [s for s in specs if tuple(s) not in done]
    with Pool(4) as pool, open(CK, 'a') as fh:
        for r in pool.imap_unordered(job, todo): R.append(r); fh.write(json.dumps(r) + '\n'); fh.flush()
    n1 = np.array([r['score'] for r in R if r['kind'] == 'N1']); n2 = np.array([r['score'] for r in R if r['kind'] == 'N2'])
    summ = {s: dict(real=[r['score'] for r in R if r['kind'] == 'real' and r['sign'] == s][0]) for s in ('vig', 'beau')}
    for s in summ: summ[s].update(N1_mean=float(n1.mean()), N1_max=float(n1.max()), P=float(np.mean(n1 >= summ[s]['real'])))
    summ['controls'] = [dict(score=r['score'], recovered=bool(r['score'] > n2.max())) for r in R if r['kind'] == 'control']; summ['N2_max'] = float(n2.max())
    json.dump(dict(summary=summ, heads_words=[[int(b - a) for a, b in s] for s in RSEG]), open('/mnt/project-files/lab-architecture/tests/T260/result_' + TAG + '.json', 'w'), indent=1)
    print(json.dumps(summ, indent=1))
