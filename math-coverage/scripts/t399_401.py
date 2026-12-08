import csv,random,math
from math import comb
random.seed(3301)
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['kind']=='rune' and r['solved']=='False']
N=len(R); v=[r['ch'] for r in R]; img=[int(r['img']) for r in R]
ps={}
for i,r in enumerate(R): ps.setdefault(img[i],i)
M=20000
sieve=[True]*(M+1); sieve[0]=sieve[1]=False
for i in range(2,int(M**.5)+1):
    if sieve[i]:
        for j in range(i*i,M+1,i): sieve[j]=False
P={i for i in range(M+1) if sieve[i]}
phi=(1+5**.5)/2
cls={
 'prime':P,
 'primepow':{p**k for p in P if p<150 for k in range(2,15) if p**k<=M},
 'square':{i*i for i in range(150)},
 'cube':{i**3 for i in range(30)},
 'triangular':{i*(i+1)//2 for i in range(200)},
 'fibonacci':set(), 'lucas':set(),
 'mersenne':{2**k-1 for k in range(1,15)},
 'perfect':{6,28,496,8128},
 'palindrome':{i for i in range(M) if str(i)==str(i)[::-1]},
 'emirp':{p for p in P if str(p)[::-1]!=str(p) and int(str(p)[::-1]) in P},
 'beatty_lo':{math.floor(n*phi) for n in range(1,M)},
 'beatty_hi':{math.floor(n*phi*phi) for n in range(1,M)},
 'mult12':set(range(0,M,12)),
}
a,b=0,1
while a<M: cls['fibonacci'].add(a); a,b=b,a+b
a,b=2,1
while a<M: cls['lucas'].add(a); a,b=b,a+b
F={729,761,1033,1729,3301}
out=[]
def pr(*x):
    s=' '.join(str(y) for y in x); print(s); out.append(s)
# T399
opens=[17,20,25,32,40,44,50,57,71]
st=[ps[i] for i in opens]+[N]
runs=[st[i+1]-st[i] for i in range(9)]
pr('T399 runs',runs)
union=set().union(*[c for k,c in cls.items() if k!='mult12'])|F
union_nb=set().union(*[c for k,c in cls.items() if k not in ('mult12','beatty_lo','beatty_hi')])
cl399={k:c for k,c in cls.items() if k!='mult12'}; cl399['cicadaF']=F; cl399['UNION']=union; cl399['UNION_noBeatty_noF']=union_nb
cand=sorted(i for k,i in ps.items() if k!=17)
real={k:sum(r in c for r in runs) for k,c in cl399.items()}
hits={k:[r for r in runs if r in c] for k,c in cl399.items()}
ge={k:0 for k in cl399}
T=200000
for _ in range(T):
    s=[0]+sorted(random.sample(cand,8))+[N]
    rr=[s[i+1]-s[i] for i in range(9)]
    for k,c in cl399.items():
        if sum(x in c for x in rr)>=real[k]: ge[k]+=1
for k in cl399: pr(f'  {k:11s} LP2 {real[k]} {hits[k]}  null reaching it {ge[k]}/{T}')
# T400
D=[i for i in range(N-1) if v[i]==v[i+1]]
Dw=[i for i in D if R[i]['word_gid']==R[i+1]['word_gid']]
pr('T400 doublets',len(D),'in-word',len(Dw))
pc=['prime','triangular','square','beatty_lo','beatty_hi','mult12']
HA=6761
for name,S in (('all',D),('inword',Dw)):
    for off in (0,1):
        for k in pc:
            c=cls[k]; pos=[x+off for x in S]
            r=sum(x in c for x in pos); rA=sum(x in c for x in pos if x-off<HA); rB=r-rA
            g=0
            for _ in range(10000):
                s=random.randrange(N)
                if sum(((x+s)%N)+off in c for x in S)>=r: g+=1
            pr(f'  {name:6s} off{off} {k:10s} LP2 {r} (A {rA}, B {rB}) null reaching {g}/10000')
    gaps=[S[i+1]-S[i] for i in range(len(S)-1)]
    for k in ('prime','fibonacci','triangular'):
        c=cls[k]; r=sum(x in c for x in gaps)
        rA=sum(gaps[i] in c for i in range(len(gaps)) if S[i+1]<HA)
        g=0
        for _ in range(10000):
            s=sorted(random.sample(range(N-1),len(S)))
            if sum((s[i+1]-s[i]) in c for i in range(len(s)-1))>=r: g+=1
        pr(f'  {name:6s} gaps {k:10s} LP2 {r} (A {rA}, B {r-rA}) null reaching {g}/10000')
# T401
pages=sorted(ps)  # imgs with runes
lp2idx={im:j for j,im in enumerate(pages)}
for nm,f in (('img',lambda x:x),('user n-17',lambda x:x-17),('lp2 index',lambda x:lp2idx[x])):
    for k in ('prime','fibonacci','triangular','square'):
        c=cls[k]; pool=[f(x) for x in pages if x!=17]; K=sum(x in c for x in pool)
        r=sum(f(x) in c for x in opens[1:])
        tail=sum(comb(K,j)*comb(len(pool)-K,8-j) for j in range(r,9))/comb(len(pool),8)
        pr(f'T401 {nm:9s} {k:10s} LP2 {r}/8  pool {K}/{len(pool)}  exact chance of >= {r}: {round(tail*1e6)} in 1,000,000  hits {[f(x) for x in opens[1:] if f(x) in c]}')
open('/mnt/project-files/math-coverage/T399_401_output.txt','w').write('\n'.join(out)+'\n')
