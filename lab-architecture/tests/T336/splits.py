# T336: words split across a line end in LP2: how many, where the cut falls, by half and section
import csv, collections
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
sec=lambda i:(1 if i<=19 else 2 if i<=24 else 3 if i<=31 else 4 if i<=39 else 5 if i<=43 else 6 if i<=49 else 7 if i<=56 else 8 if i<=70 else 9)
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
nl=collections.Counter(); sp=[]
for g,rs in W.items():
    ls=[(r['img'],r['line']) for r in rs]
    if len(set(ls))>1:
        cut=next(k for k in range(1,len(rs)) if ls[k]!=ls[k-1])
        sp.append(dict(img=int(rs[0]['img']),n=len(rs),cut=cut,page=rs[0]['img']!=rs[-1]['img']))
lines=collections.Counter((r['img'],r['line']) for r in R)
print('split words',len(sp),'of',len(W),'words;',len(lines),'lines')
print('by half A/B',sum(s['img']<=44 for s in sp),sum(s['img']>44 for s in sp))
print('by section',sorted(collections.Counter(sec(s['img']) for s in sp).items()))
print('across a page turn',sum(s['page'] for s in sp),[ (s['img'],s['n'],s['cut']) for s in sp if s['page']])
print('cut after k runes',sorted(collections.Counter(s['cut'] for s in sp).items()))
print('cut, runes left on the second line',sorted(collections.Counter(s['n']-s['cut'] for s in sp).items()))
print('length of split words',sorted(collections.Counter(s['n'] for s in sp).items()))
