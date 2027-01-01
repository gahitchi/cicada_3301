import sys,random,math,bisect
sys.path.insert(0,'/mnt/project-files/lab-architecture')
import numpy as np
N=20000
sv=bytearray([1])*(N+1); sv[0]=sv[1]=0
for i in range(2,142):
    if sv[i]: sv[i*i::i]=bytearray(len(sv[i*i::i]))
P=[i for i in range(N+1) if sv[i]]
fib=[0,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987]
img32=[abs(3301-P[f]) for f in fib]
s1=[272,138,341,131,151,366,199,130,320,18,226,245,91,245,226,18,320,130,199,366,151,131,341,138,272]
s2=[434,1311,312,278,966,204,812,934,280,1071,626,620,809,620,626,1071,280,934,812,204,966,278,312,1311,434]
S=[729,1145,1729,1903,1021,1433,1680,3008,308,12956,2896,604,168,3301,1033,464,541,19]+img32+s1+s2+[29,16,9,11,10,13,23,11,75]
G={5,10,15,24,40,45,50,70,75,16,54,120,126,144,210,27,78,351,650,56,133,912,1539,248,240,3875,496}
def fac(n):
    d={};p=2
    while p*p<=n:
        while n%p==0: d[p]=d.get(p,0)+1;n//=p
        p+=1
    if n>1:d[n]=d.get(n,0)+1
    return d
DV=[[] for _ in range(N+1)]
for d in range(1,N+1):
    for k in range(d,N+1,d): DV[k].append(d)
def phi(n):
    for p in fac(n): n=n//p*(p-1)
    return n
