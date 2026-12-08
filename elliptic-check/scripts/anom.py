import cypari2; pari=cypari2.Pari()
def anom(p,K=10):
    n=0
    for a in range(-K,K+1):
      for b in range(-K,K+1):
        if (4*a**3+27*b*b)%p==0: continue
        if int(pari.ellcard(pari.ellinit([a,b],p)))==p: n+=1
    return n
pr=[int(x) for x in pari.primes(600) if int(x)>=5]
for p in (29,1033,3301):
    ne=sorted([q for q in pr if q!=p],key=lambda q:abs(q-p))[:20]
    print(p,anom(p),"| 20 neighbour primes:",sorted(anom(q) for q in ne))
