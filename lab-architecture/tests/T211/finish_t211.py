"""Gate T211 from the job files and write the registry record (run after run_t211.py)."""
import sys, json, glob; sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T211'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
import numpy as np
from bench import run

J = [json.load(open(f)) for f in sorted(glob.glob('/mnt/project-files/lab-architecture/tests/T211/jobs/*.json'))]
ctrl = [j for j in J if j['kind'] == 'control']; real = [j for j in J if j['kind'] == 'real']; null = [j for j in J if j['kind'] == 'null']
nv = np.array([j['score'] for j in null])
# Gumbel by moments, then "best of len(real)" null draws
beta = nv.std() * np.sqrt(6) / np.pi; mu = nv.mean() - 0.5772 * beta
rng = np.random.default_rng(211)
best_of = (mu - beta * np.log(-np.log(rng.random((20000, len(real)))))).max(1)
t = run.Test('T211', 'Math key streams from any term at any rune, with the skip rule (local alignment)',
             thread='Other lanes to close while tests run',
             coverage={'key_class': ['math_sequence'], 'key_material': ['none'], 'stream_start': ['arbitrary_offset', 'section_starts', 'page0'],
                       'coin_model': ['independent_coin'], 'alphabet': ['gp_order'],
                       'plaintext': ['english_ordered', 'english_global_shuffle', 'english_local_reorder', 'decoy_breaks']},
             instrument=['other'], null=f'synthetic ciphertexts x8 vs 3 streams (24 maxima), Gumbel best-of-{len(real)}',
             range='18 streams, terms 0..49,999 (base-29 constants 0..39,999), every LP2 rune, 3 signs x 29 shifts',
             question='Is any stretch of LP2 encrypted by a classic number sequence mod 29 starting at an arbitrary term?',
             blind_spots=['multiplier a*term (a != 1)', 'secret alphabet', 'terms beyond 50,000', 'unigram scorer: needs ~100+ runes of one alignment'])
bar = nv.max()
for c in ctrl:
    ok = c['score'] > bar and abs((c['start'][1] - c['start'][0]) - (c['off'] - c['at'])) <= 5
    t.control(f"{c['name']} off {c['off']} {c['n']} runes {c['sign']}", ok, detail=dict(score=c['score'], start=c['start']))
top = max(real, key=lambda r: r['score'])
g = t.real(top['score'], best_of, label=f"best of {len(real)} streams ({top['name']})")
lines = '; '.join(f"{r['name']} {r['score']:.1f}" for r in sorted(real, key=lambda r: -r['score']))
print(json.dumps(g, indent=1)); print('null maxima', np.round(np.sort(nv), 1)); print(lines)
print(t.finish(notes=f'Null maxima (24): mean {nv.mean():.1f}, max {nv.max():.1f}. Controls: ' +
               '; '.join(f"{c['name']} {c['score']:.1f}" for c in ctrl) + f'. Per stream: {lines}.'))
