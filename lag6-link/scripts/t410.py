# T410: is the in-word lag-6 equality shortfall the same thing as the affine excess c'=(24-2c) mod 29?
import csv,sys,numpy as np,collections
T=int(sys.argv[1]) if len(sys.argv)>1 else 2000
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['kind']=='rune' and r['part']=='LP2' and 17<=int(r['img'])<=72]
v=np.array([int(r['value']) for r in R]); img=np.array([int(r['img']) for r in R])
mode=sys.argv[2] if len(sys.argv)>2 else 'joined'
key=[(r['word_gid'],) if mode=='joined' else (r['word_gid'],r['page']) for r in R]
words=collections.OrderedDict()
for i,k in enumerate(key): words.setdefault(k,[]).append(i)
W=[np.array(w) for w in words.values()]
print('mode',mode,'runes',len(v),'words',len(W))
# pair list (word-level index, i)
pairs=[(wi,i) for wi,w in enumerate(W) for i in range(len(w)-6)]
P=len(pairs); pw=np.array([p[0] for p in pairs]); pi=np.array([p[1] for p in pairs])
pa=np.array([W[w][i] for w,i in pairs]); pb=pa+6
half=np.array([img[W[w][0]]<=44 for w,i in pairs])
wl=np.array([len(W[w]) for w in pw])
def echo_words(x):
    e=np.zeros(len(W),bool)
    for wi,w in enumerate(W):
        s=x[w]
        if len(s)>5 and (s[5:]==s[:-5]).any(): e[wi]=True
    return e
def pair_echo(x):  # pair shares a rune position with an in-word lag-5 equal pair
    eq5=set()
    for w in W:
        s=x[w]
        for j in range(len(s)-5):
            if s[j]==s[j+5]: eq5.add(w[j]); eq5.add(w[j+5])
    return np.array([(a in eq5) or (b in eq5) for a,b in zip(pa,pb)])
def strata(x):
    ew=echo_words(x)[pw]; pe=pair_echo(x)
    return {'start i':np.minimum(pi,4),'word len':np.minimum(wl,11),'echo word':ew.astype(int),
            'pair touches lag5':pe.astype(int),'half':(~half).astype(int)}
def EA(x):
    a=x[pa]; b=x[pb]; return (b==a),(b==(24-2*a)%29)
# word-length groups for fast in-word shuffles
groups=collections.defaultdict(list)
for wi,w in enumerate(W): groups[len(w)].append(wi)
def shuffle(x,rng):
    y=x.copy()
    for L,ws in groups.items():
        idx=np.stack([W[w] for w in ws]); perm=np.argsort(rng.random(idx.shape),axis=1)
        y[idx]=x[np.take_along_axis(idx,perm,1)]
    return y
def soft(rng,n,s=0.8363):  # T397 synthetic: random stream, single soft resample on doublet
    x=rng.integers(0,29,n); r=rng.integers(0,29,n); u=rng.random(n)
    for i in range(1,n):
        if x[i]==x[i-1] and u[i]<s: x[i]=r[i]
    return x
def profile(x,S=None):
    E,A=EA(x); S=S or strata(x); out={'all':(int(E.sum()),int(A.sum()))}
    for f,lab in S.items():
        for k in np.unique(lab): m=lab==k; out[(f,int(k))]=(int(E[m].sum()),int(A[m].sum()),int(m.sum()))
    # per first-rune c
    a=x[pa]
    out['byc']=(np.bincount(a[E],minlength=29),np.bincount(a[A],minlength=29))
    return out
rng=np.random.default_rng(410)
real=profile(v); Sreal=strata(v)
print('pairs',P,'E (c\'=c)',real['all'][0],'A (affine)',real['all'][1])
# null 1: in-word shuffles, strata recomputed per shuffle for echo-based, fixed for positional
sh=[profile(shuffle(v,rng)) for _ in range(T)]
def summ(name,sims,obs):
    keys=[k for k in obs if k not in('byc',)]
    print('\n==',name,'T=%d'%len(sims))
    for k in keys:
        if k not in obs: continue
        o=obs[k]; arr=np.array([s.get(k,(0,0,0))[:2] for s in sims])
        mE,mA=arr.mean(0)
        print('%-26s E %3d exp %5.1f (<=: %4d)  A %3d exp %5.1f (>=: %4d)%s'%(str(k),o[0],mE,(arr[:,0]<=o[0]).sum(),o[1],mA,(arr[:,1]>=o[1]).sum(),'  pairs %d'%o[2] if len(o)>2 else ''))
summ('in-word shuffle',sh,real)
# relocation test across strata: corr of E-deficit with A-excess over all strata cells (positional families only, fixed labels)
def corrstat(prof,mean):
    ks=[k for k in prof if isinstance(k,tuple)]
    d=np.array([mean[k][0]-prof[k][0] for k in ks]); x=np.array([prof[k][1]-mean[k][1] for k in ks])
    return float(np.corrcoef(d,x)[0,1])
mean={k:np.mean([s.get(k,(0,0,0))[:2] for s in sh],0) for k in real if isinstance(k,tuple)}
cr=corrstat(real,mean); cs=[corrstat(s,mean) for s in sh[:T]]
print('\nstrata corr(E deficit, A excess): real %.3f, shuffles >= real %d/%d'%(cr,sum(c>=cr for c in cs),len(cs)))
# per-rune relocation: deficit in E for rune c vs excess in A for rune c
bE=np.mean([s['byc'][0] for s in sh],0); bA=np.mean([s['byc'][1] for s in sh],0)
dE=bE-real['byc'][0]; xA=real['byc'][1]-bA
rc=float(np.corrcoef(dE,xA)[0,1]); rcs=[float(np.corrcoef(bE-s['byc'][0],s['byc'][1]-bA)[0,1]) for s in sh]
print('per-rune corr(E deficit, A excess): real %.3f, shuffles >= real %d/%d'%(rc,sum(c>=rc for c in rcs),len(rcs)))
print('E by rune', list(real['byc'][0])); print('E exp    ', [round(z,1) for z in bE])
print('A by rune', list(real['byc'][1])); print('A exp    ', [round(z,1) for z in bA])
# null 2: synthetic soft-resample streams with LP2 word breaks
syn=[profile(soft(rng,len(v))) for _ in range(min(T,500))]
summ('synthetic soft-resample',syn,real)
# planted control: take shuffles, relocate every equal lag-6 pair at start i=0 in half A to affine, + 12 extra affine at i=0 half A
def plant(x,rng):
    y=x.copy(); m=(pi==0)&half
    for a,b in zip(pa[m],pb[m]):
        if y[a]==y[b] and y[a]!=8: y[b]=(24-2*y[a])%29
    cand=np.where(m)[0]; rng.shuffle(cand)
    for j in cand[:12]: y[pb[j]]=(24-2*y[pa[j]])%29
    return y
det=0;crs=[]
for t in range(50):
    y=plant(shuffle(v,rng),rng); pr=profile(y,None)
    c=corrstat(pr,mean); crs.append(c)
    det+= (c>=np.quantile(cs,0.99))
print('\nplanted relocation (i=0, half A): strata corr median %.3f, above shuffle 99th pct in %d/50'%(np.median(crs),det))
y=plant(shuffle(v,rng),rng); pr=profile(y); print('one planted example: all',pr['all'],'start0',pr[('start i',0)],'halfA',pr[('half',0)])
