# T338b: how far does the word-length mirror around word ~1445 reach, and how does its score compare with LP2's own shuffles (max over all centres)?
import csv, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
ws=list(W.values()); L=np.array([len(w) for w in ws],float); n=len(L); img=[int(w[0]['img']) for w in ws]
def scores(z,K):
    S=np.full(n,np.nan); acc=np.zeros(n-2*K)
    for k in range(1,K+1): acc+=z[K-k:n-K-k]*z[K+k:n-K+k]
    S[K:n-K]=acc/K; return S
z=(L-L.mean())/L.std()
for K in (25,50,100,150,200,300,400,600):
    S=scores(z,K); c=int(np.nanargmax(S))
    print(f'K={K}: best centre word {c} img {img[c]} score {S[c]:.3f}; word 1445 {S[1445]:.3f}; 1440 {S[1440]:.3f}')
# reach: mean product by distance band around centre 1445
c=1445
for a,b in ((1,5),(6,10),(11,25),(26,50),(51,100),(101,200),(201,400),(401,800),(801,1400)):
    k=np.arange(a,b+1); k=k[(c-k>=0)&(c+k<n)]; print(f'  k {a}-{b}: mean z*z {np.mean(z[c-k]*z[c+k]):.3f}, equal lengths {int((L[c-k]==L[c+k]).sum())}/{len(k)}')
rng=np.random.default_rng(1)
for K in (50,100,200):
    mx=[]
    for t in range(200):
        s=rng.permutation(z); mx.append(np.nanmax(scores(s,K)))
    mx=np.sort(mx); real=np.nanmax(scores(z,K)); print(f'K={K}: LP2 max {real:.3f}; 200 own-shuffles max: median {np.median(mx):.3f}, top 5 {np.round(mx[-5:],3).tolist()}, shuffles >= LP2: {int((mx>=real).sum())}')
