import sys; sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T210'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
import numpy as np, t210lib as L
from bench import data, lm, cipher, controls, run

L2 = data.lp2(); c0 = L2.c; rng = np.random.default_rng(210)
t = run.Test('T210', 'Key stretch reused once under skip-rule drift (local alignment)', thread='Other lanes to close while tests run',
             coverage={'key_class': ['true_pad'], 'stream_start': ['arbitrary_offset', 'reversed_direction'],
                       'coin_model': ['independent_coin'], 'alphabet': ['gp_order'],
                       'plaintext': ['english_ordered', 'english_global_shuffle', 'decoy_breaks', 'non_english']},
             instrument=['structural_stat'], null='synthetic ciphertexts (fresh key, same skip rule) x30',
             range='all position pairs >= 20 apart, 4 sign relations x fwd/reversed key',
             question='Was any stretch of the key used twice in LP2 (pad reuse), visible through plaintext differences under drift?',
             blind_spots=['unigram pair statistics only; a joint running-key decoder (bigram/trigram on both plaintexts) was not built'])
main = lambda c: L.align(c, 0, L.TD, 0)['score']
null = []
for k in range(30):
    p = lm.heldout_text(L2.n, rng)
    ct, _, _ = cipher.encrypt(p, cipher.KeySource(keys=rng.integers(0, 29, 2 * L2.n)), rng=rng)
    null.append(main(ct))
bar = max(null)
print('null', np.round(null, 1))
for n in (1500, 3000, 5000):
    for q, counted in ((0.8, True), (1e-9, False)):
        src = cipher.KeySource(keys=rng.integers(0, 29, 20000))
        ct, _, _ = controls.plant(src, 500, n=n, rng=rng, q=q)
        ct, _, _ = controls.plant(src, 7000, n=n, rng=rng, ct=ct, q=q)
        s = main(ct)
        if counted:
            t.control(f'reuse {n} runes, skip rule on', s > bar, detail=dict(score=s, bar=bar))
        print('plant', n, 'q', q, round(s, 1), 'bar', round(bar, 1), flush=True)
real = L.all_scorings(c0)
for k, v in real.items(): print(k, v)
t.real(main(c0), null, label='fwd diff/Pd best alignment')
print(t.finish(notes='Calibration with the skip rule off: plants of 1500/3000/5000 runes score far above the null; with the rule on they '
                     'vanish. A reused key stretch is invisible to unigram key-free statistics under LP2 drift (0.026 nats per aligned rune '
                     'vs ~0.21 nats per rune of drift-path entropy). Only a joint running-key decoder could see it. All 8 scorings on LP2: '
                     + '; '.join(f"{k} {v['score']:.1f}" for k, v in real.items())))
