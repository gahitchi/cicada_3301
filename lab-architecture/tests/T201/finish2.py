"""File T201 (replaces test.py finish after the null deviation logged in prereg.md).
71 cells: pre-registered bar (per-reduction fit + 4). The one cell above it (Interconnectedness low5 fwd varb) is gated against
its own full-size null (null3, 6 whole-stream shuffles), Gumbel by moments, best-of-72 for look-elsewhere."""
import sys, os, json; sys.argv = ['x']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test as T, numpy as np
from bench import run
F = {r: T.fit(r) for r in T.RED}
R = [json.load(open(T.OUT + x)) for x in os.listdir(T.OUT) if x.startswith('real_')]; assert len(R) == 72
for o in R: o['excess'] = o['score'] - (T.pred(o['N'], F[o['red']]) + 4)
flag = [o for o in R if o['file'] == 'interconnectedness' and o['red'] == 'low5' and o['rev'] == 0 and o['sign'] == 'varb'][0]
rest = [o for o in R if o is not flag]; best = max(rest, key=lambda o: o['excess'])
n3 = np.array([json.load(open(T.OUT + f))['score'] for f in os.listdir(T.OUT) if f.startswith('null3_')]); assert len(n3) == 6
beta = n3.std() * np.sqrt(6) / np.pi; mu = n3.mean() - 0.5772 * beta
best_of = (mu - beta * np.log(-np.log(np.random.default_rng(201).random((20000, 72))))).max(1)
ctrl = json.load(open(T.OUT + 'controls.json'))
t = run.Test('T201', 'Held Cicada files as a pad starting at any LP2 rune', thread='Architecting the research lab',
             coverage={'plaintext': ['english_ordered', 'english_global_shuffle', 'english_local_reorder', 'decoy_breaks'],
                       'key_class': ['published_pad'], 'key_material': ['cicada_published_files'],
                       'stream_start': ['page0', 'every_page', 'section_starts', 'red_headings', 'arbitrary_offset', 'reversed_direction'],
                       'coin_model': ['independent_coin'], 'alphabet': ['gp_order']},
             instrument=['other'], null='byte-shuffled slices per reduction (mod/rej232/low5/high5; folly whole-file), max ~ a + b ln N, bar = predicted max + 4; '
                                         'flagged cell vs its own 6 full-size shuffles, Gumbel best-of-72',
             range='Interconnectedness decoded 6.66 MB, 761.MP3 4.0 MB, folly; 4 byte reductions x fwd/rev x 3 signs; every LP2 rune; '
                   'NOT 560.x CicadaOS files, 3301.IMG, VMLINUZ, onion images, LP images', overwrite=True)
for x in ctrl: t.control('%s %s rev %s %s at %d' % (x['file'], x['red'], x['rev'], x['sign'], x['at']), x['passed'])
t.bar(best['excess'], 0.0, label='71 cells: best excess over predicted null max + 4',
      null_note='best %s %s rev %s %s score %.1f (N %d)' % (best['file'], best['red'], best['rev'], best['sign'], best['score'], best['N']))
g = t.real(flag['score'], best_of, label='Interconnectedness low5 fwd varb vs own full-size null, best of 72')
p1 = float(np.exp(-np.exp(-(flag['score'] - mu) / beta)))
print(json.dumps(g, indent=1), 'per-cell P', 1 - p1)
print(json.dumps(t.finish(notes='Sub-threshold lead logged: Interconnectedness low5 fwd varb, 119-rune local alignment at LP2 runes 173-292 vs stream terms '
    '278105-278227, score %.1f; own full-size null maxima %s (per-cell Gumbel P %.4f, about %.2f over 72 cells). Decrypt reads as gibberish '
    '(trigram -4.19 vs English -2.3; unigram 0.26 nats/rune vs English 0.49). Only held files; 560.x would need the user to attach them.'
    % (flag['score'], np.round(np.sort(n3), 1).tolist(), 1 - p1, min(1, 72 * (1 - p1)))), indent=1))
