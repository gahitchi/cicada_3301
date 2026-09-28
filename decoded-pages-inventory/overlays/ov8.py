exec(open('ov7.py').read().split('for excl in')[0])
import math
# z per slot: excess of max count; show slot table of top contributors and robustness via leave-one-page-out z
def z_of(vv,n=300):
    real=agree(vv); null=[]
    for _ in range(n):
        sh={p:(lambda v,o:v[o:]+v[:o])(v,int(rng.integers(len(v)))) for p,v in vv.items()}
        null.append(agree(sh))
    null=np.array(null); return (real-null.mean())/null.std()
print('all z',round(z_of(vals),2))
res=[]
for p in list(vals):
    vv={k:v for k,v in vals.items() if k!=p}; res.append((round(z_of(vv,150),2),p))
res.sort(); print('leave-one-out lowest z',res[:6],'highest',res[-3:])
