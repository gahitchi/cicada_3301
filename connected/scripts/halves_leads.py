"""Two-halves rule on older LP2 leads (user 13 Oct 19:58: keep a pattern only if it shows on one half and again on the other).
H1 = images 17-44, H2 = images 45-72. Each lead recomputed per half from the real LP2 stream (bench loader)."""
import sys,numpy as np,json
sys.path.insert(0,'/mnt/project-files/lab-architecture')
from bench.data import lp2
L=lp2(); c=L.c; img=L.page_no+17
rng=np.random.default_rng(761); out={}
H={'H1':img<=44,'H2':img>=45}
def flat_skip(n):  # flat key + skip rule surrogate with LP2's escape rate
    x=np.empty(n,int); x[0]=rng.integers(29)
    for i in range(1,n):
        v=rng.integers(29)
        while v==x[i-1] and rng.random()<0.81: v=rng.integers(29)
        x[i]=v
    return x
for h,m in H.items():
    x=c[m]; n=len(x); r={}
    # R1 doublet rate
    r['doublets']=int((x[1:]==x[:-1]).sum()); r['doublet_rate']=r['doublets']/(n-1); r['escape_rate']=r['doublet_rate']*29
    # R3 lag-142 and in-word lag-5: match rate vs neighbours lags (z vs lags 100-300)
    def match(lag,y=x): return np.mean(y[lag:]==y[:-lag])
    lags=np.arange(100,301); mr=np.array([match(l) for l in lags])
    r['lag142_z']=float((match(142)-mr.mean())/mr.std())
    # diff-IoC at lag 142 (feedback form): distribution of (x[i]-x[i-142]) mod 29
    def dioc(lag): d=(x[lag:]-x[:-lag])%29; f=np.bincount(d,minlength=29); return (f*(f-1)).sum()/(len(d)*(len(d)-1))*29
    di=np.array([dioc(l) for l in lags]); r['lag142_diffIoC_z']=float((dioc(142)-di.mean())/di.std())
    w=L.word[m]; same=(w[5:]==w[:-5]); eq=(x[5:]==x[:-5])
    sw=[(w[k:]==w[:-k]) for k in range(1,9)]; rates=[np.mean((x[k:]==x[:-k])[s]) for k,s in zip(range(1,9),sw)]
    r['inword_lag_rates_1to8']=[round(v,4) for v in rates]
    # binomial z for in-word lag5 vs 1/29
    k5=eq[same].sum(); n5=same.sum(); r['inword_lag5_z']=float((k5-n5/29)/np.sqrt(n5/29*(28/29)))
    # R4 per-page under-dispersion: mean per-page chi2 (rune counts) vs flat-skip surrogates
    pg=L.page_no[m]
    def page_chi(y):
        s=0;k=0
        for p in np.unique(pg):
            f=np.bincount(y[pg==p],minlength=29); e=f.sum()/29; s+=((f-e)**2/e).sum(); k+=1
        return s/k
    obs=page_chi(x); null=np.array([page_chi(flat_skip(n)) for _ in range(200)])
    r['page_chi_mean']=obs; r['page_chi_z']=float((obs-null.mean())/null.std())
    # R8 repeated 5-grams vs flat-skip surrogates
    def rep5(y): g={}; 
    def rep(y,k=5):
        seen={};cnt=0
        for i in range(len(y)-k+1):
            t=tuple(y[i:i+k]); cnt+=t in seen; seen[t]=1
        return cnt
    o5=rep(x); n5s=np.array([rep(flat_skip(n)) for _ in range(200)])
    r['rep5']=o5; r['rep5_null']=float(n5s.mean()); r['rep5_P']=float((np.sum(n5s>=o5)+1)/201)
    out[h]=r
# too-even word mix: chi2 of length classes over 100-word blocks vs own-length shuffle, per half (non-red words)
wl=L.word_lens; ws=L.word_start; wimg=img[ws]; red=L.red[ws]
def blockchi(v):
    cls=np.minimum(v,9); B=len(v)//100; v=cls[:B*100].reshape(B,100)
    tot=np.array([np.sum(v==k) for k in range(1,10)])/B
    return sum(((np.sum(v==k,axis=1)-tot[k-1])**2/max(tot[k-1],1e-9)).sum() for k in range(1,10))
for h,mm in (('H1',wimg<=44),('H2',wimg>=45)):
    v=wl[mm&~red]; o=blockchi(v); nl=np.array([blockchi(rng.permutation(v)) for _ in range(2000)])
    out[h]['evenmix_z']=float((o-nl.mean())/nl.std())
json.dump(out,open('/mnt/project-files/connected/results_halves_leads.json','w'),indent=1,default=float)
for h in out: print(h,{k:(round(v,3) if isinstance(v,float) else v) for k,v in out[h].items()})
