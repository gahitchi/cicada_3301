"""T201 runner: python3 test.py null | control | run [procs] | finish"""
import sys, os, json, time, math, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T211'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
import t211lib as X
from bench import data, lm, cipher, run
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/results/'
EP = '/mnt/project-files/external/primary/'
FILES = {'interconnectedness': EP + '2014-2017/2014/signed_interconnectedness_decoded.bin', '761mp3': EP + 'iddqd/2013/02/761.MP3',
         'folly': EP + 'iddqd/2013/02/folly'}
RED = ('mod', 'rej232', 'low5', 'high5'); SIGNS = X.SIGNS
C = data.lp2().c

def reduce(b, r):
    b = np.frombuffer(b, dtype=np.uint8).astype(np.int64)
    if r == 'mod': return b % 29
    if r == 'rej232': return b[b < 232] % 29
    if r == 'low5': x = b & 31; return x[x < 29]
    x = b >> 3; return x[x < 29]

def key(name, r, rev):
    b = open(FILES[name], 'rb').read()
    return reduce(b[::-1] if rev else b, r)

def job(a):
    name, r, rev, sg = a; fn = OUT + 'real_%s_%s_%d_%s.json' % a
    if os.path.exists(fn): return json.load(open(fn))
    t = time.time(); K = key(name, r, rev); res = X.align(C, K, sg, 0)
    out = dict(file=name, red=r, rev=rev, sign=sg, N=int(len(K)), score=res['score'], start=res['start'], end=res['end'], sec=round(time.time() - t))
    json.dump(out, open(fn + '.tmp', 'w')); os.replace(fn + '.tmp', fn); return out

def nulljob(a):
    name, r, sg, size, rep = a; fn = OUT + 'null_%s_%s_%s_%d_%d.json' % a
    if os.path.exists(fn): return json.load(open(fn))
    rng = np.random.default_rng(hash(a) % 2**32); K = key(name, r, False)
    if size == 0: size = len(K)
    st = int(rng.integers(0, max(1, len(K) - size))); K = rng.permutation(K[st:st + size])
    res = X.align(C, K, sg, 0); out = dict(file=name, red=r, sign=sg, N=int(len(K)), score=res['score'], size=size, rep=rep)
    json.dump(out, open(fn, 'w')); return out

def fit(red=None):
    ns = [json.load(open(OUT + f)) for f in os.listdir(OUT) if f.startswith('null_')]
    if red is not None: ns = [n for n in ns if n['red'] == red]
    x = np.array([math.log(n['N']) for n in ns]); y = np.array([n['score'] for n in ns])
    b, a = np.polyfit(x, y, 1); resid = y - (a + b * x)
    return dict(a=float(a), b=float(b), sd=float(resid.std()), n=len(ns), max_resid=float(resid.max()))

def pred(N, f): return f['a'] + f['b'] * math.log(N)

