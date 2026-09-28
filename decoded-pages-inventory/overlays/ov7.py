import csv,numpy as np,collections
U=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['solved']!='True']
rng=np.random.default_rng(29)
pages=collections.OrderedDict()
for r in sorted(U,key=lambda r:int(r['rune_gid'])): pages.setdefault(r['page'],[]).append(r)
slots={p:[(int(r['line']),int(r['col'])) for r in L] for p,L in pages.items()}
vals={p:[int(r['value']) for r in L] for p,L in pages.items()}
def agree(vv,excl=False):
    g=collections.defaultdict(list)
    for p in vv:
        for (l,c),v in zip(slots[p],vv[p]):
            if excl and (l==0 or c<=1): continue
            g[(l,c)].append(v)
    return sum(max(collections.Counter(x).values()) for x in g.values() if len(x)>=10)
for excl in (False,True):
    real=agree(vals,excl); null=[]
    for _ in range(1000):
        sh={}
        for p,v in vals.items():
            o=int(rng.integers(len(v))); sh[p]=v[o:]+v[:o]
        null.append(agree(sh,excl))
    null=np.array(null); print('real layout, circular null, exclude first line/cols=%s: real %d null %.1f±%.1f p %.4f'%(excl,real,null.mean(),null.std(),(1+(null>=real).sum())/1001))
# pairwise: which page pairs agree most at same slot?
P=list(pages); M=np.zeros((len(P),len(P)))
for i,a in enumerate(P):
    da=dict(zip(slots[a],vals[a]))
    for j,b in enumerate(P):
        if j<=i: continue
        db=dict(zip(slots[b],vals[b])); common=[k for k in da if k in db]
        M[i,j]=sum(da[k]==db[k] for k in common)/max(len(common),1)*29
top=np.dstack(np.unravel_index(np.argsort(-M.ravel())[:8],M.shape))[0]
for i,j in top: print('pages',P[i],P[j],'same-slot match ratio vs chance',round(M[i,j],2))
for a,b in [('21','66'),('30','70')]:
    da=dict(zip(slots[a],vals[a])); db=dict(zip(slots[b],vals[b])); common=sorted(k for k in da if k in db)
    same=[k for k in common if da[k]==db[k]]; print(a,b,'common slots',len(common),'matches',len(same),same[:20])
    print(len(vals[a]),len(vals[b]))
