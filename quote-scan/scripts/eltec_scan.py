"""ELTeC-eng (100 English novels 1840-1920, COST-ELTeC/ELTeC-eng level1 TEI): (a) T247-style bag-of-word-lengths scan of whole LP2
and each section, both tokenizations; (b) the ordered quote scan."""
import re, glob, json, sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__)); import qlib
CAP = 20; ROOT = '/mnt/project-files/'
w = pd.read_csv(ROOT + 'atomic/words.csv'); w = w[(w.page_start >= 15) & (~w.solved)].sort_values('word_gid')
lens = np.minimum(w.length.values, CAP); seg = w.segment.values
UNITS = [('all', lens)] + [('seg%d' % s, lens[seg == s]) for s in sorted(set(seg)) if (seg == s).sum() > 20]
TARGETS = [(n, len(x), np.bincount(x, minlength=CAP + 1)) for n, x in UNITS]
Q = json.load(open(ROOT + 'quote-scan/results/queries.json')); out = []
for f in sorted(glob.glob('/home/claude/q/ELTeC-eng/level1/*.xml')):
    x = open(f, encoding='utf-8').read(); m = re.search(r'<text\b.*', x, re.S); body = re.sub(r'<[^>]+>', ' ', m.group(0) if m else x)
    title = re.search(r'<title[^>]*>(.*?)</title>', x, re.S); rec = dict(file=os.path.basename(f), title=re.sub(r'\s+', ' ', title.group(1)) if title else '')
    ws, wj = qlib.words_lengths(body); rec['words'] = len(ws); rec['bag'] = {}; rec['quote'] = {}
    for tag, W in (('s', ws), ('j', wj)):
        v = np.minimum(np.fromiter((len(t) for t in W), np.int64, len(W)), CAP)
        P = np.zeros((len(v) + 1, CAP + 1), np.int32); P[1:] = np.cumsum(np.eye(CAP + 1, dtype=np.int32)[v], 0)
        for name, n, o in TARGETS:
            d = np.abs(P[n:] - P[:-n] - o[None, :]).sum(1); k = int(d.argmin())
            if name not in rec['bag'] or d[k] < rec['bag'][name][0]: rec['bag'][name] = [int(d[k]), k, tag]
        v8 = np.minimum(np.fromiter((len(t) for t in W), np.int64, len(W)), 120).astype(np.int8)
        for d, r in zip(Q, qlib.scan(v8, Q, keep=1)):
            if d['name'] not in rec['quote'] or r[0][0] > rec['quote'][d['name']][0]:
                rec['quote'][d['name']] = [r[0][0], r[0][1], tag, ' '.join(W[r[0][1]:r[0][1] + len(d['q'])]) if d['kind'] == 'real' else '']
    out.append(rec)
json.dump(out, open(ROOT + 'quote-scan/results/eltec_scan.json', 'w'))
b = sorted((r['bag']['all'][0], r['title'][:60]) for r in out); print('whole-LP2 bag best 10:', b[:10])
for qn in ('p55-55', 'p57-57', 'p57-58', 'p68-68'):
    bb = max(out, key=lambda r: r['quote'][qn][0]); print(qn, bb['quote'][qn][0], bb['title'][:50], '|', bb['quote'][qn][3])
