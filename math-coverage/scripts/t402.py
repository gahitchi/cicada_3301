import random, numpy as np, time
random.seed(1033); rng=np.random.default_rng(3301)
t0=time.time()
B60=list(map(int,open('/mnt/project-files/math-coverage/data/base60_values.txt').read().split()))
hx=open('/mnt/project-files/math-coverage/data/anend_hex_img73.txt').read().strip()
HEX=[int(hx[i:i+2],16) for i in range(0,128,2)]
M=300
isp=[False,False]+[all(n%d for d in range(2,int(n**.5)+1)) for n in range(2,M)]
P={n for n in range(M) if isp[n]}
def phi(n):
    r=n;m=n;d=2
    while d*d<=m:
        if m%d==0:
            while m%d==0: m//=d
            r-=r//d
        d+=1
    if m>1: r-=r//m
    return r
fib={0,1};a,b=1,2
while b<M: fib.add(b); a,b=b,a+b
luc=set();a,b=2,1
while a<M: luc.add(a); a,b=b,a+b
totv={phi(m) for m in range(1,2000)}
Z=[14,21,25,30,32,37,40,43,48,49,52,56,59,60,65,67,69,72,75,77,79,82,84,87,88,92,94,95,98,101,103,105,107,111,111,114,116,118,121,122,124,127,129,131,133,134,138,139,141,143,146,147,150,150,153,156,157,158,161,163,165,167,169,169,173,174,176,178,179,182,184,185,187,189,192,193,195,196,198,201,202,204,205,207,209,211,213,214,216,219,220,221,224,224,227,229,231,231,233,236,237,239,241,242,244,247,248,249,251,253,255]
def mu0(n): return n>0 and any(n%(p*p)==0 for p in P if p*p<=n)
cls={'prime':P,'fibonacci':fib,'lucas':luc,'triangular':{i*(i+1)//2 for i in range(30)},'square':{i*i for i in range(20)},
 'cube':{i**3 for i in range(8)},'totient_value':totv,'palindrome':{n for n in range(M) if str(n)==str(n)[::-1]},
 'emirp':{p for p in P if str(p)!=str(p)[::-1] and int(str(p)[::-1]) in P},'mersenne':{2**k-1 for k in range(1,9)},
 'perfect':{6,28,496},'zeta_floor':set(Z),'mu_zero':{n for n in range(M) if mu0(n)}}
out=[]
def pr(*x):
    s=' '.join(map(str,x)); print(s,flush=True); out.append(s)
BEN=np.log10(1+1/np.arange(1,10))
def benf(v):
    d=[int(str(x)[0]) for x in v if x>0]; c=np.bincount(d,minlength=10)[1:]; e=BEN*len(d)
    return float(((c-e)**2/e).sum())
PR=[257,263,269,271,277,281,283,293,307]
inv={p:np.array([0]+[pow(i,p-2,p) for i in range(1,p)]) for p in PR}
def seqstats(v):
    v=np.array(v); s={}
    s['fibrec256']=int(((v[:-2]+v[1:-1])%256==v[2:]).sum())
    w=v%60; s['fibrec60']=int(((w[:-2]+w[1:-1])%60==w[2:]).sum())
    col=np.where(v%2==0,v//2,3*v+1); s['collatz']=int((col[:-1]==v[1:]).sum())
    ph=np.array([phi(int(x)) if x>0 else -1 for x in v]); s['totient_chain']=int((ph[:-1]==v[1:]).sum())
    for p in PR:
        a=v[:-1]%p; b=v[1:]%p; ok=a>0
        r=(b[ok]*inv[p][a[ok]])%p
        s['ratio_%d'%p]=int(np.bincount(r).max())
    return s
def ecmax(v,p,off):
    v=np.array(v[off:]); n=len(v)//2; x=v[0:2*n:2]%p; y=v[1:2*n:2]%p
    i,j=np.triu_indices(n,1); dx=(x[i]-x[j])%p; ok=dx>0; i,j,dx=i[ok],j[ok],dx[ok]
    num=((y[i]**2-y[j]**2)-(x[i]**3-x[j]**3))%p
    a=(num*inv[p][dx])%p; b=(y[i]**2-x[i]**3-a*x[i])%p
    key=a*p+b; c=np.bincount(key).max()
    k=int(round((1+(1+8*c)**.5)/2)); return k
def fam(v):
    S={3301,1033,761,1729,729}; return sum(v[i]*256+v[i+1] in S for i in range(len(v)-1))
def rowsums(v):
    return sum(sum(v[i:i+8]) in Pbig for i in range(0,len(v),8))
Pbig={n for n in range(2,2100) if all(n%d for d in range(2,int(n**.5)+1))}
for name,V in (('BASE60',B60),('HEX(control)',HEX)):
    n=len(V); h=n//2
    pr(f'== {name}: {n} values')
    # A membership
    U=rng.integers(0,256,size=(100000,n))
    for k,c in cls.items():
        mask=np.isin(U,list(c)); null=mask.sum(1)
        r=sum(x in c for x in V); rA=sum(x in c for x in V[:h])
        exp=n*sum(1 for x in range(256) if x in c)/256
        pr(f'A {k:13s} {r} (A {rA}, B {r-rA}) expected {exp:.1f}; null >= : {(null>=r).sum()}/100000, <= : {(null<=r).sum()}/100000')
    # B Benford
    bv=benf(V); bn=np.array([benf(u) for u in U[:20000]])
    pr(f'B benford chi2 {bv:.1f}; uniform-byte null median {np.median(bn):.1f}; null <= LP (closer to Benford): {(bn<=bv).sum()}/20000')
    # C sequences
    s0=seqstats(V); sA=seqstats(V[:h]); sB=seqstats(V[h:]); ge={k:0 for k in s0}
    for _ in range(10000):
        w=V[:]; random.shuffle(w); s=seqstats(w)
        for k in s0: ge[k]+=s[k]>=s0[k]
    for k in s0: pr(f'C {k:13s} {s0[k]} (A {sA[k]}, B {sB[k]}) shuffles reaching: {ge[k]}/10000')
    # D elliptic
    for off in (0,1):
        for p in PR:
            r=ecmax(V,p,off); g=0
            for _ in range(200):
                w=V[:]; random.shuffle(w); g+=ecmax(w,p,off)>=r
            pr(f'D ec pairing{off} p={p}: max points on one curve {r}; shuffles reaching {g}/200')
    f=fam(V); pr(f'E 3301-family 16-bit words: {f}; expected {(n-1)*5/65536:.3f}')
    rs=rowsums(V); nr=[rowsums(list(u)) for u in U[:20000]]
    pr(f'F prime row sums: {rs} of {n//8}; null reaching {sum(x>=rs for x in nr)}/20000')
    pr('time',round(time.time()-t0))
open('/mnt/project-files/math-coverage/T402_output.txt','w').write('\n'.join(out)+'\n')
