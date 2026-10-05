# T379: leave-one-page-out lag-12 word-length product in LP1 plaintext; what text the carrying pages hold.
import csv,collections,numpy as np
A='/mnt/project-files/atomic/'
L=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune' and (int(r['img'])<=16 or int(r['img'])>=73) and r['plain_value']!='']
V=collections.OrderedDict()
for r in L:
    k=(r['segment'],r['word_gid'])
    if k not in V: V[k]=[0,int(r['img']),r['segment'],'']
    V[k][0]+=1; V[k][3]+=r['plain_latin']
v=list(V.values())
def lag12(rows):
    x=np.array([w[0] for w in rows],float); z=(x-x.mean())/x.std(); return np.mean(z[:-12]*z[12:])
print('all',len(v),'words lag12 %.3f'%lag12(v))
for p in sorted(set(w[1] for w in v)):
    rest=[w for w in v if w[1]!=p]; pg=[w for w in v if w[1]==p]
    print(f"drop img {p:2d} (seg {pg[0][2]}, {len(pg):3d} words): lag12 {lag12(rest):.3f} | {' '.join(w[3] for w in pg)[:110]}")
# contributions per page (sum of z products for pairs starting on that page)
x=np.array([w[0] for w in v],float); z=(x-x.mean())/x.std(); c=collections.Counter()
for i in range(len(v)-12): c[v[i][1]]+=z[i]*z[i+12]
print('sum of lag-12 products by page:',{k:round(s,1) for k,s in sorted(c.items())})
def prof(rows):
    x=np.array([w[0] for w in rows],float); z=(x-x.mean())/x.std(); return np.array([np.mean(z[:-L]*z[L:]) for L in range(1,41)])
for nm,drop in (('drop 9+10',{9,10}),('drop 9,10,1,8',{1,8,9,10}),('drop list-like 5,10,13,16',{5,10,13,16})):
    p=prof([w for w in v if w[1] not in drop]); print(nm,'lag12 %.3f top lag %d (%.3f)'%(p[11],p.argmax()+1,p.max()))
