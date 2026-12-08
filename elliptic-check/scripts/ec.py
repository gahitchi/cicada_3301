import cypari2, itertools, collections, time
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
t0=time.time()
P=lambda k:int(pari.prime(k))
fib=[0,1]
while len(fib)<16: fib.append(fib[-1]+fib[-2])
fib.append(987)
grid=sorted(set(abs(3301-P(f+1)) for f in fib))
frame=[729,1145,1729,1903,1021,1433,1680,3008,308]
S=sorted(set([3301,1033,29]+grid+frame))
print("grid",grid); print("S",len(S),S)
def ctrl(N,k=10):  # neighbours of the same kind: primes->nearest primes, else nearest integers
    isp=bool(pari.isprime(N)); out=[]; d=1
    while len(out)<2*k:
        for M in (N-d,N+d):
            if M>3 and M not in S and (bool(pari.isprime(M))==isp) and len(out)<2*k: out.append(M)
        d+=1
    return out
# A: conductors and |disc| of small curves over Q
cond=collections.Counter(); disc=collections.Counter(); curves=0
R=range(-2,3)
for a in itertools.product(R,repeat=5):
    try: e=pari.ellinit(list(a))
    except Exception: continue
    if e.length()==0 or e[11]==0: continue
    curves+=1
    cond[int(pari.ellglobalred(e)[0])]+=1; disc[abs(int(e[11]))]+=1
B=60
for a in range(-B,B+1):
  for b in range(-B,B+1):
    if 4*a**3+27*b*b==0: continue
    e=pari.ellinit([a,b]); curves+=1
    cond[int(pari.ellglobalred(e)[0])]+=1; disc[abs(4*a**3+27*b*b)]+=1
print("A curves",curves,"time",round(time.time()-t0))
def row(name,C):
    hits={N:C[N] for N in S if C[N]}
    tot=sum(C[N] for N in S)
    ct=[sum(C[M] for M in [ctrl(N)[i] for N in S]) for i in range(20)]
    print(name,"LP total",tot,"hits",hits,"| 20 neighbour sets:",sorted(ct))
row("conductor",cond); row("|4a^3+27b^2| or |disc|",disc)
# B: group orders over F_p, p in {29,1033,3301}, |a|,|b|<=10, vs 10 primes each side
def orders(p,K=10):
    c=collections.Counter()
    for a in range(-K,K+1):
      for b in range(-K,K+1):
        if (4*a**3+27*b*b)%p==0: continue
        c[int(pari.ellcard(pari.ellinit([a,b],p)))]+=1
    return c
for p in (29,1033,3301):
    c=orders(p); hit={N:c[N] for N in S if c[N]}
    pr=[int(x) for x in pari.primes(600) if int(x)>=5 and int(x)!=p]
    neigh=sorted(pr,key=lambda q:abs(q-p))[:20]
    nh=sorted(sum(v for N,v in orders(q).items() if N in S) for q in neigh)
    print(f"B p={p}: curves with #E in LP set: {sum(hit.values())} {hit} | same box, 20 neighbour primes: {nh}")
# C: reverse - for each N in S, small curves (|a|,|b|<=5) over any prime q in Hasse window with #E=N, vs neighbours
def rev(N,K=5):
    n=0; lo=int((N**.5-1)**2); hi=int((N**.5+1)**2)+1
    q=int(pari.nextprime(max(lo,3)))
    while q<=hi:
        for a in range(-K,K+1):
          for b in range(-K,K+1):
            if (4*a**3+27*b*b)%q==0: continue
            if int(pari.ellcard(pari.ellinit([a,b],q)))==N: n+=1
        q=int(pari.nextprime(q+1))
    return n
for N in S:
    r=rev(N); cs=sorted(rev(M) for M in ctrl(N,5))
    print(f"C N={N}: {r} | 10 neighbours {cs}")
# D: j-invariant / special: 1728+1
print("D 1729-1728 =",1729-1728, "; 1729 = 1^3+12^3 = 9^3+10^3")
for N in (3301,1033):
    print(N,"mod 12",N%12,"mod 3",N%3,"mod 4",N%4, "x^3+y^3 reps", [(x,y) for x in range(-20,20) for y in range(x,20) if x**3+y**3==N])
print("time",round(time.time()-t0))
