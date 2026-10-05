# T334-T336: paragraph sizes, lines per page, runes per line and right edge, read as sequences (copy / mirror between halves)
import csv, collections
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
par=collections.OrderedDict()
for r in R: par.setdefault(int(r['paragraph']),[]).append(r)
print('paragraph runes:',[(p,len(v),f"img{v[0]['img']}-{v[-1]['img']}") for p,v in par.items()])
lines=collections.OrderedDict()
for r in R: lines.setdefault((int(r['img']),int(r['line'])),[]).append(r)
pl=collections.Counter(i for i,l in lines)
seq=[pl[i] for i in range(17,73)]
print('lines per page img17-72:',seq)
a,b=seq[:28],seq[28:]
print(' A',a); print(' B',b); print(' B reversed',b[::-1])
print(' equal A[k]==B[k]:',sum(x==y for x,y in zip(a,b)),' A[k]==B[27-k]:',sum(x==y for x,y in zip(a,b[::-1])))
rp=collections.Counter(len(v) for v in lines.values()); print('runes per line histogram:',sorted(rp.items()))
xe=collections.Counter((max(int(r['x']) for r in v)//20)*20 for v in lines.values() if all(r['x'] for r in v)); print('right-most rune x (20px bins), top:',xe.most_common(8))
xs=collections.Counter((min(int(r['x']) for r in v)//20)*20 for v in lines.values() if all(r['x'] for r in v)); print('left-most rune x (20px bins), top:',xs.most_common(5))
