# NM2 + NM3: whole-family search on 200 synthetic LP2s (shuffled English), 20 planted controls, then LP2.
# Checkpoints one JSON line per job in results/nm23_jobs.jsonl; rerun resumes.
import sys, json, os, numpy as np, multiprocessing as mp
sys.path.insert(0, '/mnt/project-files/nature-math/scripts'); import nm
OUT = '/mnt/project-files/nature-math/results/nm23_jobs.jsonl'
TR, TE = nm.corpora(); TE.pop('mobydick2', None)   # same book as melville-moby_dick in TRAIN (amendment 1)
M = nm.model([np.array(sum(v, [])) for v in TR.values()]); TEN = sorted(TE)
def small_families(L):
    best = {}
    for b in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        for o in (0, 1):
            s = nm.sigma_vdc(b, o)
            for d in (1, 2):
                v = nm.score(nm.apply(L, s, d), M)
                if v > best.get('vdc', (-1e9,))[0]: best['vdc'] = (v, b, o, d)
    for orient in (0, 1):
        for off in range(221):
            s = nm.sigma_crt(orient, off)
            for d in (1, 2):
                v = nm.score(nm.apply(L, s, d), M)
                if v > best.get('crt', (-1e9,))[0]: best['crt'] = (v, orient, off, d)
    return best
def planted(j, rng, P):
    if j < 5: return ('golden', nm.sigma_alpha(1 / nm.PHI), int(rng.integers(1, 3)))
    if j < 15:
        a = float(rng.random()); return ('alpha=%.9f' % a, nm.sigma_alpha(a), int(rng.integers(1, 3)))
    if j < 18:
        b = int(rng.choice([2, 3, 5, 7])); return ('vdc%d' % b, nm.sigma_vdc(b, 0), int(rng.integers(1, 3)))
    return ('crt', nm.sigma_crt(int(rng.integers(0, 2)), int(rng.integers(0, 221))), int(rng.integers(1, 3)))
def job(spec):
    kind, k = spec; rng = np.random.default_rng(1000 + k + (0 if kind == 'null' else 50000))
    P = nm.chunk(TE[TEN[k % len(TEN)]], rng); rec = dict(kind=kind, k=k, src=TEN[k % len(TEN)], ordered=nm.score(P, M))
    if kind == 'null': C = rng.permutation(P)
    else:
        lab, sig, d = planted(k, rng, P); C = nm.plant(P, sig, d); rec.update(plant=lab, plant_dir=d)
    rec['as_is'] = nm.score(C, M); r = nm.farey(C, M); rec.update(nm2=r['best'], alpha=r['alpha'], dir=r['dir'], n=r['n'])
    rec['nm3'] = {k2: list(v) for k2, v in small_families(C).items()}
    return rec
if __name__ == '__main__':
    done = set()
    if os.path.exists(OUT):
        for line in open(OUT): r = json.loads(line); done.add((r['kind'], r['k']))
    specs = [('ctrl', k) for k in range(20)] + [('null', k) for k in range(200)]
    specs = [s for s in specs if s not in done]; print(len(specs), 'jobs to run', flush=True)
    with mp.Pool(4) as pool, open(OUT, 'a') as f:
        for rec in pool.imap_unordered(job, specs):
            f.write(json.dumps(rec) + '\n'); f.flush(); print(rec['kind'], rec['k'], round(rec['nm2'], 1), rec.get('plant', ''), flush=True)
