exec(open('T373/deal.py').read().split("def pile")[0])
sh=np.array([prof(rng.permutation(x0))[0] for _ in range(500)]); print('LP1 lag1',round(p0[0],3),'shuffles <=',(sh<=p0[0]).sum(),'/500')
seg=[k[0] for k in W]
for s in ('1','3','4','5'):
    x=x0[[i for i,t in enumerate(seg) if t==s]]; print(' seg',s,'lag1',round(prof(x)[0],3))
import csv as c2
for nm,lo,hi in (('LP2 s1-s6',17,49),('LP2 s7-s9',50,72)):
    R2=[r for r in c2.DictReader(open(A+'runes.csv')) if lo<=int(r['img'])<=hi and r['kind']=='rune']; W2=collections.OrderedDict()
    for r in R2: W2[r['word_gid']]=W2.get(r['word_gid'],0)+1
    y=np.array(list(W2.values()),float); p=prof(y); s2=np.array([prof(rng.permutation(y))[0] for _ in range(300)])
    print(nm,'lag1',round(p[0],3),'shuffles <=',(s2<=p[0]).sum(),'/300; lag12',round(p[11],3))
