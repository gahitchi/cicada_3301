# T411 pipeline null for T359 (see prereg.md)
import csv,collections,numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune']
def words(sel):
    W=collections.OrderedDict()
    for r in R:
        if sel(r): W.setdefault(r['word_gid'],[]).append(r)
    ws=list(W.values()); return np.array([len(w) for w in ws],float),np.array([int(w[0]['clause_gid']) for w in ws])
L1,S1=words(lambda r:(int(r['img'])<=16 or int(r['img'])>=73) and r['plain_value']!='')
L2,S2=words(lambda r:17<=int(r['img'])<=49)
def stats(x,lb):
    z=(x-x.mean())/x.std(); p=z[:-1]*z[1:]; same=lb[:-1]==lb[1:]
    a=p[same].mean()-p[~same].mean()
    us,inv=np.unique(lb,return_inverse=True); sz=np.bincount(inv); m=np.bincount(inv,x)/sz
    b=((m-x.mean())**2*sz).sum()/len(us)
    return a,b
def lag(x,k): z=(x-x.mean())/x.std(); return np.mean(z[:-k]*z[k:])
rng=np.random.default_rng(411)
def v2(x):
    perm=rng.permutation(12); o=x.copy()
    for i in range(0,len(x)-11,12): o[i:i+12]=x[i:i+12][perm]
    return o
def v3(x):
    o=x.copy()
    for i in range(0,len(x)-11,12): o[i:i+12]=rng.permutation(x[i:i+12])
    return o
print('LP1 words',len(L1),'sentences',len(set(S1)),'| LP2 s1-s6 words',len(L2),'sentences',len(set(S2)))
a0,b0=stats(L1,S1); print(f'LP1 unscrambled: a {a0:+.3f} b {b0:.3f} lag1 {lag(L1,1):+.3f} lag12 {lag(L1,12):+.3f}')
N=np.array([stats(rng.permutation(L1),S1) for _ in range(1000)]); qa,qb=np.quantile(N[:,0],.975),np.quantile(N[:,1],.975)
print(f'V1 book-wide: a median {np.median(N[:,0]):+.3f} 97.5th {qa:+.3f}; b median {np.median(N[:,1]):.3f} 97.5th {qb:.3f}')
print(f'LP1 unscrambled flagged: a {a0>qa} b {b0>qb}')
for nm,f in (('V2 fixed 12-block order',v2),('V3 new order per 12-block',v3)):
    S=[];lg=[]
    for _ in range(300):
        y=f(L1); S.append(stats(y,S1)); lg.append((lag(y,1),lag(y,12)))
    S=np.array(S); lg=np.array(lg); fa=S[:,0]>qa; fb=S[:,1]>qb
    print(f'{nm}: flagged by a {fa.sum()}/300, by b {fb.sum()}/300, by a or b {(fa|fb).sum()}/300; median a {np.median(S[:,0]):+.3f} b {np.median(S[:,1]):.3f}; lag1 {np.median(lg[:,0]):+.3f} lag12 {np.median(lg[:,1]):+.3f}')
a2,b2=stats(L2,S2); M=np.array([stats(rng.permutation(L2),S2) for _ in range(2000)])
print(f'LP2 s1-s6: a {a2:+.3f} (shuffles >= {(M[:,0]>=a2).sum()}/2000), b {b2:.3f} (shuffles >= {(M[:,1]>=b2).sum()}/2000); lag1 {lag(L2,1):+.3f} lag12 {lag(L2,12):+.3f}')
