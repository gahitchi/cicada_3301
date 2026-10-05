"""T206 runner: python3 test.py run | finish"""
import sys, json, os, glob, time, zlib; sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T206'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
import numpy as np
from multiprocessing import Pool
import t206lib as D
from bench import data, lm, cipher, run
OUT = '/mnt/project-files/lab-architecture/tests/T206/jobs/'
STREAMS = ('pi', 'e', 'phi', 'sqrt2') + tuple(f'hash_{sd}_{a}' for sd in ('anend', 'pgpfpr', '3301', 'liberprimus') for a in ('sha512', 'sha256'))
L2 = data.lp2()
CONTROLS = [('pi', '2h', 30000, 150, 2000, 'vig'), ('e', '2h_rej232', 90000, 120, 6000, 'beau'), ('hash_anend_sha512', '3h', 20000, 200, 9000, 'varb'),
            ('hash_3301_sha256', '3h_rej4089', 5000, 100, 11500, 'vig'), ('sqrt2', '2h', 170000, 150, 400, 'beau'), ('phi', '2h_rej232', 60000, 150, 7500, 'varb')]
def job(spec):
    kind, name, rule, k = spec
    fn = OUT + f"{kind}_{name}_{rule}_{k}.json"
    if os.path.exists(fn): return json.load(open(fn))
    rng = np.random.default_rng(zlib.crc32(f'{kind}|{name}|{rule}|{k}|205'.encode()))
    d = D.stream(name); K, A = D.key_tables(d, rule); t0 = time.time(); extra = {}
    if kind == 'real': c = L2.c
    elif kind == 'null':
        c, _, _ = cipher.encrypt(lm.heldout_text(L2.n, rng), cipher.KeySource(keys=rng.integers(0, 29, 2 * L2.n)), rng=rng)
    else:
        _, _, st, n, at, sg = CONTROLS[k]; b = int(rng.integers(0, 29)); keep = tuple(rng.choice(16, 3, replace=False).tolist())
        pc, end = D.program(lm.heldout_text(n, rng), d, rule, st, b, sg, int(L2.c[at - 1]), keep=keep)
        c = L2.c.copy(); c[at:at + n] = pc; extra = dict(start=st, n=n, at=at, sign_plant=sg, b_plant=b, keep=keep, end_plant=[at + n - 1, int(end)])
    r = D.best(c, K, A); r.update(kind=kind, name=name, rule=rule, k=k, secs=round(time.time() - t0), **extra)
    json.dump(r, open(fn, 'w')); print(kind, name, rule, k, round(r['score'], 1), r['end'], r['b'], r['sign'], r['secs'], 's', flush=True)
    return r
if __name__ == '__main__':
    if sys.argv[1] == 'run':
        for s in STREAMS: D.stream(s)
        specs = [('control', c[0], c[1], i) for i, c in enumerate(CONTROLS)]
        specs += [('null', nm, rule, rep) for rep in range(3) for nm in ('pi', 'hash_anend_sha512') for rule in D.RULES]
        specs += [('real', nm, rule, 0) for nm in STREAMS for rule in D.RULES]
        with Pool(4) as pool: pool.map(job, specs, chunksize=1)
        print('ALL DONE', flush=True)
    else:
        J = [json.load(open(f)) for f in sorted(glob.glob(OUT + '*.json'))]
        ctrl = [j for j in J if j['kind'] == 'control']; real = [j for j in J if j['kind'] == 'real']; null = [j for j in J if j['kind'] == 'null']
        nv = np.array([j['score'] for j in null]); beta = nv.std() * np.sqrt(6) / np.pi; mu = nv.mean() - 0.5772 * beta
        best_of = (mu - beta * np.log(-np.log(np.random.default_rng(205).random((20000, len(real)))))).max(1)
        t = run.Test('T206', 'Whole key from a hex digit stream, skip coin = next hex digit (own assumption from the 0.19 escape rate)',
                     thread='Architecting the research lab',
                     coverage={'key_class': ['math_sequence', 'crypto_stream'], 'key_material': ['none', 'cicada_strings_hints'], 'stream_start': ['arbitrary_offset', 'section_starts', 'page0'],
                               'coin_model': ['same_generator_coin'], 'alphabet': ['gp_order'],
                               'plaintext': ['english_ordered', 'english_global_shuffle', 'english_local_reorder', 'decoy_breaks']},
                     instrument=['other'], null=f'synthetic ciphertexts x3 vs pi-hex and SHA-512(AN END) chain x 4 rules (24 maxima), Gumbel best-of-{len(real)}',
                     range='hex of pi/e/phi/sqrt2 (200,000) + 8 named-seed SHA-512/256 chains (40,000); rules 2h, 2h reject>=232, 3h, 3h reject>=4089; coin = 1 hex digit at collisions (any keep pair); every LP2 rune; every b; 3 signs',
                     question='Was LP2 keyed by a hex digit stream with the skip coin read from the same stream?',
                     blind_spots=['coin read on every rune', 'hash seeds beyond 4 named ones', 'digits beyond 200,000 / 40,000', 'secret alphabet', 'unigram scorer: ~100+ runes'])
        for c in ctrl:
            ok = c['score'] > nv.max() and abs(c['end'][0] - c['end_plant'][0]) <= 5 and abs(c['end'][1] - c['end_plant'][1]) <= 20
            t.control(f"{c['name']} {c['rule']} {c['sign_plant']} {c['n']} runes keep {c['keep']}", ok, detail=dict(score=c['score'], end=c['end'], end_plant=c['end_plant']))
        top = max(real, key=lambda r: r['score'])
        g = t.real(top['score'], best_of, label=f"best of {len(real)} cells ({top['name']} {top['rule']} {top['sign']})")
        lines = '; '.join(f"{r['name']} {r['rule']} {r['score']:.1f}" for r in sorted(real, key=lambda r: -r['score'])[:12])
        print(json.dumps(g, indent=1)); print('null', np.round(np.sort(nv), 1)); print(lines)
        print(t.finish(notes=f'Null maxima (24): mean {nv.mean():.1f}, max {nv.max():.1f}. Controls: ' + '; '.join(f"{c['name']} {c['rule']} {c['score']:.1f}" for c in ctrl) + f'. Top cells: {lines}.'))
