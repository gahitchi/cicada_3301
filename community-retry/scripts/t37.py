"""T37: every OEIS sequence mod 29 (cadrypt) as a key, skip-aware Viterbi on 56-rune windows."""
import numpy as np, sys, json, time
from crlib import *
from t34b import padscan, KLEN
c, page, word = load_lp2()
starts = [0] + [int(s) for s in np.nonzero(np.diff(page))[0] + 1]
starts = [s for s in starts if s + 56 <= len(c)]
seqs = []
for ln in open(ROOT + '/external/community/cadrypt/mod29_oeis_sequences.txt'):
    a = ln.split(' ', 1)
    if len(a) < 2: continue
    v = [int(x) % 29 for x in a[1].strip().split(',') if x.strip().lstrip('-').isdigit()]
    if len(v) >= KLEN: seqs.append((a[0], np.array(v, dtype=np.int64)))
print('sequences usable (>= %d terms):' % KLEN, len(seqs), flush=True)
what = sys.argv[1]; part, nparts = int(sys.argv[2]), int(sys.argv[3])
x = c if what == 'real' else null_stream(len(c), seed=777)
wins = starts
best = []; t0 = time.time()
for k, (sid, K) in enumerate(seqs):
    if k % nparts != part: continue
    for s in wins:
        sc = padscan(K, x[s:s + 56])
        if sc.size == 0: continue
        i = np.unravel_index(np.argmax(sc), sc.shape)
        best.append((float(sc[i]), sid, int(page[s]), int(i[0]), int(i[1])))
    if k % 20000 == part: print(k, time.time() - t0, max(best)[:3] if best else None, flush=True)
best.sort(reverse=True)
json.dump({'n': len(best), 'top50': best[:50]}, open(f'../results/t37_{what}_{part}.json', 'w'))
print('done', best[:5])
