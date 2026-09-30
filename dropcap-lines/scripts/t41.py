import csv,collections,numpy as np,json,sys
from lm import make,runes
SC={'letter':make(False),'digraph':make(True)}
def primes(n):
    s=[];k=2
    while len(s)<n:
        if all(k%p for p in s if p*p<=k): s.append(k)
        k+=1
    return s
PR=primes(400); TOT=np.array([(p-1)%29 for p in PR])
DC=[4,1,17,7,7,2,15,24,24,24,25,13]
DCP=[PR[v]%29 for v in DC]
KEYS=[[23,10,1,10,9,10,16,26],[0,10,4,0,1,19,0,18,4,18,9,0,18],[5,10,4,5,1,19,0,18,4,18,9,5,18],DC]
def cands(c):
    c=np.array(c); L=len(c); out=[]
    s=np.arange(29)[:,None]
    out.append((c[None,:]-s)%29); out.append((28-c[None,:]+s)%29)
    for K in KEYS:
        K=np.array(K); ph=np.arange(len(K))[:,None]; kk=K[(ph+np.arange(L)[None,:])%len(K)]
        out.append((c[None,:]-kk)%29); out.append((c[None,:]+kk)%29)
    idx=np.arange(200)[:,None]+np.arange(L)[None,:]; out.append((c[None,:]-TOT[idx])%29)
    return np.vstack(out)
def best(c):
    C=cands(c); return {k:float(f(C).max()) for k,f in SC.items()}
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['solved']!='True']
LN=collections.OrderedDict()
for r in sorted(R,key=lambda r:int(r['rune_gid'])): LN.setdefault((int(r['page']),int(r['line'])),[]).append(int(r['value']))
keys=[k for k,v in LN.items() if len(v)>=3]
S={k:best(LN[k]) for k in keys}
json.dump({'%d_%d'%k:v for k,v in S.items()},open('line_scores.json','w'))
pages=sorted(set(p for p,_ in keys)); lines_of={p:sorted(l for q,l in keys if q==p) for p in pages}
sel={}
# A: index mod line count on every page
sel['A']=sorted({(p,lines_of[p][v%len(lines_of[p])]) for p in pages for v in set(DC)})
# B: prime as book-wide 1-based line number
sel['B']=sorted({keys[p-1] for p in set(PR[v] for v in DC) if p-1<len(keys)})
# C: k-th drop cap -> k-th unsolved page
sel['C']=sorted({(pages[k],lines_of[pages[k]][v%len(lines_of[pages[k]])]) for k,v in enumerate(DC)})
# D: drop-cap start lines on own page
DL={0,7,6,2}
sel['D']=sorted({(p,l) for p in pages for l in lines_of[p] if l in DL})
rng=np.random.default_rng(41)
res={}
arr={d:np.array([S[k][d] for k in keys]) for d in SC}
kidx={k:i for i,k in enumerate(keys)}
for name,s in sel.items():
    ii=np.array([kidx[k] for k in s])
    for d in SC:
        real=arr[d][ii].mean()
        null=np.array([arr[d][rng.choice(len(keys),len(ii),replace=False)].mean() for _ in range(10000)])
        p=(1+(null>=real).sum())/10001
        res[(name,d)]=(len(ii),real,null.mean(),null.std(),p)
        print(f'{name} {d}: n={len(ii)} mean best {real:.3f} null {null.mean():.3f}±{null.std():.3f} P {p:.4f}')
print('B lines',sel['B']); print('C lines',sel['C'])
# top lines overall
for d in SC:
    top=sorted(keys,key=lambda k:-S[k][d])[:5]; print(d,'top lines',[(k,round(S[k][d],2)) for k in top])
# positive control: plant English enciphered lines
held=open('gutenberg/chesterton-thursday.txt').read()[60000:120000]
for d,dg in (('letter',False),('digraph',True)):
    eng=runes(held,dg)
    for n in (12,9):
        ps=[]
        for trial in range(20):
            ii=rng.choice(len(keys),n,replace=False); a=arr[d].copy()
            for i in ii:
                L=len(LN[keys[i]]); o=int(rng.integers(0,len(eng)-L)); pl=eng[o:o+L]
                m=int(rng.integers(4))
                if m==0: c=(pl+int(rng.integers(29)))%29
                elif m==1: c=(28-pl+int(rng.integers(29)))%29
                elif m==2:
                    K=np.array(KEYS[int(rng.integers(3))]); ph=int(rng.integers(len(K))); c=(pl+K[(ph+np.arange(L))%len(K)])%29
                else:
                    j=int(rng.integers(200)); c=(pl+TOT[j:j+L])%29
                a[i]=best(list(c))[d]
            real=a[ii].mean(); null=np.array([a[rng.choice(len(keys),n,replace=False)].mean() for _ in range(2000)])
            ps.append((1+(null>=real).sum())/2001)
        print(f'control {d} n={n}: median P {np.median(ps):.4f}, share P<0.01 {np.mean(np.array(ps)<0.01):.2f}')
