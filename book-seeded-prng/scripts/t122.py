"""T122: the rest of the 2^32 page-0 seed space (seeds 2^24..2^32-1; below 2^24 done in T121), coin-aware programs (cm1-cm3), 9 generators,
likeliest first. Two-stage engine sweep_range2 (libbsp_t122.so): 40-rune prefilter at a40 = -0.15 (true-path page-0 scores: min -0.06 of 3,000
held-out plaintexts), survivors decoded over 300 runes; hits above -0.35 kept. Resumable: one file per (generator, 2^22-seed chunk).
python3 t122.py control | run [procs]"""
import sys, os, json, ctypes, random, time, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '.'); import bsplib as B
L = ctypes.CDLL(os.path.abspath('libbsp_t122b.so')); L.decode.restype = ctypes.c_float; L.decode_ioc.restype = ctypes.c_float; B.lib = L
ENGINE = 'v3-orderfree'   # Amendment 1: IoC gates (40 runes >= 33 pairs, 100 runes >= 230 pairs), IoC >= 1.40 over 300 runes also a hit
P40, P100, ITHR = 33, 230, 1.40
ORDER = ['py3', 'php7', 'java', 'php5', 'perl', 'glibc', 'msvc', 'rubyg', 'ruby']
A40 = -0.15; THR = -0.35; CHUNK = 1 << 22; OUT = '../results/t122'
def progs(fam): return [p for p in B.programs(fam) if p[2] != 0]
def arr(P, i): return np.array([p[i] for p in P], dtype=np.int32)
SWEEP_BESTIOC = [0.0]
def sweep(fam, lo, hi, a40=A40):
    P = progs(fam); f = B.FAM[fam]; maps, cfs, cms = arr(P, 0), arr(P, 1), arr(P, 2)
    hits = np.zeros(5 * 5000, dtype=np.float32); b = ctypes.c_float(-99); bi = ctypes.c_float(0); ns = ctypes.c_long(0)
    nh = L.sweep_range3(f['raw'], f['init'] if f['init'] < 2 else 0, ctypes.c_uint32(lo), ctypes.c_uint32(hi), maps.ctypes.data_as(ctypes.c_void_p),
                        cfs.ctypes.data_as(ctypes.c_void_p), cms.ctypes.data_as(ctypes.c_void_p), len(P), 300, ctypes.c_float(a40), P40, P100, ctypes.c_float(THR),
                        ctypes.c_float(ITHR), hits.ctypes.data_as(ctypes.c_void_p), 5000, ctypes.byref(b), ctypes.byref(bi), ctypes.byref(ns))
    out = []
    for r in hits[:5 * nh].reshape(-1, 5):
        out.append(dict(score=float(r[0]), seed=int(np.frombuffer(np.float32(r[1]).tobytes(), dtype=np.uint32)[0]), mode=int(r[2]), prog=list(P[int(r[3])]), ioc=float(r[4])))
    SWEEP_BESTIOC[0] = max(SWEEP_BESTIOC[0], bi.value)
    return b.value, out, ns.value
def init(ct): B.setup(ct)
def job(a):
    fam, lo, hi = a; fn = '%s/%s_%d.json' % (OUT, fam, lo)
    if os.path.exists(fn): return fam, json.load(open(fn))['best']
    t = time.time(); SWEEP_BESTIOC[0] = 0.0; best, hits, ns = sweep(fam, lo, hi)
    json.dump(dict(fam=fam, lo=lo, hi=hi, engine=ENGINE, best=best, best_ioc=SWEEP_BESTIOC[0], n_stage2=ns, hits=sorted(hits, key=lambda h: -h['score'])[:50], sec=round(time.time() - t)), open(fn + '.tmp', 'w'))
    os.replace(fn + '.tmp', fn); return fam, best
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1] == 'run' and os.path.exists(OUT + '/HOLD'):
        print('T122 held (results/t122/HOLD present): waiting for the user\'s choice', flush=True); sys.exit(0)
    if sys.argv[1] == 'control':
        rng = random.Random(1220); res = []
        for fam in ORDER:
            for rep in range(2):
                seed = rng.randrange(1 << 24, 1 << 32); prog = rng.choice(progs(fam)); mode = rng.randrange(3)
                ct, pl = B.plant_aligned(fam, seed, prog, mode, 0, rng=rng, digraph=rng.random() < 0.3); B.setup(ct)
                best, hits, ns = sweep(fam, seed - 300, seed + 300)
                top = max(hits, key=lambda h: h['score']) if hits else None
                ok = bool(top and top['seed'] == seed and top['mode'] == mode and top['prog'] == list(prog))
                res.append(dict(fam=fam, seed=seed, prog=list(prog), mode=mode, top=top, n_hits=len(hits), passed=ok))
                print('CONTROL', fam, seed, prog, mode, '->', top and (top['seed'], top['prog'], top['mode'], round(top['score'], 3)), 'hits', len(hits), 'PASS' if ok else 'FAIL', flush=True)
        json.dump(res, open(OUT + '/controls.json', 'w'), indent=1); print('controls passed %d/%d' % (sum(r['passed'] for r in res), len(res)))
    else:
        jobs = [(fam, a, a + CHUNK) for fam in ORDER for a in range(1 << 24, 1 << 32, CHUNK)]
        print('jobs', len(jobs), flush=True); t = time.time(); done = 0; best = {}
        with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4, initializer=init, initargs=(B.REAL,)) as p:
            for fam, b in p.imap(job, jobs):          # ordered: generators finish in ORDER
                done += 1; best[fam] = max(best.get(fam, -99), b)
                if done % 16 == 0: print('done %d/%d %s best %.3f %ds' % (done, len(jobs), fam, best[fam], time.time() - t), flush=True)
        print('FINISHED', json.dumps(best), flush=True)
