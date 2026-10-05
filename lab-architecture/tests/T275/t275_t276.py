import csv, json, numpy as np
ROOT = '/mnt/project-files/'
rows = [r for r in csv.DictReader(open(ROOT + 'atomic/words.csv')) if int(r['page_start']) >= 15 and r['solved'] == 'False']
rows.sort(key=lambda r: int(r['word_gid'])); pg = np.array([int(r['page_start']) for r in rows]); cl = np.array([int(r['clause_gid']) for r in rows])
RED = [15, 18, 23, 30, 38, 42, 48, 55, 69]; pages = sorted(set(pg)); N = len(rows)
def inD(n):
    r2 = round(n ** 0.5); r3 = round(n ** (1 / 3))
    pw = lambda b: any(b ** k == n for k in range(0, 15))
    return n > 0 and (r2 * r2 == n or r3 ** 3 == n or pw(2) or pw(3) or n % 29 == 0 or n % 100 == 0 or n in (1033, 3301))
def counts(starts):
    run = np.searchsorted(starts, pg, side='right') - 1; return np.bincount(run, minlength=len(starts))
wc = counts(RED); real = int(sum(inD(x) for x in wc))
rng = np.random.default_rng(275); inner = [p for p in pages if p != 15]; null = []
for _ in range(20000):
    st = [15] + sorted(rng.choice(inner, 8, replace=False).tolist()); null.append(sum(inD(x) for x in counts(st)))
null = np.array(null)
t275 = dict(word_counts=wc.tolist(), in_D=[bool(inD(x)) for x in wc], hits=real, null_mean=float(null.mean()), P=float((null >= real).mean()))
# T276: does the page before each red-opening page end on a sentence mark?
last_of_page = {}
for i in range(N):
    last_of_page[int(pg[i])] = i   # words assigned to start page; last word starting on that page
ends = {}
for p, i in last_of_page.items():
    ends[p] = bool(i + 1 >= N or cl[i + 1] != cl[i])
prev = [p for p in pages]
def ends_before(p):
    q = max(x for x in pages if x < p); return ends[q]
red_hits = [ends_before(p) for p in RED[1:]]
others = [ends_before(p) for p in pages if p not in RED and p != pages[0]]
base = float(np.mean(others)); k = sum(red_hits); n = len(red_hits)
from math import comb
P = sum(comb(n, j) * base ** j * (1 - base) ** (n - j) for j in range(k, n + 1))
t276 = dict(red_pages_after_sentence_end=k, of=n, per_page=dict(zip(RED[1:], red_hits)), base_rate_other_pages=base, binomial_P=P)
out = dict(T275=t275, T276=t276); print(json.dumps(out, indent=1)); json.dump(out, open('result.json', 'w'), indent=1)
