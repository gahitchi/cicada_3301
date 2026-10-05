# T374: does a fixed reordering inside each p-word block turn LP1 plaintext into LP2's s1-s6 profile (lag 1 ~0, lag 12 kept, no 24/36)? LP1 plaintext stand-in (assumption).
exec(open('T373/deal.py').read().split("def pile")[0])
def fixed(x,p,perm):
    out=[]
    for i in range(0,len(x),p):
        b=x[i:i+p]; out.extend(b[perm[:len(b)]] if len(b)==p else b)
    return np.array(out)
def perblock(x,p):
    out=[]
    for i in range(0,len(x),p): out.extend(rng.permutation(x[i:i+p]))
    return np.array(out)
def summ(ps,nm):
    P=np.array(ps); print(f"{nm:28s} lag1 med {np.median(P[:,0]):.3f}  lag12 med {np.median(P[:,11]):.3f}  lag24 {np.median(P[:,23]):.3f}  lag36 {np.median(P[:,35]):.3f}  lag12 is top lag in {int((P.argmax(1)==11).sum())}/{len(P)}")
print('LP1 plaintext as is: lag1 %.3f lag12 %.3f'%(p0[0],p0[11]))
for p in (10,11,12,13,24):
    summ([prof(fixed(x0,p,rng.permutation(p))) for _ in range(100)],f'fixed order, block {p}')
    summ([prof(perblock(x0,p)) for _ in range(100)],f'new order each block {p}')
summ([prof(rng.permutation(x0)) for _ in range(100)],'full shuffle')
