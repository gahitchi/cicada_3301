import json, numpy as np
D=json.load(open('/mnt/project-files/lab-architecture/tests/T356/doublets.json'))
pos=np.array(sorted(d['i'] for d in D)); half=np.array([d['half'] for d in sorted(D,key=lambda d:d['i'])])
N=12955; n=len(pos)
def r1(p):
    g=np.diff(p); return np.corrcoef(g[:-1],g[1:])[0,1]
def spear(p):
    g=np.diff(p); a=np.argsort(np.argsort(g[:-1])); b=np.argsort(np.argsort(g[1:])); return np.corrcoef(a,b)[0,1]
print('n',n,'first',pos[:5],'last',pos[-3:])
print('lag1 gap corr real', round(r1(pos),3), 'spearman', round(spear(pos),3))
g=np.diff(pos); print('gaps lag2..4', [round(np.corrcoef(g[:-k],g[k:])[0,1],3) for k in (2,3,4)])
rng=np.random.default_rng(3301); R=20000
nullA=np.array([r1(np.sort(rng.choice(N,n,replace=False))) for _ in range(R)])
nullS=np.array([spear(np.sort(rng.choice(N,n,replace=False))) for _ in range(R)])
print('uniform shuffles (exact 86): pearson reach', (nullA>=r1(pos)).sum(),'of',R,'median',round(np.median(nullA),3),'max',round(nullA.max(),3))
print('  spearman reach', (nullS>=spear(pos)).sum(),'of',R)
# coin model: each slot leaks with p=n/N, count free
cn=[]
for _ in range(R):
    p=np.nonzero(rng.random(N)<n/N)[0]
    if len(p)>4: cn.append(r1(p))
cn=np.array(cn); print('coin model reach',(cn>=r1(pos)).sum(),'of',len(cn))
# drop largest-influence gaps
gi=np.diff(pos); prod=(gi[:-1]-gi.mean())*(gi[1:]-gi.mean()); top=np.argsort(prod)[::-1][:5]
print('top 5 contributing gap pairs (gap_k,gap_k+1, positions):',[(int(gi[k]),int(gi[k+1]),int(pos[k]),int(pos[k+1]),int(pos[k+2])) for k in top])
print('contribution share of top 5 to covariance sum', round(prod[top].sum()/prod.sum(),2))
# halves
for h in 'AB':
    p=pos[half==h]; 
    lo,hi=p.min(),p.max()
    nh=np.array([r1(np.sort(rng.choice(np.arange(lo,hi+1),len(p),replace=False))) for _ in range(5000)])
    print('half',h,'n',len(p),'r1',round(r1(p),3),'reach',(nh>=r1(p)).sum(),'of 5000')
# section-rate null: keep per-section counts, place uniformly inside each section
sec=[729,1145,1729,1903,1021,1433,1680,3008,308]; edges=np.cumsum([0]+sec)
cnt=[((pos>=edges[k])&(pos<edges[k+1])).sum() for k in range(9)]
print('section counts',cnt)
ns=[]
for _ in range(R):
    p=np.sort(np.concatenate([rng.choice(np.arange(edges[k],edges[k+1]),cnt[k],replace=False) for k in range(9)]))
    ns.append(r1(p))
ns=np.array(ns); print('section-rate null reach',(ns>=r1(pos)).sum(),'of',R)
# windows: density in 2739-4388
w=((pos>=2739)&(pos<=4388)).sum(); L=4388-2739+1
print('in 2739-4388:',w,'doublets over',L,'slots; even share',round(n*L/N,1))
# best 1650-slot window in shuffles vs real
def best(p,L=1650):
    return max(((p>=s)&(p<s+L)).sum() for s in range(0,N-L,10))
br=best(pos); nb=np.array([best(np.sort(rng.choice(N,n,replace=False))) for _ in range(1000)])
print('best 1650-wide window real',br,'shuffles reach',(nb>=br).sum(),'of 1000, median',np.median(nb))
