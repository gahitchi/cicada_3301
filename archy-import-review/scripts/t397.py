import csv,collections,numpy as np
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['kind']=='rune' and r['part']=='LP2' and 17<=int(r['img'])<=72]
alpha=sorted(set(r['ch'] for r in R)); idx={c:i for i,c in enumerate(alpha)}
x=np.array([idx[r['ch']] for r in R]); wid=np.array([int(r['word_gid']) for r in R]); img=np.array([int(r['img']) for r in R])
N=len(x); print('runes',N,'alphabet',len(alpha),'doublets',int((x[1:]==x[:-1]).sum()))
halfA=img<=44
def counts(s):
    out={}
    for lag in (5,6):
        m=(s[lag:]==s[:-lag])&(wid[lag:]==wid[:-lag])
        out[lag]=(int(m.sum()),int((m&halfA[:-lag]).sum()),int((m&~halfA[:-lag]).sum()))
    return out
obs=counts(x); print('LP2 (all, A, B):',obs)
rng=np.random.default_rng(397); s_=0.8363; T=2000
sims={5:[],6:[]}
for t in range(T):
    s=rng.integers(0,29,N); r1=rng.integers(0,29,N); u=rng.random(N)
    for i in range(1,N):           # their soft single-resample no-repeat rule
        if s[i]==s[i-1] and u[i]<s_: s[i]=r1[i]
    c=counts(s)
    for l in (5,6): sims[l].append(c[l])
for l in (5,6):
    a=np.array(sims[l])
    for j,nm in enumerate(('all','A','B')):
        o=obs[l][j]; v=a[:,j]
        print('lag',l,nm,'LP2',o,'model median',int(np.median(v)),'range',v.min(),v.max(),'>=LP2',int((v>=o).sum()),'<=LP2',int((v<=o).sum()),'of',T)
