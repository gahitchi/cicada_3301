exec(open('/mnt/project-files/dukotah-check/scripts/t399.py').read().split("names=list(sig)")[0])
names=['S1 step12','S2 lag6 short','S4 gapcorr']
Nn=12956; free=np.arange(1000,Nn-1000+1,25)
def prep(nm):
    p,c=sig[nm]; o=np.argsort(p); return p[o]/Nn, c[o]
data={nm:prep(nm) for nm in names}
def slope_t(x,c):
    X=np.c_[np.ones_like(x),x]; b,res,_,_=np.linalg.lstsq(X,c,rcond=None); r=c-X@b; s2=(r@r)/(len(c)-2)
    se=np.sqrt(s2/((x-x.mean())**2).sum()); return -b[1]/se, X@b, r
def step_fit(x,c):
    cs=np.cumsum(c); n=len(c); tot=cs[-1]; k=np.searchsorted(x,free/Nn); k=k[(k>5)&(k<n-5)]
    sse=((c-c.mean())**2).sum() - (cs[k-1]**2/k + (tot-cs[k-1])**2/(n-k) - tot**2/n)
    j=np.argmin(sse); kk=k[j]; fit=np.r_[np.full(kk,c[:kk].mean()),np.full(n-kk,c[kk:].mean())]; return sse[j], fit
def G(x,c):
    t,lf,r=slope_t(x,c); ssl=(r@r); sss,sf=step_fit(x,c); return t,(ssl-sss)/r.var()
real={nm:G(*data[nm]) for nm in names}
T=sum(real[nm][0] for nm in names); Gj=sum(real[nm][1] for nm in names)
print('per signal slope t, G:',{nm:(round(real[nm][0],2),round(real[nm][1],2)) for nm in names}); print('joint T',round(T,2),'Gj',round(Gj,2))
fits={}
for nm in names:
    x,c=data[nm]; t,lf,r=slope_t(x,c); sss,sf=step_fit(x,c); fits[nm]=(lf,sf,c-lf,c-sf)
rng=np.random.default_rng(401); n0=[];nl=[];ns=[]
for _ in range(2000):
    T0=0;Gl=0;Gs=0
    for nm in names:
        x,c=data[nm]; lf,sf,rl,rs=fits[nm]; k=rng.integers(len(c))
        T0+=slope_t(x,np.roll(c,k))[0]
        Gl+=G(x,lf+np.roll(rl,k))[1]; Gs+=G(x,sf+np.roll(rs,k))[1]
    n0.append(T0); nl.append(Gl); ns.append(Gs)
n0,nl,ns=map(np.array,(n0,nl,ns))
print(f'FADE: T reached by {(n0>=T).sum()}/2000 under no trend')
print(f'shape: Gj {Gj:.2f}; N-line 5/50/95 pct {np.percentile(nl,[5,50,95]).round(2)}; N-step 5/50/95 {np.percentile(ns,[5,50,95]).round(2)}')
# halves
for h,(lo,hi) in {'A':(17,44),'B':(45,72)}.items():
    Th=0; nh=np.zeros(2000)
    for nm in names:
        p,c=sig[nm]; o=np.argsort(p); p=p[o]; c=c[o]; m=(img[np.minimum(p,Nn-1)]>=lo)&(img[np.minimum(p,Nn-1)]<=hi)
        x=p[m]/Nn; cc=c[m]; Th+=slope_t(x,cc)[0]
        r2=np.random.default_rng(7)
        nh+=np.array([slope_t(x,np.roll(cc,r2.integers(len(cc))))[0] for _ in range(2000)])
    print(f'half {h}: joint slope t {Th:.2f}, reached by {(nh>=Th).sum()}/2000 under no trend')
