"""T202 runner: python3 test.py run [procs]  then  python3 test.py finish"""
import sys, json, os, glob, time, zlib; sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T211'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T202'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
import numpy as np
from multiprocessing import Pool
import t211lib as T, t202lib as X
from bench import data, lm, cipher, controls, run

OUT = '/mnt/project-files/lab-architecture/tests/T202/jobs/'
S = T.streams(50000); L2 = data.lp2()
CONTROLS = [('primes', 30000, 150, 3000, 'vig', 2), ('totient phi(n)', 40000, 150, 6000, 'beau', 5),
            ('pi base-29 digits', 25000, 100, 11000, 'varb', 11), ('collatz steps', 20000, 300, 1000, 'vig', 17),
            ('sigma(n)', 15000, 300, 8000, 'beau', 23), ('prime gaps', 12345, 200, 9500, 'varb', 28)]
NULL_STREAMS = ('primes', 'prime gaps', 'pi base-29 digits')

def resolve(name):
    if name in S: return name
    m = [k for k in S if name.split()[0].lower() in k.lower()]
    assert m, name; return m[0]

def job(spec):
    kind, name, k = spec
    fn = OUT + f"{kind}_{name.replace(' ', '_').replace('/', '_')}_{k}.json"
    if os.path.exists(fn): return json.load(open(fn))
    rng = np.random.default_rng(zlib.crc32(f'{kind}|{name}|{k}|202'.encode()))
    K = np.asarray(S[name], dtype=np.int64) % 29; t0 = time.time(); extra = {}
    if kind == 'real':
        c = L2.c
    elif kind == 'null':
        p = lm.heldout_text(L2.n, rng)
        c, _, _ = cipher.encrypt(p, cipher.KeySource(keys=rng.integers(0, 29, 2 * L2.n)), rng=rng)
    else:
        _, off, n, at, sg, a = CONTROLS[k]; b = int(rng.integers(0, 29))
        keys = (a * K[off:off + 3 * n] + b) % 29
        c, _, _ = controls.plant(cipher.KeySource(keys=keys), at, n=n, rng=rng, sign=sg)
        extra = dict(off=off, n=n, at=at, sign_plant=sg, a_plant=a, b_plant=b)
    r = X.best_affine4(c, K)
    s2 = T.align(c, (r['a'] * K) % 29, r['sign'], r['b']); r['start'] = s2['start']; assert abs(s2['score'] - r['score']) < 0.05, (s2, r)
    r.update(kind=kind, name=name, k=k, secs=round(time.time() - t0), **extra)
    json.dump(r, open(fn, 'w'))
    print(kind, name, k, round(r['score'], 1), r['start'], r['a'], r['b'], r['sign'], r['secs'], 's', flush=True)
    return r

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    CONTROLS = [(resolve(c[0]),) + c[1:] for c in CONTROLS]
    if sys.argv[1] == 'run':
        specs = [('control', CONTROLS[i][0], i) for i in range(len(CONTROLS))]
        specs += [('null', resolve(nm), i) for i in range(8) for nm in NULL_STREAMS]
        specs += [('real', nm, 0) for nm in S]
        with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as pool:
            pool.map(job, specs, chunksize=1)
        print('ALL DONE', flush=True)
    elif sys.argv[1] == 'finish':
        J = [json.load(open(f)) for f in sorted(glob.glob(OUT + '*.json'))]
        ctrl = [j for j in J if j['kind'] == 'control']; real = [j for j in J if j['kind'] == 'real']; null = [j for j in J if j['kind'] == 'null']
        nv = np.array([j['score'] for j in null])
        beta = nv.std() * np.sqrt(6) / np.pi; mu = nv.mean() - 0.5772 * beta
        best_of = (mu - beta * np.log(-np.log(np.random.default_rng(202).random((20000, len(real)))))).max(1)
        t = run.Test('T202', 'Math key streams with a multiplier (k = a*term + b) from any term at any rune, with the skip rule',
                     thread='Architecting the research lab',
                     coverage={'key_class': ['math_sequence'], 'key_material': ['none'], 'stream_start': ['arbitrary_offset', 'section_starts', 'page0'],
                               'coin_model': ['independent_coin'], 'alphabet': ['gp_order'],
                               'plaintext': ['english_ordered', 'english_global_shuffle', 'english_local_reorder', 'decoy_breaks']},
                     instrument=['other'], null=f'synthetic ciphertexts x8 vs 3 streams (24 maxima), Gumbel best-of-{len(real)}',
                     range='18 streams (T211 set), terms 0..49,999, every LP2 rune, a = 1..28, every b, 3 signs',
                     question='Is any stretch of LP2 encrypted by a*term+b mod 29 of a classic number sequence from an arbitrary term?',
                     blind_spots=['secret alphabet', 'terms beyond 50,000', 'non-affine maps', 'unigram scorer: needs ~100+ runes of one alignment'])
        bar = nv.max()
        for c in ctrl:
            ok = c['score'] > bar and abs((c['start'][1] - c['start'][0]) - (c['off'] - c['at'])) <= 5
            t.control(f"{c['name']} a={c['a_plant']} {c['sign_plant']} {c['n']} runes", ok, detail=dict(score=c['score'], start=c['start'], found=[c['a'], c['b'], c['sign']]))
        top = max(real, key=lambda r: r['score'])
        g = t.real(top['score'], best_of, label=f"best of {len(real)} streams ({top['name']}, a={top['a']})")
        lines = '; '.join(f"{r['name']} {r['score']:.1f}" for r in sorted(real, key=lambda r: -r['score']))
        print(json.dumps(g, indent=1)); print('null maxima', np.round(np.sort(nv), 1)); print(lines)
        print(t.finish(notes=f'Null maxima (24): mean {nv.mean():.1f}, max {nv.max():.1f}. Controls: ' +
                       '; '.join(f"{c['name']} a={c['a_plant']} {c['score']:.1f}" for c in ctrl) + f'. Per stream: {lines}.'))
