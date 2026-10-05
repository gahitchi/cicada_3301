exec(open('T373/deal.py').read().split("def pile")[0])
seg=[k[0] for k in W]
for s in sorted(set(seg),key=int):
    x=x0[[i for i,t in enumerate(seg) if t==s]]
    if len(x)<40: continue
    p=prof(x); sh=[prof(rng.permutation(x))[11] for _ in range(300)]
    print('seg',s,len(x),'lag12',round(p[11],3),'rank among lags 1-40',int((p>p[11]).sum())+1,'shuffles >= at lag 12',sum(v>=p[11] for v in sh),'/300')
