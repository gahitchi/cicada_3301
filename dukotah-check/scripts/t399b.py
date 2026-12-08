exec(open('/mnt/project-files/dukotah-check/scripts/t399.py').read().split("named=list")[0])
names=[n for n in names if not n.startswith('S3')]
free=np.arange(1000,N-1000+1,25)
def all_D(rot=None):
    return np.array([D_at(sig[nm][0], np.roll(sig[nm][1],rot[j]) if rot is not None else sig[nm][1], free) for j,nm in enumerate(names)])
Df=all_D(); J=Df.sum(0); M=Df.min(0)
print('post-hoc S1+S2+S4: max J',round(J.max(),2),'at img',img[free[np.argmax(J)]],'; max min-D',round(M.max(),2),'at img',img[free[np.argmax(M)]])
rng=np.random.default_rng(1); nJ=[];nM=[]
for _ in range(2000):
    d=all_D([rng.integers(len(sig[nm][1])) for nm in names]); nJ.append(d.sum(0).max()); nM.append(d.min(0).max())
print('reach J',(np.array(nJ)>=J.max()).sum(),'min-D',(np.array(nM)>=M.max()).sum(),'of 2000')
