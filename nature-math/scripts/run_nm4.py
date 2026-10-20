import sys, json, os, numpy as np, multiprocessing as mp
sys.path.insert(0, '/mnt/project-files/nature-math/scripts'); import nm, nm4
OUT = '/mnt/project-files/nature-math/results/nm4_jobs.jsonl'
TR, TE = nm.corpora(); TE.pop('mobydick2', None); M = nm.model([np.array(sum(v, [])) for v in TR.values()]); TEN = sorted(TE)
def job(spec):
    kind, k = spec
    if kind == 'null':
        rng = np.random.default_rng(1000 + k); P = nm.chunk(TE[TEN[k % len(TEN)]], rng); C = rng.permutation(P); rec = dict(kind=kind, k=k)
    elif kind == 'lp2': C = nm.lp2(); rec = dict(kind='lp2', k=0)
    else:
        rng = np.random.default_rng(7000 + k); P = nm.chunk(TE[TEN[k % len(TEN)]], rng); d = int(rng.integers(1, 3)); x = np.arange(1, nm.N + 1, dtype=np.int64)
        if k < 4: p = int(rng.choice(nm4.PS)); j = int(rng.choice(nm4.PR[p][1])); sig = nm4.pr_sigmas(p, np.array([j]))[0]; lab = 'PR p%d j%d' % (p, j)
        elif k < 8:
            p = int(rng.choice(nm4.PS)); e = int(rng.choice([e for e in range(3, 200) if np.gcd(e, p - 1) == 1])); sig = np.argsort(nm4.powmod(x, e, p), kind='stable'); lab = 'PW p%d e%d' % (p, e)
        else: lab = ['phi', 'spf'][k - 8]; sig = nm4.AR[lab]
        C = nm.plant(P, sig, d); rec = dict(kind='ctrl', k=k, plant=lab, d=d, ordered=nm.score(P, M))
    rec['fam'] = nm4.families(C, M); return rec
if __name__ == '__main__':
    done = set()
    if os.path.exists(OUT):
        for line in open(OUT): r = json.loads(line); done.add((r['kind'], r['k']))
    specs = [s for s in [('ctrl', k) for k in range(10)] + [('null', k) for k in range(200)] + [('lp2', 0)] if s not in done]
    with mp.Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as pool, open(OUT, 'a') as f:
        for rec in pool.imap_unordered(job, specs):
            f.write(json.dumps(rec) + '\n'); f.flush(); print(rec['kind'], rec['k'], {k: v[0] if isinstance(v, (list, tuple)) else '' for k, v in rec['fam'].items()}, flush=True)
