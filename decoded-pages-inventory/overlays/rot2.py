import csv,numpy as np,collections
U=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['solved']!='True' and r['x']]
rng=np.random.default_rng(180)
pages=collections.OrderedDict()
for r in sorted(U,key=lambda r:int(r['rune_gid'])): pages.setdefault(r['page'],[]).append(r)
# pixel positions; rotate about page centre (1200,1800) by 180 or mirror; match rune whose box centre within 25 px
def pos(L): return np.array([[float(r['x'])+20,float(r['y'])-30] for r in L])
def selfmatch(P,V,mode):
    if mode=='rot180': Q=np.c_[2400-P[:,0],3600-P[:,1]]
    elif mode=='mirrorLR': Q=np.c_[2400-P[:,0],P[:,1]]
    else: Q=np.c_[P[:,0],3600-P[:,1]]
    hits=0;n=0
    for q,v in zip(Q,V):
        d=np.abs(P-q).sum(1); j=d.argmin()
        if d[j]<45: n+=1; hits+= V[j]==v
    return hits,n
for mode in ['rot180','mirrorLR','mirrorTB']:
    tot=0;N=0; nulls=np.zeros(300)
    for p,L in pages.items():
        P=pos(L); V=np.array([int(r['value']) for r in L])
        h,n=selfmatch(P,V,mode); tot+=h; N+=n
        for k in range(300):
            o=int(rng.integers(len(V))); nulls[k]+=selfmatch(P,np.roll(V,o),mode)[0]
    print(f'{mode}: same rune at the {mode} position within page: {tot} of {N} pairs; null {nulls.mean():.1f}±{nulls.std():.1f}; p {(1+(nulls>=tot).sum())/301:.3f}')
