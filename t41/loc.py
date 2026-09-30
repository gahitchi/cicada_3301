import csv,collections,random
R=sorted([r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['solved']!='True' and r['part']=='LP2'],key=lambda r:int(r['rune_gid']))
S=[int(r['value']) for r in R]
sp=collections.OrderedDict()
for i,r in enumerate(R): sp.setdefault(r['word_gid'],[]).append(i)
sp=list(sp.values())
d=5
hits=[];pairs=[]
for w in sp:
    for a in range(len(w)-d):
        pairs.append((w,a)); 
        if S[w[a]]==S[w[a+d]]: hits.append((w,a))
print('hits',len(hits),'pairs',len(pairs),'exp %.1f'%(len(pairs)/29))
bl=collections.Counter(len(w) for w,a in hits); pl=collections.Counter(len(w) for w,a in pairs)
print('by word length:',[(L,bl[L],round(pl[L]/29,1)) for L in sorted(pl)])
ba=collections.Counter(a for w,a in hits); pa=collections.Counter(a for w,a in pairs)
print('by start pos:',[(a,ba[a],round(pa[a]/29,1)) for a in sorted(pa)])
pg=collections.Counter(R[w[a]]['page'] for w,a in hits); pp=collections.Counter(R[w[a]]['page'] for w,a in pairs)
print('by page:',[(p,pg[p],round(pp[p]/29,1)) for p in sorted(pp,key=int)])
print('by value:',collections.Counter(S[w[a]] for w,a in hits).most_common(10))
# words with multiple hits
mw=collections.Counter(id(w) for w,a in hits); print('words with >=2 hits',sum(v>=2 for v in mw.values()))
# the hit words
for w,a in hits[:0]: pass
import json; json.dump([[S[i] for i in w] for w,a in hits],open('hitwords.json','w'))
