import numpy as np, csv, collections
rng=np.random.default_rng(412)
runs=np.array([729,1145,1729,1903,1021,1433,1680,3008,308])
def G(d,n):
    t=np.stack([d,n-d],-1).astype(float)+1e-9; e=t.sum(-2,keepdims=True)*t.sum(-1,keepdims=True)/t.sum((-2,-1),keepdims=True)
    return 2*(t*np.log(t/e)).sum((-2,-1))
pr=lambda q:(1-q)/(29-q)
q=0.807; print('A. expected doublets at q=0.807:',round(pr(q)*(runs-1).sum(),1))
N=G(rng.binomial(runs-1,pr(q),size=(5000,9)),runs-1); thr=np.quantile(N,.95)
print(f'   null G median {np.median(N):.2f}, 95th {thr:.2f}')
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['kind']=='rune' and r['part']=='LP2' and r['solved']=='False']
R.sort(key=lambda r:int(r['rune_gid'])); c=np.array([int(r['value']) for r in R]); b=np.r_[0,np.cumsum(runs)]
d=np.array([(c[b[i]+1:b[i+1]]==c[b[i]:b[i+1]-1]).sum() for i in range(9)])
g=G(d,runs-1); print('   LP2 doublets per run',d.tolist(),f'G {g:.2f}, null draws >= it {(N>=g).sum()}/5000')
for q2 in (0.70,0.60,0.50,0.30):
    p=np.full(9,pr(q)); p[[1,3,5,7]]=pr(q2)
    P=G(rng.binomial(runs-1,p,size=(2000,9)),runs-1); print(f'   coin q {q2} in s2,s4,s6,s8 (rate x{pr(q2)/pr(q):.1f}): flagged {(P>thr).sum()}/2000')
# B
def M(ph): return np.array([np.bincount(x,minlength=12).max() for x in ph])
Mn=M(rng.integers(0,12,(100000,9))); tm=np.quantile(Mn,.95); print(f'B. null M 95th {tm} ; P(M>={int(tm)+1}) {(Mn>tm).sum()}/100000')
for k in range(3,10):
    ph=rng.integers(0,12,(20000,9)); ph[:,:k]=rng.integers(0,12,(20000,1)); print(f'   k={k} titles share a phase: flagged {(M(ph)>tm).sum()}/20000')
# C
W=collections.OrderedDict()
for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')):
    if r['kind']=='rune' and (int(r['img'])<=16 or int(r['img'])>=73) and r['plain_value']!='': W.setdefault(r['clause_gid'],set()).add(r['word_gid'])
sz=np.array([len(v) for v in W.values()])
def rank(x): r=np.empty(len(x)); r[np.argsort(x,kind='stable')]=np.arange(len(x)); return r
def stat(s): r=rank(s.astype(float)); return np.mean([np.corrcoef(r[:-k],r[k:])[0,1] for k in (1,2,3)])
s0=stat(sz); Nn=np.array([stat(rng.permutation(sz)) for _ in range(20000)])
print(f'C. LP1 clauses {len(sz)}, ordered lag1-3 {s0:+.3f}; permutations >= it {(Nn>=s0).sum()}/20000; null 95th {np.quantile(Nn,.95):+.3f}')
