# T375: can a planted fixed 12-block reorder be recovered (phase + order) from word lengths alone? LP1 plaintext stand-in (739 words; LP2 s1-s6 has 1,783, so this is a smaller test).
exec(open('T373/deal.py').read().split("def pile")[0])
import itertools
P=12
def table(z,a):
    # T[i][j]: mean z_i*z_j for positions i,j in the same block (i!=j); X[i][j]: i in block b, j in block b+1
    nb=(len(z)-a)//P; B=z[a:a+nb*P].reshape(nb,P)
    T=(B.T@B)/nb; X=(B[:-1].T@B[1:])/(nb-1)
    return T,X
def bestpath(T,X):
    # path over 12 positions; score = sum over consecutive steps of same-block cell (sign -: orig lag 1 negative) + closing cross-block cell
    INF=1e9; n=P; dp={}
    best=(INF,None)
    for s in range(n):
        dp=[[INF]*n for _ in range(1<<n)]; par=[[None]*n for _ in range(1<<n)]
        dp[1<<s][s]=0
        for m in range(1<<n):
            if not m>>s&1: continue
            for e in range(n):
                v=dp[m][e]
                if v>=INF: continue
                for f in range(n):
                    if m>>f&1: continue
                    w=v+T[e][f]
                    if w<dp[m|1<<f][f]: dp[m|1<<f][f]=w; par[m|1<<f][f]=e
        full=(1<<n)-1
        for e in range(n):
            w=dp[full][e]+X[e][s]
            if w<best[0]:
                path=[e];m=full;cur=e
                while par[m][cur] is not None: p=par[m][cur]; m^=1<<cur; cur=p; path.append(cur)
                best=(w,path[::-1])
    return best
def plant(x,a,perm):
    y=x.copy(); nb=(len(x)-a)//P
    for b in range(nb):
        blk=x[a+b*P:a+(b+1)*P]; y[a+b*P:a+(b+1)*P]=blk[np.argsort(perm)]  # orig position c goes to output perm[c]
    return y
z0=(x0-x0.mean())/x0.std()
res=[]
for t in range(6):
    perm=rng.permutation(P); a=int(rng.integers(P)); y=plant(z0,a,perm)
    sc=[]
    for ph in range(P):
        T,X=table(y,ph); sc.append(bestpath(T,X)[0])
    ph=int(np.argmin(sc)); w,path=bestpath(*table(y,a))
    true=[int(perm[c]) for c in range(P)]  # output positions in original order
    tadj={(true[c],true[c+1]) for c in range(P-1)}
    got=sum((path[k],path[k+1]) in tadj or (path[k+1],path[k]) in tadj for k in range(P-1))
    rk=sorted(sc).index(sc[a])+1
    res.append((a,ph,rk,got)); print(f'trial {t}: true phase {a}, best phase {ph}, true phase rank {rk}/12, correct adjacencies at true phase {got}/11')
