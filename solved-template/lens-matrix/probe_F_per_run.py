"""Lens probe: LP1 used the bare-F rule only in some sections (the two Vigenere sections and AN END).
M-J19 tested it book-wide. Here: F count per red-opening run, so one run using the rule is not diluted.
F = rune value 0. A run using the rule gains ~ (plaintext F rate ~2.4%) x runes extra F."""
import json, math, csv, collections
B = '/mnt/project-files/'
runs = [(15,17),(18,22),(23,29),(30,37),(38,41),(42,47),(48,54),(55,68),(69,70)]
page = collections.Counter(); F = collections.Counter()
for r in csv.DictReader(open(B+'atomic/runes.csv')):
    p = int(r['page'])
    if 15 <= p <= 70:
        page[p] += 1; F[p] += (r['value'] == '0')
tot = sum(page.values()); ftot = sum(F.values()); q = ftot/tot
print("LP2 F rate %.4f (1/29 = %.4f), F total %d" % (q, 1/29, ftot))
out = []
for a, b in runs:
    n = sum(page[p] for p in range(a, b+1)); f = sum(F[p] for p in range(a, b+1))
    e = n/29; z = (f-e)/math.sqrt(e*(1-1/29)); rule = e + 0.024*n*(28/29)
    out.append((a, b, n, f, round(e,1), round(z,2), round(rule,1)))
    print("run p%d-%d  %5d runes  F %3d  expected %5.1f  z %+.2f   (with bare-F rule ~%.0f)" % (a, b, n, f, e, z, rule))
print("max z %.2f over 9 runs" % max(o[5] for o in out))
json.dump(out, open(B+'solved-template/lens-matrix/probe_F_per_run.json', 'w'))
