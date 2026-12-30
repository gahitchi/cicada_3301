# T421 output-side toy: cipher copy vs key pool for the near-even equality. See prereg.md. Run from anywhere.
import sys, math, numpy as np, collections
sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench.pipeline import lp1_plain
rng=np.random.default_rng(421); P,_=lp1_plain(); NW=2896; Q=0.8; S=0.9
# LP1 difference profile (as T419 R5)
add=np.zeros(29)
for _ in range(200000):
    a,b=rng.integers(len(P),size=2); L=min(5,len(P[a]),len(P[b]))
    if L==0: continue
    j=rng.integers(L); add[(P[a][j]-P[b][j])%29]+=1
add=(add+add[(-np.arange(29))%29])/2; add/=add.sum(); prof=add[1:]-add[1:].mean()
def enc_word(p,base,prev,copysrc,x):
    out=[]
    for j,v in enumerate(p):
        if copysrc and j<5 and rng.random()<x:
            src=copysrc[rng.integers(len(copysrc))]
            if j<len(src): c=src[j]
            else: c=(v+(base[j%5] if base is not None else rng.integers(29)))%29
        else:
            k=base[j%5] if base is not None else rng.integers(29); c=(v+k)%29
        if c==prev and rng.random()<Q:
            while c==prev: c=(v+rng.integers(29))%29
        out.append(int(c)); prev=c
    return out
def build(rule,x=0.0):
    st=rng.integers(len(P)); ws=[P[(st+i)%len(P)] for i in range(NW)]; ws=[ws[i] for i in rng.permutation(NW)]
    out=[]; prev=-1; lastbase=None; mode=[]
    for p in ws:
        m=rng.random()<0.5; want=0 if m else 1; check=rng.random()<S
        src=[out[i] for i in range(max(0,len(out)-5),len(out)) if mode[i]] if (rule=='O1' and m) else None
        for _ in range(500):
            if m: base=lastbase if (rule=='O2' and lastbase is not None and rng.random()<0.3) else rng.integers(0,29,5)
            else: base=None
            c=enc_word(p,base,prev,src,x)
            if sum(c)%2!=want: continue
            if want==1 and check and any(len(h)==len(c) and h[0]==c[0] and sum(h)%2 for h in out[-5:]): continue
            break
        if m: lastbase=base
        out.append(c); mode.append(m); prev=c[-1]
    return out
def measures(ws):
    N=len(ws); par=[sum(w)%2 for w in ws]
    a=[0,0,0,0]
    for w,k in zip(ws,par):
        for i in range(len(w)-5): a[2*k+1]+=1; a[2*k]+=w[i]==w[i+5]
    pp=(a[0]+a[2])/(a[1]+a[3]); z=(a[0]/a[1]-a[2]/a[3])/math.sqrt(pp*(1-pp)*(1/a[1]+1/a[3]))
    h=0
    for i in range(N):
        if par[i]!=1: continue
        for j in range(i+1,min(N,i+6)):
            if par[j]==1 and len(ws[j])==len(ws[i]): h+=ws[i][0]==ws[j][0]
    flat=[v for w in ws for v in w]; d=sum(flat[i]==flat[i+1] for i in range(len(flat)-1))
    ev=[i for i in range(N) if par[i]==0]
    hn=np.zeros(29); hf=np.zeros(29); rk=collections.defaultdict(lambda:[0,0])
    for ii in range(len(ev)):
        for kk in range(ii+1,len(ev)):
            g=ev[kk]-ev[ii]
            if g>20: break
            w1,w2=ws[ev[ii]],ws[ev[kk]]
            for j in range(min(5,len(w1),len(w2))):
                dd=(w1[j]-w2[j])%29
                if g<=5: hn[dd]+=1; rk[min(kk-ii,4)][1]+=1; rk[min(kk-ii,4)][0]+=dd==0
                elif g>=6: hf[dd]+=1
    rn=hn/hn.sum(); rf=hf/hf.sum(); B=1000*(rn[0]-rf[0]); r=np.corrcoef((rn-rf)[1:],prof)[0,1]
    ex=lambda k:1000*(rk[k][0]/max(1,rk[k][1])-rf[0])
    M6=ex(1)-np.mean([ex(2),ex(3),ex(4)])
    return z,h,d,B,r,M6
def band(v): return '%.2f..%.2f' % (np.percentile(v,2.5),np.percentile(v,97.5))
if sys.argv[1]=='lp2':
    import csv
    W=collections.OrderedDict()
    for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')):
        if r['kind']=='rune' and 17<=int(r['img'])<=72: W.setdefault(r['word_gid'],[]).append(int(r['value']))
    print('LP2', ['%.2f'%v for v in measures(list(W.values()))]); sys.exit()
nd=int(sys.argv[2]); LP2=(4.21,2,86,7.2,-0.02,None)
for rule,x in [(a.split(':')[0],float(a.split(':')[1])) for a in sys.argv[3:]]:
    rows=np.array([measures(build(rule,x)) for _ in range(nd)])
    names=['M1 z','M2 oddshare','M3 doublets','M4 B','M5 r_add','M6 rank1-rank2..4']
    print(rule,x,' | '.join('%s %s' % (n,band(rows[:,i])) for i,n in enumerate(names)),flush=True)
    np.save('/mnt/project-files/lab-architecture/tests/T421/raw_%s_%s.npy'%(rule,x),rows)
