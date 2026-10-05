# T270: library-wide longest run of consecutive sentence sizes shared with LP2, vs 20 permuted LP2 size sequences.
import json, glob, numpy as np
best = {}; nb = set()
for f in glob.glob('books_[0-3].jsonl') + glob.glob('seqonly_*.jsonl'):
    for l in open(f):
        try: r = json.loads(l)
        except Exception: continue
        if r.get('status') != 'ok' or 'seq' not in r: continue
        nb.add(r['repo'])
        for k, v in r['seq'].items():
            if v[0] > best.get(k, [0])[0]: best[k] = [v[0], r['repo']] + v[1:]
perm = sorted(best.get('perm%d' % d, [0])[0] for d in range(20))
lp = best.get('lp2', [0])
out = dict(books_with_seq=len(nb), lp2=lp, perm_best_runs=perm, P=float((1 + sum(x >= lp[0] for x in perm)) / 21), control=best.get('control_mobydick_sizes'))
print(json.dumps(out, indent=1)); json.dump(out, open('/mnt/project-files/lab-architecture/tests/T270/result.json', 'w'), indent=1)
