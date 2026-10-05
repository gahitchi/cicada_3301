# T256 (post hoc, descriptive): do LP2's double-quote marks sit beside clause marks more than chance?
import json, csv, math
ROOT = '/mnt/project-files/'
q = json.load(open(ROOT + 'atomic/derived/quotes.json'))['ticks']
lp2 = [t for t in q if t['kind'] == 'quote' and t['page'] >= 15]
adj = [t for t in lp2 if t['before'].endswith('.') or t['after'].startswith('.')]
rows = [r for r in csv.DictReader(open(ROOT + 'atomic/words.csv')) if int(r['page_start']) >= 15 and r['solved'] == 'False']
n_w = len(rows); n_cl = len({r['clause_gid'] for r in rows}); p = n_cl / n_w   # chance a given word break is a clause break
n, k = len(lp2), len(adj)
P = sum(math.comb(n, j) * p**j * (1 - p)**(n - j) for j in range(k, n + 1))
out = dict(lp2_quotes=n, beside_clause_mark=k, expected=round(n * p, 2), p_break_is_clause=round(p, 4), binomial_P=P,
           positions=[(t['page'], t['line'], t['before'][-1] == '.' or t['after'][0] == '.') for t in lp2])
print(json.dumps(out)); json.dump(out, open('result_quotes.json', 'w'), indent=1)
