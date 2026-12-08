import random, math
from mpmath import li, mp, riemannr
mp.dps=20
N=200000
sieve=bytearray([1])*(N+1); sieve[0]=sieve[1]=0
for i in range(2,int(N**.5)+1):
    if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
primes=[i for i in range(N+1) if sieve[i]]
pic=[0]*(N+1); c=0
for i in range(N+1): c+=sieve[i]; pic[i]=c
mu=[1]*(N+1); 
for p in primes:
    for k in range(p,N+1,p): mu[k]*=-1
    for k in range(p*p,N+1,p*p): mu[k]=0
mu[0]=0
Mert=[0]*(N+1); s=0
for i in range(1,N+1): s+=mu[i]; Mert[i]=s
lam=[0.0]*(N+1)
for p in primes:
    q=p
    while q<=N: lam[q]=math.log(p); q*=p
psi=[0.0]*(N+1); th=[0.0]*(N+1); a=b=0.0
for i in range(1,N+1):
    a+=lam[i]; psi[i]=a
    if sieve[i]: b+=math.log(i)
    th[i]=b
def F(a):
    L=float(li(a)); R=float(riemannr(a))
    return {'pi':pic[a],'li':round(L),'R':round(R),'pi-li':round(pic[a]-L),'pi-R':round(pic[a]-R),
            'psi':round(psi[a]),'theta':round(th[a]),'mu':mu[a],'M':Mert[a]}
fib=[0,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987]
img32=[abs(3301-primes[f]) for f in fib]   # p(F+1), 1-indexed -> primes[F]
sq1033=[272,138,341,131,151,366,199,130,320,18,226,245,91,245,226,18,320,130,199,366,151,131,341,138,272]
sq3301=[434,1311,312,278,966,204,812,934,280,1071,626,620,809,620,626,1071,280,934,812,204,966,278,312,1311,434]
sect=[729,1145,1729,1903,1021,1433,1680,3008,308]
S=sect+[12956,2896,604,168,3301,1033,464,541,19]+img32+sq1033+sq3301
Z=[14,21,25,30,32,37,40,43,48,49]
cache={}
def hits(S,verbose=False):
    Sset=set(S); h=[]
    for a in set(S):
        if a<2: continue
        if a not in cache: cache[a]=F(a)
        for k,v in cache[a].items():
            if abs(v)>=10 and abs(v) in Sset and abs(v)!=a: h.append((a,k,v))
            if abs(v) in Z: h.append((a,k,v,'zero'))
        if a in Z: h.append((a,'is_zero_floor'))
    return h
real=hits(S)
print('img32',img32)
print('REAL hits',len(real)); [print(' ',x) for x in sorted(real)]
random.seed(1); nulls=[]
for t in range(2000):
    S2=[random.randint(max(2,int(x*0.8)),max(3,int(x*1.2))) for x in S]
    nulls.append(len(hits(S2)))
nulls.sort(); print('null median',nulls[1000],'range',nulls[0],nulls[-1],'>=real',sum(n>=len(real) for n in nulls),'of 2000')
cs=0
for x in sect:
    cs+=x; print('section',x,'run',cs,'pi',pic[cs],'M',Mert[cs],'pi(sec)',pic[x],'M(sec)',Mert[x])
print('total 12956: pi',pic[12956],'M',Mert[12956]); print('3301',F(3301)); print('1033',F(1033))
