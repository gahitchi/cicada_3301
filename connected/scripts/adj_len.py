"""Follow-up of the screen's one non-trivial standout: neighbouring LP2 words share length more often than a book-wide shuffle allows?
Unit: consecutive non-red words in reading order (bench loader = word_gid). Null: LP2's own lengths shuffled across the half, 20,000x."""
import sys,numpy as np,json
sys.path.insert(0,'/mnt/project-files/lab-architecture')
from bench.data import lp2
L=lp2(); wl=L.word_lens; ws=L.word_start
img=L.page_no[ws]+17; red=L.red[ws]
rng=np.random.default_rng(1033); out={}
for h,m in (('H1',img<=44),('H2',img>=45),('all',img>0)):
    x=wl[m&~red]
    def stats(v): return np.mean(v[1:]==v[:-1]), np.mean((v[1:]<=3)&(v[:-1]<=3)), np.corrcoef(v[1:],v[:-1])[0,1]
    obs=stats(x); null=np.array([stats(rng.permutation(x)) for _ in range(20000)])
    z=(np.array(obs)-null.mean(0))/null.std(0); p=[(np.sum(null[:,i]>=obs[i])+1)/20001 for i in range(3)]
    out[h]=dict(n=int(len(x)),same=obs[0],null_same=null[:,0].mean(),both_short=obs[1],null_both_short=null[:,1].mean(),r=obs[2],z=z.tolist(),P=p)
    print(h,len(x),'same-length %.4f (null %.4f) both<=3 %.4f (null %.4f) lag1 r %.3f; z'%(obs[0],null[:,0].mean(),obs[1],null[:,1].mean(),obs[2]),np.round(z,2),'P',np.round(p,4))
json.dump(out,open('/mnt/project-files/connected/results_adjlen.json','w'),indent=1,default=float)