mem={}
def X0(n):
    if n in mem:return mem[n]
    f=fac(n);psi=n
    for p in f: psi=psi//p*(p+1)
    c=sum(phi(math.gcd(d,n//d)) for d in DV[n])
    e2=0 if n%4==0 else 1
    e3=0 if n%9==0 else 1
    for p in f:
        e2*=1 if p==2 else (2 if p%4==1 else 0)
        e3*=1 if p==3 else (2 if p%3==1 else 0)
    g=1+psi/12-e2/4-e3/3-c/2
    assert abs(g-round(g))<1e-6
    mem[n]=(psi,c,round(g));return mem[n]
newm={}
def new(n):
    if n in newm:return newm[n]
    t=0
    for d in DV[n]:
        if 1:
            b=1
            for p,e in fac(n//d).items(): b*={1:-2,2:1}.get(e,0)
            if b:t+=b*X0(d)[2]
    newm[n]=t;return t
assert X0(11)[2]==1 and X0(29)[2]==2 and new(37)==2 and new(22)==0
def A(S):return [x for x in S if x in G]
def B(S):
    T=set(S);h=[]
    for a in T:
        if a<2:continue
        for k,v in zip(('psi','cusps','genus','new'),X0(a)+(new(a),)):
            if v>=10 and v in T and v!=a:h.append((a,k,v))
    return h
def C(Q):
    Q=sorted(set(Q));r=sum(pow(p,(q-1)//2,q)==1 for i,p in enumerate(Q) for q in Q[i+1:])
    return r,sum(p%4==1 for p in Q)
def rep(n,real,nul):
    nul=sorted(nul);print(n,'real',real,'null median',nul[len(nul)//2],'range',nul[0],nul[-1],'>=real',sum(x>=real for x in nul),'of',len(nul))
def t438():
    rng=random.Random(438)
    mv=lambda x:rng.randint(max(2,math.ceil(x*.8)),max(3,int(x*1.2)))
    a,b=A(S),B(S);print('A hits',sorted(a));print('B hits',sorted(b))
    na,nb=[],[]
    for _ in range(2000):
        T=[mv(x) for x in S];na.append(len(A(T)));nb.append(len(B(T)))
    rep('A',len(a),na);rep('B',len(b),nb)
    Q=sorted({x for x in S if x<=N and sv[x] and x>2});r=C(Q);print('C primes',Q,len(Q))
    n=[]
    for _ in range(2000):
        T=set()
        for q in Q:
            c=[p for p in P[bisect.bisect_left(P,q*.8):bisect.bisect_right(P,q*1.2)] if p not in T and p>2]
            T.add(rng.choice(c))
        n.append(C(T))
    rep('C1 residue pairs',r[0],[x[0] for x in n]);rep('C2 1 mod 4',r[1],[x[1] for x in n])
    for q in (29,1033,3301):print(q,'mod4',q%4,'psi,cusps,genus',X0(q),[(p,pow(p,(q-1)//2,q)==1) for p in (29,1033,3301) if p!=q])
lg=[0]*29;x=1
for i in range(28): lg[x]=i;x=x*2%29
CH=np.array([[0 if v==0 else np.exp(2j*np.pi*m*lg[v]/28) for v in range(29)] for m in range(1,15)])
def pos(q):return np.array([0]+[1 if pow(i,(q-1)//2,q)==1 else -1 for i in range(1,q)])
PO={q:pos(q) for q in (29,1033,3301)}
def stats(c,start=0):
    c=np.asarray(c);X=CH[:,c];nz=c!=0;o={}
    for m in range(14):o['D1',m+1,0]=abs(X[m].sum())/math.sqrt(nz.sum())
    for k in range(1,13):
        ok=nz[:-k]&nz[k:]&(c[:-k]!=c[k:]);v=abs((X[:,:-k]*X[:,k:].conj())[:,ok].sum(1))/math.sqrt(ok.sum())
        d=(c[k:]-c[:-k])%29;w=abs(CH[:,d].sum(1))/math.sqrt((d!=0).sum())
        for m in range(14):o['D2',m+1,k]=v[m];o['D3',m+1,k]=w[m]
    for q,t in PO.items():
        v=abs((X*t[(np.arange(len(c))+start)%q]).sum(1))/math.sqrt(nz.sum())
        for m in range(14):o['D4',m+1,q]=v[m]
    return o
def mx(o):
    r={}
    for k,v in o.items():
        if v>r.get(k[0],(0,))[0]:r[k[0]]=(v,k)
    return r
def book(seed):
    from bench import machine
    return np.concatenate([np.array(w,int) for w in machine.book(np.random.default_rng(seed))])
def w(seed):
    c=book(seed);r={k:v[0] for k,v in mx(stats(c)).items()};ctl={}
    if seed<20:
        g=np.random.default_rng(9000+seed)
        for f in (.02,.03,.04,.06):
            d=c.copy()
            for i in range(len(d)-3):
                if g.random()<f:d[i+3]=2*d[i]%29
            ctl[f]=mx(stats(d))['D2']
    return r,ctl
def t439():
    from multiprocessing import Pool
    import os
    from bench.data import LP2
    L=LP2();c=L.c
    img=np.array([int(r['page'])+2 for r in L.rows]);h=int((img<=44).sum())
    print('runes',len(c),'images',img.min(),img.max(),'half A runes',h)
    with Pool(min(4,os.cpu_count())) as p:R=p.map(w,range(200),chunksize=5)
    re=stats(c);M=mx(re);a,b=stats(c[:h]),stats(c[h:],h)
    for f in ('D1','D2','D3','D4'):
        nul=[r[0][f] for r in R];rep(f,round(M[f][0],3),[round(x,3) for x in nul])
        k=M[f][1];fam=[x for x in re if x[0]==f]
        print('   at',k,'half A',round(a[k],2),'rank',sum(a[x]>=a[k] for x in fam),'half B',round(b[k],2),'rank',sum(b[x]>=b[k] for x in fam),'of',len(fam))
    top=max(r[0]['D2'] for r in R)
    for f in (.02,.03,.04,.06):print('control',f,'caught',sum(r[1][f][0]>top and r[1][f][1][2]==3 for r in R[:20]),'of 20')
(t438 if sys.argv[1]=='438' else t439)()
