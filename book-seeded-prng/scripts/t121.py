"""T121: coin-aware page-0 sweep of default-style seeds: Unix seconds 2012-01-01..2017-01-01 and every seed < 2^24, 9 generators,
programs with the coin drawn from the generator (cm1-cm3; outside-coin cm0 was covered by T20/T21/T24). 300-rune window at stream start,
abandon at 40 runes below -0.30; hits above -0.35 kept. Resumable: one result file per (family, chunk).
python3 t121.py control | run"""
import sys, os, json, ctypes, random, time, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '.'); import bsplib as B
import t122; L = t122.L                     # engine: libbsp_t122.so (B.lib set by t122; setup() loads data into it)
FAMS = ['py3', 'php7', 'php5', 'ruby', 'rubyg', 'java', 'perl', 'glibc', 'msvc']
T0, T1 = 1325376000, 1483228800            # 2012-01-01, 2017-01-01 UTC
RANGES = [('lt2^24', 0, 1 << 24), ('unix2012-2016', T0, T1)]
CHUNK = 1 << 20
OUT = '../results/t121'
def progs(fam): return [p for p in B.programs(fam) if p[2] != 0]
def arr(P, i): return np.array([p[i] for p in P], dtype=np.int32)
def sweep(fam, lo, hi, thr=-0.35):
    return t122.sweep(fam, lo, hi)[:2]          # two-stage engine (switched mid-run, lossless per T122 calibration)
def sweep_v1(fam, lo, hi, thr=-0.35):
    P = progs(fam); f = B.FAM[fam]; maps, cfs, cms = arr(P, 0), arr(P, 1), arr(P, 2)
    hits = np.zeros(4 * 5000, dtype=np.float32); b = ctypes.c_float(-99)
    nh = L.sweep_range(f['raw'], f['init'] if f['init'] < 2 else 0, ctypes.c_uint32(lo), ctypes.c_uint32(hi), maps.ctypes.data_as(ctypes.c_void_p),
                       cfs.ctypes.data_as(ctypes.c_void_p), cms.ctypes.data_as(ctypes.c_void_p), len(P), 0, 300, ctypes.c_float(-0.3),
                       ctypes.c_float(thr), hits.ctypes.data_as(ctypes.c_void_p), 5000, ctypes.byref(b))
    h = hits[:4 * nh].reshape(-1, 4); out = []
    for r in h:
        s = int(np.frombuffer(np.float32(r[1]).tobytes(), dtype=np.uint32)[0])
        out.append(dict(score=float(r[0]), seed=s, mode=int(r[2]), prog=list(P[int(r[3])])))
    return b.value, out
_ct = [None]
def init(ct): B.setup(ct)
def job(a):
    fam, tag, lo, hi = a; fn = '%s/%s_%s_%d.json' % (OUT, fam, tag, lo)
    if os.path.exists(fn): return fam, tag, json.load(open(fn))['best']
    t = time.time(); t122.SWEEP_BESTIOC[0] = 0.0; best, hits = sweep(fam, lo, hi)
    json.dump(dict(fam=fam, range=tag, lo=lo, hi=hi, engine=t122.ENGINE, best_ioc=t122.SWEEP_BESTIOC[0], best=best, hits=sorted(hits, key=lambda h: -h['score'])[:50], sec=round(time.time() - t)), open(fn + '.tmp', 'w'))
    for _ in range(5):                       # shared folder can drop a fresh .tmp: retry, then write in place
        try: os.replace(fn + '.tmp', fn); break
        except FileNotFoundError: time.sleep(2)
    else: json.dump(dict(fam=fam, range=tag, lo=lo, hi=hi, engine=t122.ENGINE, best_ioc=t122.SWEEP_BESTIOC[0], best=best, hits=sorted(hits, key=lambda h: -h['score'])[:50]), open(fn, 'w'))
    return fam, tag, best
def iocjob(a):
    fam, lo, hi, fn = a; t122.SWEEP_BESTIOC[0] = 0.0; t = time.time()
    best, hits, ns = t122.sweep(fam, lo, hi, a40=99.0)
    json.dump(dict(fam=fam, lo=lo, hi=hi, engine=t122.ENGINE + '-ioc-only', best_ioc=t122.SWEEP_BESTIOC[0], hits=hits[:50], sec=round(time.time() - t)), open(fn + '.tmp', 'w'))
    os.replace(fn + '.tmp', fn); return fam, 0
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1] == 'control':
        rng = random.Random(121); res = []
        for fam in FAMS:
            for tag, lo, hi in RANGES:
                seed = rng.randrange(lo, hi); prog = rng.choice(progs(fam)); mode = rng.randrange(3)
                ct, pl = B.plant_aligned(fam, seed, prog, mode, 0, rng=rng, digraph=rng.random() < 0.3); B.setup(ct)
                a = max(lo, seed - 300); best, hits = sweep(fam, a, a + 600)
                top = max(hits, key=lambda h: h['score']) if hits else None
                ok = bool(top and top['seed'] == seed and top['mode'] == mode and top['prog'] == list(prog))
                res.append(dict(fam=fam, range=tag, seed=seed, prog=list(prog), mode=mode, top=top, n_hits=len(hits), passed=ok))
                print('CONTROL', fam, tag, seed, prog, mode, '->', top and (top['seed'], top['prog'], top['mode'], round(top['score'], 3)), 'hits', len(hits), 'PASS' if ok else 'FAIL', flush=True)
        B.setup(); json.dump(res, open(OUT + '/controls.json', 'w'), indent=1)
        print('controls passed %d/%d' % (sum(r['passed'] for r in res), len(res)))
    elif sys.argv[1] == 'iocfix':
        # chunks finished before the order-free amendment: rerun with only the IoC gates (uni/oracle gate disabled)
        import glob
        todo = []
        for fn in sorted(glob.glob(OUT + '/*_*.json')):
            if fn.endswith('_ioc.json') or 'controls' in fn: continue
            d = json.load(open(fn))
            if d.get('engine') != t122.ENGINE and not os.path.exists(fn[:-5] + '_ioc.json'): todo.append((d['fam'], d['lo'], d['hi'], fn[:-5] + '_ioc.json'))
        print('iocfix jobs', len(todo), flush=True)
        with Pool(4, initializer=init, initargs=(B.REAL,)) as p:
            for k, _ in enumerate(p.imap_unordered(iocjob, todo)):
                if k % 20 == 0: print('iocfix done', k, flush=True)
        print('IOCFIX FINISHED', flush=True)
    else:
        jobs = [(fam, tag, a, min(hi, a + CHUNK)) for tag, lo, hi in RANGES for fam in FAMS for a in range(lo, hi, CHUNK)]
        print('jobs', len(jobs), flush=True); t = time.time(); done = 0; best = -99
        with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4, initializer=init, initargs=(B.REAL,)) as p:
            for fam, tag, b in p.imap_unordered(job, jobs):
                done += 1; best = max(best, b)
                if done % 20 == 0: print('done %d/%d best %.3f %ds' % (done, len(jobs), best, time.time() - t), flush=True)
        print('FINISHED best %.3f' % best, flush=True)