if __name__ == '__main__':
    mode = sys.argv[1]; P = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    if mode == 'null':
        jobs = [(nm, r, sg, size, 0) for nm in ('interconnectedness', '761mp3') for r in ('mod', 'rej232') for sg in SIGNS for size in (250_000, 1_000_000)]
        with Pool(P) as p: res = p.map(nulljob, jobs)
        print(json.dumps(fit()))
    elif mode == 'null2':
        # added 2026-10-03 ~19:40 local, mid-run: the first nulls covered only mod/rej232 of the two big files (see prereg deviation)
        jobs = [(nm, r, sg, size, 0) for nm in ('interconnectedness', '761mp3') for r in ('low5', 'high5') for sg in SIGNS for size in (250_000, 1_000_000)]
        jobs += [('folly', r, sg, 0, rep) for r in RED for sg in SIGNS for rep in range(3)]
        with Pool(P) as p: res = p.map(nulljob, jobs)
        for r in RED: print(r, json.dumps(fit(r)))
    elif mode == 'control':
        f = fit(); rng = np.random.default_rng(201); res = []
        for i in range(6):
            nm = ['interconnectedness', '761mp3', 'folly'][i % 3]; r = RED[int(rng.integers(0, 4))]; rev = bool(rng.integers(0, 2)); sg = SIGNS[int(rng.integers(0, 3))]
            K = key(nm, r, rev); ks = int(rng.integers(0, max(1, len(K) - 2000)))
            p = lm.heldout_text(300, rng); src = cipher.KeySource(keys=K[ks:ks + 1500])
            at = int(rng.integers(1, len(C) - 400)); prev = int(C[at - 1])
            c, used, ev = cipher.encrypt(p, src, coin='independent', q=0.8, sign={'vig': 'vig', 'beau': 'beau', 'varb': 'varb'}[sg], rng=rng, prev=prev)
            ct = C.copy(); ct[at:at + 300] = c
            lo = max(0, ks - 150_000); W = K[lo:lo + 300_000]
            res_ = X.align(ct, W, sg, 0); bar = pred(len(K), f) + 4
            ok = bool(res_['score'] > bar and at - 20 <= res_['start'][0] <= at + 300)
            res.append(dict(file=nm, red=r, rev=rev, sign=sg, at=at, score=res_['score'], bar=bar, start=res_['start'], passed=ok))
            print('CONTROL', nm, r, rev, sg, at, round(res_['score'], 1), 'bar', round(bar, 1), res_['start'], 'PASS' if ok else 'FAIL', flush=True)
        json.dump(res, open(OUT + 'controls.json', 'w'), indent=1); print('controls %d/%d' % (sum(x['passed'] for x in res), len(res)))
    elif mode == 'run':
        jobs = [(nm, r, rev, sg) for nm in ('interconnectedness', '761mp3', 'folly') for r in RED for rev in (0, 1) for sg in SIGNS]
        jobs.sort(key=lambda j: j[0] == 'folly')
        t = time.time()
        with Pool(P) as p:
            for i, o in enumerate(p.imap_unordered(job, jobs)):
                print('%d/%d %s %s %d %s N %d score %.1f %ds' % (i + 1, len(jobs), o['file'], o['red'], o['rev'], o['sign'], o['N'], o['score'], time.time() - t), flush=True)
        print('FINISHED', flush=True)
    elif mode == 'finish':
        f = fit(); R = [json.load(open(OUT + x)) for x in os.listdir(OUT) if x.startswith('real_')]; assert len(R) == 72, len(R)
        F = {r: fit(r) for r in RED}
        for o in R: o['excess'] = o['score'] - (pred(o['N'], F[o['red']]) + 4)
        best = max(R, key=lambda o: o['excess']); ctrl = json.load(open(OUT + 'controls.json'))
        t = run.Test('T201', 'Held Cicada files as a pad starting at any LP2 rune', thread='Architecting the research lab',
                     coverage={'plaintext': ['english_ordered', 'english_global_shuffle', 'english_local_reorder', 'decoy_breaks'],
                               'key_class': ['published_pad'], 'key_material': ['cicada_published_files'],
                               'stream_start': ['page0', 'every_page', 'section_starts', 'red_headings', 'arbitrary_offset', 'reversed_direction'],
                               'coin_model': ['independent_coin'], 'alphabet': ['gp_order']},
                     instrument=['other'], null='byte-shuffled file slices (250 KB, 1 MB), max ~ a + b ln N, bar = predicted max + 4',
                     range='Interconnectedness decoded 6.66 MB, 761.MP3 4.0 MB, folly; 4 byte reductions x fwd/rev x 3 signs; every LP2 rune; '
                           'NOT 560.x CicadaOS files, 3301.IMG, VMLINUZ, onion images, LP images', overwrite=True)
        for x in ctrl: t.control('%s %s rev %s %s at %d' % (x['file'], x['red'], x['rev'], x['sign'], x['at']), x['passed'])
        t.bar(best['excess'], 0.0, label='best alignment excess over predicted null max + 4',
              null_note='best %s %s rev %s %s score %.1f (N %d); per-reduction fits from %d nulls: %s' %
                        (best['file'], best['red'], best['rev'], best['sign'], best['score'], best['N'], f['n'],
                         '; '.join('%s a %.2f b %.2f sd %.2f n %d' % (r, F[r]['a'], F[r]['b'], F[r]['sd'], F[r]['n']) for r in RED)))
        print(json.dumps(t.finish(notes='Only held files; 560.x would need the user to attach them.'), indent=1))
