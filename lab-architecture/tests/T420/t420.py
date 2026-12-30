# T420: do the residues fall on the same words as the even/odd parity class? See prereg.md.
import csv, collections, numpy as np, sys
rng=np.random.default_rng(420); NS=int(sys.argv[1]) if len(sys.argv)>1 else 2000
W=collections.OrderedDict()
for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')):
    if r['kind']=='rune' and 17<=int(r['img'])<=72:
        W.setdefault(r['word_gid'],[int(r['img']),[]])[1].append(int(r['value']))
img=np.array([v[0] for v in W.values()]); ws=[v[1] for v in W.values()]; N=len(ws)
L=np.array([len(w) for w in ws]); par=np.array([sum(w)%2 for w in ws]); HA=img<=44; S16=img<=49
bylen=collections.defaultdict(list)
for i,l in enumerate(L): bylen[l].append(i)
def shuf(lab):
    l=lab.copy()
    for ix in bylen.values(): l[ix]=lab[rng.permutation(ix)]
    return l
def inword(f):  # per word (hits, trials)
    h=np.zeros(N); t=np.zeros(N)
    for k,w in enumerate(ws): a,b=f(w); h[k]=a; t[k]=b
    return h,t
aff=inword(lambda w:(sum(w[i+6]==(24-2*w[i])%29 for i in range(len(w)-6)),max(0,len(w)-6)))
dbl=inword(lambda w:(sum(w[i]==w[i+1] for i in range(len(w)-1)),max(0,len(w)-1)))
eq6=inword(lambda w:(sum(w[i]==w[i+6] for i in range(len(w)-6)),max(0,len(w)-6)))
echo=np.array([any(w[i]==w[i+5] for i in range(len(w)-5)) for w in ws])
def rdiff(ht,lab,m=None):
    h,t=ht; m=np.ones(N,bool) if m is None else m
    e=(lab==0)&m; o=(lab==1)&m
    return h[e].sum()/t[e].sum()-h[o].sum()/t[o].sum(), (int(h[e].sum()),int(t[e].sum()),int(h[o].sum()),int(t[o].sum()))
def test(nm,stat):
    obs,info=stat(par); a,_=stat(par,HA); b,_=stat(par,~HA)
    null=np.array([stat(shuf(par))[0] for _ in range(NS)])
    print('%s even-odd %+.4f %s | half A %+.4f half B %+.4f | |null|>=|obs| %d/%d' % (nm,obs,info,a,b,(np.abs(null)>=abs(obs)).sum(),NS),flush=True)
test('J1 affine lag6',lambda lab,m=None:rdiff(aff,lab,m))
test('J2 in-word doublets',lambda lab,m=None:rdiff(dbl,lab,m))
test('J5 in-word lag6 equal',lambda lab,m=None:rdiff(eq6,lab,m))
# J2b boundary doublets by pair class
bd=collections.Counter(); bt=collections.Counter()
for i in range(N-1):
    k=(int(par[i]),int(par[i+1])); bt[k]+=1; bd[k]+=ws[i][-1]==ws[i+1][0]
print('J2b boundary doublets by (left,right) class (0=even):',{str(k):'%d/%d'%(bd[k],bt[k]) for k in sorted(bt)})
# J3 step 12 in s1-s6 by pair class
idx=np.where(S16)[0]; x=L[idx].astype(float); z=(x-x.mean())/x.std()
prod=z[:-12]*z[12:]; i1=idx[:-12]; i2=idx[12:]
def j3same(lab,m=None):  # POST-HOC (added after seeing J3 output): same-class minus mixed
    ee=(lab[i1]==lab[i2]); return prod[ee].mean()-prod[~ee].mean(), ''
def j3(lab,m=None):
    m=np.ones(N,bool) if m is None else m
    ok=m[i1]&m[i2]; ee=(lab[i1]==0)&(lab[i2]==0)&ok; oo=(lab[i1]==1)&(lab[i2]==1)&ok; mx=(lab[i1]!=lab[i2])&ok
    return prod[ee].mean()-prod[oo].mean(), ('EE %+.3f n%d OO %+.3f n%d mixed %+.3f n%d all %+.3f' % (prod[ee].mean(),ee.sum(),prod[oo].mean(),oo.sum(),prod[mx].mean(),mx.sum(),prod[ok].mean()))
test('J3 step12 s1-s6 EE-OO',j3)
test('J3b POST-HOC same-class minus mixed',j3same)
# J4 near-even aligned equality, echo words removed / only
def near(sel,cls=0):
    r={}
    for nm,(lo,hi) in (('near',(1,5)),('far',(6,20))):
        h=t=0
        for a in range(N):
            if par[a]!=cls or not sel[a]: continue
            for b in range(a+lo,min(N,a+hi+1)):
                if par[b]!=cls or not sel[b]: continue
                for j in range(min(5,len(ws[a]),len(ws[b]))): t+=1; h+=ws[a][j]==ws[b][j]
        r[nm]=(h,t)
    return 1000*(r['near'][0]/r['near'][1]-r['far'][0]/r['far'][1]), r
for nm,sel in (('all even',np.ones(N,bool)),('even, echo words removed',~echo),('even, echo words only',echo),('odd, echo removed (control)',~echo)):
    v,r=near(sel,1 if nm.startswith('odd') else 0); print('J4 %s: near %d/%d far %d/%d  %+.1f permille' % (nm,*r['near'],*r['far'],v),flush=True)
# J4 null for echo-removed even
sel=~echo; obs,_=near(sel); vals=[]
idx0=[i for i in range(N) if par[i]==0]
for _ in range(int(sys.argv[2]) if len(sys.argv)>2 else 300):
    ws2=list(ws); e2=echo.copy(); p=rng.permutation(idx0)
    for i,j in zip(idx0,p): ws2[i]=ws[j]; e2[i]=echo[j]
    wsb,eb=ws,echo; ws,echo=ws2,e2; vals.append(near(~echo)[0]); ws,echo=wsb,eb
vals=np.array(vals); print('J4 null (echo-removed even, within-class shuffle) 97.5th %.1f, reach %d/%d' % (np.percentile(vals,97.5),(vals>=obs).sum(),len(vals)))
print('J4 echo-removed by half:', ['%+.1f'%near(~echo & m)[0] for m in (HA,~HA)])
