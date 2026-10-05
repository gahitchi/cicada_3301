# T327: every in-word lag-5 equal pair in LP2, with place, and what they share (raw)
import csv, collections, json, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72]
sec=lambda i:(1 if i<=19 else 2 if i<=24 else 3 if i<=31 else 4 if i<=39 else 5 if i<=43 else 6 if i<=49 else 7 if i<=56 else 8 if i<=70 else 9)
kind={1:'P',2:'M',3:'M',4:'M',5:'P',6:'P',7:'M',8:'M',9:'P'}
for k,r in enumerate(R): r['s']=k
words=collections.OrderedDict()
for r in R: words.setdefault(r['word_gid'],[]).append(r)
pairs=[]; bi=[]
for g,rs in words.items():
    if len(rs)<6: continue
    v=[int(r['value']) for r in rs]
    for k in range(len(v)-5):
        if v[k]==v[k+5]:
            pairs.append(dict(img=int(rs[0]['img']),line=rs[k]['line'],n=len(v),pos=k,val=v[k],s=rs[k]['s'],word=''.join(r['ch'] for r in rs),split=len(set((r['img'],r['line']) for r in rs))>1,red=any(float(r['red'] or 0)>0.5 for r in rs)))
            if k+6<len(v) and v[k+1]==v[k+6]: bi.append(pairs[-1])
print('in-word lag-5 equal pairs',len(pairs),'in',len(set(p['word'] for p in pairs)),'words')
H=collections.Counter('A' if p['img']<=44 else 'B' for p in pairs); print('halves',dict(H))
S=collections.Counter(sec(p['img']) for p in pairs); print('sections',sorted(S.items()))
W=collections.Counter(sec(int(rs[0]['img'])) for g,rs in words.items() if len(rs)>=6); print('6+ words per section',sorted(W.items()))
print('kind P/M pairs',sum(kind[sec(p['img'])]=='P' for p in pairs),sum(kind[sec(p['img'])]=='M' for p in pairs),'; 6+ words P/M',sum(v for s,v in W.items() if kind[s]=='P'),sum(v for s,v in W.items() if kind[s]=='M'))
print('values',sorted(collections.Counter(p['val'] for p in pairs).items(),key=lambda t:-t[1])[:8])
print('pos in word',sorted(collections.Counter(p['pos'] for p in pairs).items()))
print('word length',sorted(collections.Counter(p['n'] for p in pairs).items()))
# stream position structure
s=np.array(sorted(p['s'] for p in pairs)); g=np.diff(s)
print('stream gaps between successive pairs: min',g.min(),'median',int(np.median(g)),'max',g.max(),'; gaps<50:',int((g<50).sum()))
for m in (2,3,5,29):
    print(f' stream index mod {m}:',np.bincount(s%m,minlength=m).tolist())
# value difference structure: for bigram echoes, the two runes' values
print('bigram echoes:',[(p['img'],p['line'],p['word'],p['pos']) for p in bi])
# by page
P=collections.Counter(p['img'] for p in pairs); print('pages with 3+ pairs',[(i,c) for i,c in sorted(P.items()) if c>=3])
json.dump(pairs,open('/mnt/project-files/lab-architecture/tests/T327/pairs.json','w'),ensure_ascii=False)
# whole-stream lag-5 equal runes (any word) per page, as context
v=np.array([int(r['value']) for r in R]); eq=(v[:-5]==v[5:]); img=np.array([int(r['img']) for r in R])[:-5]
pc={i:int(eq[img==i].sum()) for i in range(17,73)}; nr={i:int((img==i).sum()) for i in range(17,73)}
print('whole-stream lag-5 equal runes: total',int(eq.sum()),'of',len(eq),'; pages top',sorted(pc.items(),key=lambda t:-t[1])[:6])
