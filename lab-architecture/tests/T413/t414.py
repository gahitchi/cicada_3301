# T414 s5 mirror vs chance: column-shuffled tables, family = the two named pairings tried (T370 s5/s6 line, T372 s5-centred)
import sys, numpy as np
sys.argv=['x']; import os; os.chdir('/mnt/project-files/lab-architecture/tests')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('T370/pairing.py').read().split("mirror=[")[0])
allm=[m for o in range(1,10) for m in matchings([x for x in range(1,10) if x!=o])]
strict=[2,3,4,5,6,8,10,1]
S5=[(1,9),(2,8),(3,7),(4,6)]; S56=[(4,7),(3,8),(2,9),(5,6)]
def ranks(C):
    ag=lambda a,b:sum(C[a][i]==C[b][i] for i in strict)
    sc=np.array([sum(ag(*p) for p in m) for m in allm])
    out=[]
    for mm in (S5,S56):
        v=sum(ag(*p) for p in mm); out.append(int((sc>v).sum()))   # pairings strictly better
    return out
real=ranks(C); print('real: pairings strictly better than s5 mirror',real[0],', than s5/s6 line',real[1],'of',len(allm))
rng=np.random.default_rng(414); hit=0; hit5=0; n=1000
cols=list(zip(*[C[s] for s in range(1,10)]))
for _ in range(n):
    sh=[list(rng.permutation(np.array(c,dtype=object))) for c in cols]
    D={s:tuple(sh[j][s-1] for j in range(len(cols))) for s in range(1,10)}
    r=ranks(D); hit+= min(r)<=real[0]; hit5+= r[0]<=real[0]
print(f'shuffled tables where the s5 mirror does as well: {hit5}/{n}; where either named pairing does: {hit}/{n}')
