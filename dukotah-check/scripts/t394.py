import csv, numpy as np
idx=np.array([0,158,408,796,1233,1457,1783,2161,2830]); ph=idx%12
print('phases',list(ph))
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['kind']=='rune'][:12956]
w=-1;cur=None;cl=None;ss=[]
for r in R:
    if r['word_gid']!=cur:
        w+=1; cur=r['word_gid']
        if r['clause_gid']!=cl: ss.append(w); cl=r['clause_gid']
ss=np.array(ss); print('sentence starts',len(ss))
rng=np.random.default_rng(394); N=100000
def stats(p): c=np.bincount(p,minlength=12); return c.max(), (c>0).sum()
for tag,sel in [('all 9',slice(None)),('A s1-s6',slice(0,6)),('B s7-s9',slice(6,9))]:
    p=ph[sel]; k=len(p); M,D=stats(p)
    u=np.array([stats(rng.integers(0,12,k)) for _ in range(N)])
    s=np.array([stats(rng.choice(ss,k,replace=False)%12) for _ in range(N)])
    print(f"{tag}: M={M} D={D} | uniform: M reach {(u[:,0]>=M).sum()}, D reach {(u[:,1]>=D).sum()} | sentence starts: M reach {(s[:,0]>=M).sum()}, D reach {(s[:,1]>=D).sum()} (of {N})")
