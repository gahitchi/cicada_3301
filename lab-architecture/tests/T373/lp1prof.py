exec(open('T373/deal.py').read().split("def pile")[0])
print('LP1 plaintext profile lags 1-40:',' '.join(f"{L}:{p0[L-1]:.3f}" for L in range(1,41)))
print('shuffles reaching lag-12 value at lag 12:',sum(prof(rng.permutation(x0))[11]>=p0[11] for _ in range(200)),'of 200')
# by LP1 segment: which part carries it
seg=[k[0] for k in W]
for s in sorted(set(seg),key=int):
    x=x0[[i for i,t in enumerate(seg) if t==s]]
    if len(x)>40: p=prof(x); print(' seg',s,'words',len(x),'lag12',round(p[11],3),'top',int(p.argmax())+1,round(p.max(),3))
