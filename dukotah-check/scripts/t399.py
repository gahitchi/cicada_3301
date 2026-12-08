import csv, json, numpy as np
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['kind']=='rune'][:12956]
N=len(R); v=np.array([int(r['value']) for r in R]); wg=[r['word_gid'] for r in R]; img=np.array([int(r['img']) for r in R])
wstart=[k for k in range(N) if k==0 or wg[k]!=wg[k-1]]; wl=np.diff(wstart+[N]); wid=np.zeros(N,int)
for i,s in enumerate(wstart): wid[s:s+wl[i]]=i
z=(wl-wl.mean())/wl.std()
sig={}
sig['S1 step12']=(np.array(wstart[:-12]), z[:-12]*z[12:])
q6=(v[:-6]==v[6:]).mean()
slots=np.array([k for k in range(N-6) if wid[k]==wid[k+6]])
eq=(v[slots]==v[slots+6]).astype(float); af=(v[slots+6]==(24-2*v[slots])%29).astype(float)
print('in-word lag-6 slots',len(slots),'equal',int(eq.sum()),'exp',round(len(slots)*q6,1),'affine',int(af.sum()),'exp',round(len(slots)/29,1))
half=img[slots]<=44
print('  half A equal',int(eq[half].sum()),'exp',round(half.sum()*q6,1),' affine',int(af[half].sum()),'exp',round(half.sum()/29,1),'| half B equal',int(eq[~half].sum()),'exp',round((~half).sum()*q6,1),' affine',int(af[~half].sum()),'exp',round((~half).sum()/29,1))
sig['S2 lag6 short']=(slots, -(eq-q6))
sig['S3 affine']=(slots, af-1/29)
D=sorted(d['i'] for d in json.load(open('/mnt/project-files/lab-architecture/tests/T356/doublets.json')))
g=np.diff(D).astype(float); gm,gv=g.mean(),g.var()
sig['S4 gapcorr']=(np.array(D[1:-1]), (g[:-1]-gm)*(g[1:]-gm)/gv)
names=list(sig)
secst=np.cumsum([729,1145,1729,1903,1021,1433,1680,3008])
halfcut=int(np.argmax(img>=45))
free=np.arange(1000,N-1000+1,25)
def D_at(pos,c,cuts):
    o=np.argsort(pos); p=pos[o]; c=c[o]
    cs=np.concatenate([[0],np.cumsum(c)]); cs2=np.concatenate([[0],np.cumsum(c*c)]); n=len(c)
    k=np.searchsorted(p,cuts)
    nf=k; nb=n-k
    mf=cs[k]/np.maximum(nf,1); mb=(cs[n]-cs[k])/np.maximum(nb,1)
    vf=cs2[k]/np.maximum(nf,1)-mf**2; vb=(cs2[n]-cs2[k])/np.maximum(nb,1)-mb**2
    se=np.sqrt(vf/np.maximum(nf-1,1)+vb/np.maximum(nb-1,1))
    return (mf-mb)/se
def all_D(rot=None,cuts=free):
    out=[]
    for j,nm in enumerate(names):
        pos,c=sig[nm]
        if rot is not None: c=np.roll(c,rot[j])
        out.append(D_at(pos,c,cuts))
    return np.array(out)
named=list(secst)+[halfcut]; labels=[f's{k+2} start' for k in range(8)]+['half line img45']
Dn=all_D(cuts=np.array(named))
print('named cuts: J, min D, per-signal D')
for i,l in enumerate(labels): print(f'  {l} (rune {named[i]}, img {img[named[i]]}): J {Dn[:,i].sum():.2f} min {Dn[:,i].min():.2f} |', ' '.join(f'{x:.2f}' for x in Dn[:,i]))
Df=all_D(); J=Df.sum(0); M=Df.min(0)
bJ=free[np.argmax(J)]; bM=free[np.argmax(M)]
best=[free[np.argmax(Df[j])] for j in range(4)]
print(f'free scan: max J {J.max():.2f} at rune {bJ} (img {img[bJ]}); max min-D {M.max():.2f} at rune {bM} (img {img[bM]})')
print('own best cuts:', {names[j]:(int(best[j]),int(img[best[j]]),round(float(Df[j].max()),2)) for j in range(4)}, 'spread',int(max(best)-min(best)))
rng=np.random.default_rng(399); nJ=[];nM=[];nS=[]
for _ in range(2000):
    rot=[rng.integers(len(sig[nm][1])) for nm in names]
    d=all_D(rot); nJ.append(d.sum(0).max()); nM.append(d.min(0).max()); b=[free[np.argmax(d[j])] for j in range(4)]; nS.append(max(b)-min(b))
nJ,nM,nS=map(np.array,(nJ,nM,nS))
print(f'null: max J reach {(nJ>=J.max()).sum()}/2000 (median {np.median(nJ):.2f}); max min-D reach {(nM>=M.max()).sum()}/2000 (median {np.median(nM):.2f}); spread as tight {(nS<=max(best)-min(best)).sum()}/2000 (median {int(np.median(nS))})')
