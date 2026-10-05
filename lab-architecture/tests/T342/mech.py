# T342: what drives step 12 in s1-s6: which length classes pair up, chains, and is it a word step or a rune step?
import csv, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
for k,r in enumerate(R): r['s']=k
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
ws=list(W.values())[:1783]; L=np.array([len(w) for w in ws]); S=np.array([w[0]['s'] for w in ws]); img=np.array([int(w[0]['img']) for w in ws])
cls=lambda l:'1-2' if l<=2 else '3-4' if l<=4 else '5-7' if l<=7 else '8+'
for lag in (11,12,13):
    T=collections.Counter((cls(L[i]),cls(L[i+lag])) for i in range(len(L)-lag))
    print('lag',lag,{k:T[(k,k)] for k in ('1-2','3-4','5-7','8+')})
# expected same-class counts from marginals
m=collections.Counter(cls(l) for l in L); N=len(L)-12
print('expected same-class at any lag',{k:round(m[k]**2/len(L)**2*N,1) for k in m})
# chains of long words at step 12
long=set(np.where(L>=8)[0]); ch=[i for i in long if i+12 in long]
print('8+ words',len(long),'pairs at step 12',len(ch),'chains of 3+',[ (i,img[i]) for i in ch if i+24 in long])
print('pairs at step 12 (8+): first word img',sorted(collections.Counter(img[i] for i in ch).items()))
# rune distance between starts of words 12 apart
d=S[12:]-S[:-12]; print('rune distance of 12-word step: min',d.min(),'median',int(np.median(d)),'max',d.max())
# rune-step version: length of word starting near rune s and near s+54?
z=(L-L.mean())/L.std(); pos=dict(zip(S,range(len(S))))
for rs in (48,52,54,56,60):
    prs=[(pos[s],pos[s+rs]) for s in S if s+rs in pos]
    print('rune step',rs,'word pairs',len(prs),'mean z*z',round(float(np.mean([z[a]*z[b] for a,b in prs])),3))
seen=set()
for i in sorted(long):
    if i in seen or i-12 in long: continue
    c=[i]
    while c[-1]+12 in long: c.append(c[-1]+12)
    if len(c)>=3:
        seen.update(c); print('chain',len(c),[(int(j),int(img[j]),int(L[j]),''.join(r['ch'] for r in ws[j])) for j in c])
