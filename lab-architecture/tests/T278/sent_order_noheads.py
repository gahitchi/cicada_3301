# T278 variant: drop the 16 red-heading sentences (they are short titles and break size runs), then repeat.
import json, csv, numpy as np, importlib.util as u
s = u.spec_from_file_location('t278', '/mnt/project-files/lab-architecture/tests/T278/sent_order.py')
src = open('/mnt/project-files/lab-architecture/tests/T278/sent_order.py').read().split('L, cl = T.lp2()')[0]
exec(src)
R = [r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['kind'] == 'rune' and r['part'] == 'LP2' and r['solved'] == 'False']
headcl = {int(r['clause_gid']) for r in R if r['red'] not in ('', '0.0') and float(r['red']) > 0.5}
rows = [r for r in csv.DictReader(open('/mnt/project-files/atomic/words.csv')) if int(r['page_start']) >= 15 and r['solved'] == 'False']
cg = [int(r['clause_gid']) for r in sorted(rows, key=lambda r: int(r['word_gid']))]
order = []; size = {}
for c in cg:
    if c not in size: order.append(c); size[c] = 0
    size[c] += 1
sz = np.array([size[c] for c in order if c not in headcl])
rng = np.random.default_rng(2781); r1, r13 = stat(sz); nul = np.array([stat(rng.permutation(sz)) for _ in range(20000)])
out = dict(n_sentences=int(len(sz)), heading_sentences_dropped=len(headcl), lp2_lag1=r1, lp2_lag1to3=r13, P_lag1=float((nul[:, 0] >= r1).mean()), P_lag1to3=float((nul[:, 1] >= r13).mean()))
print(json.dumps(out, indent=1)); json.dump(out, open('result_noheads.json', 'w'), indent=1)
