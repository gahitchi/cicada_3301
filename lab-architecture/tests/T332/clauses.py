# T333: clause word counts in reading order, per section (raw), with paragraph breaks
import csv, collections
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
sec=lambda i:(1 if i<=19 else 2 if i<=24 else 3 if i<=31 else 4 if i<=39 else 5 if i<=43 else 6 if i<=49 else 7 if i<=56 else 8 if i<=70 else 9)
C=collections.OrderedDict()
for r in R: C.setdefault(r['clause_gid'],[]).append(r)
out=collections.defaultdict(list)
for g,rs in C.items():
    s=sec(int(rs[0]['img'])); nw=len(set(r['word_gid'] for r in rs)); red=any(float(r['red'] or 0)>0.5 for r in rs)
    out[s].append(f"{nw}{'r' if red else ''}p{rs[0]['paragraph']}")
for s in range(1,10): print('s%d'%s,' '.join(out[s]))
