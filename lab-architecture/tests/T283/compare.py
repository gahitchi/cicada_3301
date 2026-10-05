# T283 part 2: whose sentence-size profile does LP2's frame resemble? (words per sentence, headings excluded)
import json, glob, numpy as np, importlib.util as u
from scipy.stats import ks_2samp
s = u.spec_from_file_location('t255', '/mnt/project-files/lab-architecture/tests/T255/test.py'); T = u.module_from_spec(s); s.loader.exec_module(T)
D = json.load(open('sentences.json')); lp2 = [x for x in D['lp2'] if not x['heading']]; lp1 = [x for x in D['lp1'] if not x['heading']]
n2 = np.array([x['n'] for x in lp2]); n1 = np.array([x['n'] for x in lp1])
h1 = np.array([x['n'] for x in lp2 if x['img0'] <= 44]); h2 = np.array([x['n'] for x in lp2 if x['img0'] >= 45])
C = T.corpora(); C['LP1 (Cicada, solved)'] = [[0] * k for k in n1]
rows = []
for k, S in C.items():
    m = np.array([len(x) for x in S]); m = m[m >= 2]
    rows.append((ks_2samp(n2, m).statistic, k, float(m.mean()), float(np.median(m)), float(np.mean(m >= 30)), ks_2samp(h1, m).statistic, ks_2samp(h2, m).statistic))
rows.sort()
print('LP2 mean %.1f median %.0f >=30 %.2f' % (n2.mean(), np.median(n2), np.mean(n2 >= 30)))
for r in rows[:8] + rows[-3:]: print('%.3f %-40s mean %.1f median %.0f >=30 %.2f | H1 %.3f H2 %.3f' % r)
# position in section: first sentence after each red heading vs the rest
pos = []; prev_head = True
for x in D['lp2']:
    if x['heading']: prev_head = True; continue
    pos.append((prev_head, x['n'], x['img0'] <= 44)); prev_head = False
pos = np.array(pos, dtype=float)
for half, name in ((1, 'H1'), (0, 'H2')):
    a = pos[(pos[:, 2] == half) & (pos[:, 0] == 1), 1]; b = pos[(pos[:, 2] == half) & (pos[:, 0] == 0), 1]
    print(name, 'first sentence after heading: n=%d median %.0f vs rest median %.0f' % (len(a), np.median(a), np.median(b)))
json.dump(dict(lp2_mean=float(n2.mean()), lp2_median=float(np.median(n2)), lp1_mean=float(n1.mean()), nearest=[r[1] for r in rows[:8]], table=rows), open('result.json', 'w'), indent=1)
