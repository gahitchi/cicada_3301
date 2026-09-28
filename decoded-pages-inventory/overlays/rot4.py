import csv,numpy as np,collections
U=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['solved']!='True' and r['x']]
rng=np.random.default_rng(7)
pages=collections.OrderedDict()
for r in sorted(U,key=lambda r:int(r['rune_gid'])): pages.setdefault(r['page'],[]).append(r)
tot=N=0; nulls=np.zeros(300)
for p,L in pages.items():
    P=np.array([[float(r['x'])+20,float(r['y'])-30] for r in L]); V=np.array([int(r['value']) for r in L])
    c=(P.min(0)+P.max(0))/2; Q=2*c-P
    D=np.abs(P[None,:,:]-Q[:,None,:]).sum(-1); j=D.argmin(1); ok=D[np.arange(len(P)),j]<45
    tot+=(V[ok]==V[j[ok]]).sum(); N+=ok.sum()
    for k in range(300):
        W=np.roll(V,int(rng.integers(len(V)))); nulls[k]+=(W[ok]==W[j[ok]]).sum()
print(f'rot180 about text-block centre: {tot} same of {N} pairs; null {nulls.mean():.1f}±{nulls.std():.1f}; p {(1+(nulls>=tot).sum())/301:.3f}')
