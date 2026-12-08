# T388 fabric check: do weave-type fixed orders inside 12-word blocks restore neighbour structure (word-length lag 1) in LP2 s1-s6?
# Assumption: LP1 solved plaintext stands in for ordered LP text (negative lag-1 word-length product, as T374).
import csv,collections,math,itertools,numpy as np,sys
A='/mnt/project-files/atomic/'
rng=np.random.default_rng(388)
def words(sel,plain=False):
    W=collections.OrderedDict()
    for r in csv.DictReader(open(A+'runes.csv')):
        if r['kind']!='rune' or not sel(int(r['img'])): continue
        if plain and r['plain_value']=='': continue
        k=(r['segment'],r['word_gid']); W[k]=W.get(k,0)+1
    return np.array(list(W.values()),float)
lp1=words(lambda i:i<=16 or i>=73,True)
s16=words(lambda i:17<=i<=49); s79=words(lambda i:50<=i<=72)
N=12
# ---- weave family on 12 ----
def grid_orders(n):
    out=[]
    for r in range(1,n+1):
        if n%r: continue
        c=n//r; G=np.arange(n).reshape(r,c)
        out.append(('transpose %dx%d'%(r,c),G.T.ravel()))
        out.append(('serp-rows %dx%d'%(r,c),np.concatenate([g if i%2==0 else g[::-1] for i,g in enumerate(G)])))
        out.append(('serp-cols %dx%d'%(r,c),np.concatenate([g if i%2==0 else g[::-1] for i,g in enumerate(G.T)])))
        for s in range(1,c):
            out.append(('twill %dx%d s%d'%(r,c,s),np.concatenate([np.roll(G[i],-(i*s)%c) for i in range(r)])))
            out.append(('twill-cols %dx%d s%d'%(r,c,s),np.concatenate([np.roll(G.T[j],-(j*s)%r) for j in range(c)]) if r>1 else G.ravel()))
    for k in range(2,n):
        if math.gcd(k,n)==1: out.append(('satin step %d'%k,(np.arange(n)*k)%n))
    out.append(('reverse',np.arange(n)[::-1]))
    return out
fam={}
for n in (2,3,4,6,12):
    for nm,p in grid_orders(n):
        P=np.concatenate([p+n*b for b in range(N//n)])
        for tag,Q in (('',P),(' inv',np.argsort(P))):
            key=tuple(Q)
            if key==tuple(range(N)) or key in fam: continue
            fam[key]='n%d %s%s'%(n,nm,tag)
F=np.array(list(fam.keys())); names=list(fam.values()); K=len(F)
def apply(x,o,Q):
    y=x.copy(); m=(len(x)-o)//N
    if m>0:
        B=x[o:o+m*N].reshape(m,N); y[o:o+m*N]=B[:,Q].ravel()
    return y
def lag1(x):
    z=(x-x.mean())/x.std(); return np.mean(z[:-1]*z[1:])
def score(x,Q):  # most negative lag 1 over the 12 grid starts
    return min(lag1(apply(x,o,Q)) for o in range(N))
def fam_scores(x): return np.array([score(x,Q) for Q in F])
def rand_scores(x,R): return np.array([score(x,rng.permutation(N)) for _ in range(R)])
def report(nm,x,R=1000):
    fs=fam_scores(x); rs=rand_scores(x,R); b=fs.argmin()
    # family-wise: best of K random perms, 200 draws (reuse pool by resampling)
    fw=np.array([rng.choice(rs,K,replace=False).min() for _ in range(200)])
    print(f'{nm}: words {len(x)}, lag1 as is {lag1(x):.3f}; family {K} orders x 12 starts; best {names[b]} {fs[b]:.3f}; random orders at or below: {(rs<=fs[b]).sum()}/{R}; best-of-{K}-random at or below: {(fw<=fs[b]).sum()}/200; family median {np.median(fs):.3f} vs random median {np.median(rs):.3f}')
    order=np.argsort(fs)[:5]; print('   top5:',[(names[i],round(fs[i],3)) for i in order])
    return fs,rs
print('family size',K)
if 'plant' in sys.argv or 'plantbig' in sys.argv:
    if 'plantbig' in sys.argv: lp1=np.resize(lp1,len(s16)); print('LP1 tiled to',len(lp1),'words (assumption: repeated text, power estimate only)')
    print('== planted weaves in LP1 plaintext (scramble with a family order, random grid start) ==')
    hits=0
    for t in range(12):
        j=rng.integers(K); o=rng.integers(N); P=np.argsort(F[j])  # scramble so that F[j] restores
        x=apply(lp1,o,P); fs=fam_scores(x); rk=int((fs<fs[j]).sum())+1
        rs=rand_scores(x,300)
        print(f' planted {names[j]:28s} start {o}: rank of true order in family {rk}/{K}; its score {fs[j]:.3f}; random orders at or below {(rs<=fs[j]).sum()}/300; best family member {names[fs.argmin()]}')
        hits+=rk==1
    print(' true order ranked first in',hits,'of 12')
    print('== false-alarm control: LP1 scrambled by random non-family orders ==')
    for t in range(6):
        P=rng.permutation(N); o=rng.integers(N); x=apply(lp1,o,P); report(' random-scrambled LP1',x,300)
else:
    report('LP1 plaintext unscrambled (reference)',lp1,300)
    report('LP2 s1-s6',s16)
    h=len(s16)//2
    report('LP2 s1-s6 first half',s16[:h]); report('LP2 s1-s6 second half',s16[h:])
    report('LP2 s7-s9 (no step 12, side check)',s79)
