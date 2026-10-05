"""T203 runner: python3 test.py run | finish"""
import sys, json, os, glob, time, zlib, csv; sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T211'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T202'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
import numpy as np
from multiprocessing import Pool
import t211lib as T, t202lib as X
from bench import data, lm, cipher, controls, run, gp
OUT = '/mnt/project-files/lab-architecture/tests/T203/jobs/'
L2 = data.lp2()
def streams():
    R = [r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part'] == 'LP1' and r['kind'] == 'rune']
    cv = np.array([int(r['value']) for r in R]); pv = np.array([int(r['plain_value']) for r in R])
    base = {'cipher': cv, 'key': (cv - pv) % 29, 'plain': pv, 'cipher-prime': np.array([gp.PRIME[v] for v in cv]) % 29}
    S = {}
    for k, v in base.items():
        S[k + ' fwd'] = np.r_[v, v]; S[k + ' rev'] = np.r_[v[::-1], v[::-1]]
    return S
S = streams()
CONTROLS = [('cipher fwd', 800, 150, 3000, 'vig', 1), ('key fwd', 2000, 120, 7000, 'beau', 7),
            ('plain rev', 300, 150, 10000, 'varb', 13), ('cipher-prime fwd', 1500, 100, 5500, 'vig', 3)]
NULL_STREAMS = ('cipher fwd', 'key fwd')
def job(spec):
    kind, name, k = spec
    fn = OUT + f"{kind}_{name.replace(' ', '_')}_{k}.json"
    if os.path.exists(fn): return json.load(open(fn))
    rng = np.random.default_rng(zlib.crc32(f'{kind}|{name}|{k}|203'.encode()))
    K = S[name] % 29; t0 = time.time(); extra = {}
    if kind == 'real': c = L2.c
    elif kind == 'null':
        c, _, _ = cipher.encrypt(lm.heldout_text(L2.n, rng), cipher.KeySource(keys=rng.integers(0, 29, 2 * L2.n)), rng=rng)
    else:
        _, off, n, at, sg, a = CONTROLS[k]; b = int(rng.integers(0, 29))
        c, _, _ = controls.plant(cipher.KeySource(keys=(a * K[off:off + 3 * n] + b) % 29), at, n=n, rng=rng, sign=sg)
        extra = dict(off=off, n=n, at=at, sign_plant=sg, a_plant=a, b_plant=b)
    r = X.best_affine4(c, K)
    s2 = T.align(c, (r['a'] * K) % 29, r['sign'], r['b']); r['start'] = s2['start']; assert abs(s2['score'] - r['score']) < 0.05, (s2, r)
    r.update(kind=kind, name=name, k=k, secs=round(time.time() - t0), **extra)
    json.dump(r, open(fn, 'w')); print(kind, name, k, round(r['score'], 1), r['start'], r['a'], r['b'], r['sign'], r['secs'], 's', flush=True)
    return r
if __name__ == '__main__':
    if sys.argv[1] == 'run':
        specs = [('control', CONTROLS[i][0], i) for i in range(len(CONTROLS))] + [('null', nm, i) for i in range(12) for nm in NULL_STREAMS] + [('real', nm, 0) for nm in S]
        with Pool(4) as pool: pool.map(job, specs, chunksize=1)
        print('ALL DONE', flush=True)
    else:
        J = [json.load(open(f)) for f in sorted(glob.glob(OUT + '*.json'))]
        ctrl = [j for j in J if j['kind'] == 'control']; real = [j for j in J if j['kind'] == 'real']; null = [j for j in J if j['kind'] == 'null']
        nv = np.array([j['score'] for j in null]); beta = nv.std() * np.sqrt(6) / np.pi; mu = nv.mean() - 0.5772 * beta
        best_of = (mu - beta * np.log(-np.log(np.random.default_rng(203).random((20000, len(real)))))).max(1)
        t = run.Test('T203', 'The solved book (LP1 ciphertext, key stream, plaintext) as the key from any point, k = a*x + b, skip rule',
                     thread='Architecting the research lab',
                     coverage={'key_class': ['running_text', 'progressive_text'], 'key_material': ['solved_lp_text'], 'stream_start': ['arbitrary_offset', 'section_starts', 'page0', 'reversed_direction'],
                               'coin_model': ['independent_coin'], 'alphabet': ['gp_order'],
                               'plaintext': ['english_ordered', 'english_global_shuffle', 'english_local_reorder', 'decoy_breaks']},
                     instrument=['other'], null=f'synthetic ciphertexts x12 vs 2 streams (24 maxima), Gumbel best-of-{len(real)}',
                     range='LP1 2,797 runes: cipher, key (c-p), plain, cipher gematria prime; fwd/rev, wrapping; every LP2 rune; a 1..28, every b, 3 signs',
                     question='Is any stretch of LP2 keyed by a stretch of the solved book read as numbers?',
                     blind_spots=['secret alphabet', 'other reading orders of LP1', 'unigram scorer: needs ~100+ runes of one alignment'])
        for c in ctrl:
            ok = c['score'] > nv.max() and abs((c['start'][1] - c['start'][0]) - (c['off'] - c['at'])) <= 5
            t.control(f"{c['name']} a={c['a_plant']} {c['sign_plant']} {c['n']} runes", ok, detail=dict(score=c['score'], start=c['start'], found=[c['a'], c['b'], c['sign']]))
        top = max(real, key=lambda r: r['score'])
        g = t.real(top['score'], best_of, label=f"best of {len(real)} streams ({top['name']}, a={top['a']})")
        lines = '; '.join(f"{r['name']} {r['score']:.1f}" for r in sorted(real, key=lambda r: -r['score']))
        print(json.dumps(g, indent=1)); print('null', np.round(np.sort(nv), 1)); print(lines)
        print(t.finish(notes=f'Null maxima (24): mean {nv.mean():.1f}, max {nv.max():.1f}. Controls: ' + '; '.join(f"{c['name']} {c['score']:.1f}" for c in ctrl) + f'. Per stream: {lines}.'))
