import sys, numpy as np, time
sys.path.insert(0,'/mnt/project-files/lab-architecture'); sys.path.insert(0,'/mnt/project-files/lab-architecture/tests/T239')
exec(open('/mnt/project-files/lab-architecture/tests/T239/smoke.py').read().split('betas=eval')[0])
from cyc import fit_cv
for kind,s in (('plant',729),('plant',730),('null',1),('null',2),('null',3)):
    rng=np.random.default_rng(s); c=enc(rng,729 if kind=='plant' else None); t=time.time()
    ph,p=fit_cv(c,729,PU,rng,restarts=1); m=warmth.meter(ph); m2=warmth.meter(p)
    print(kind,'heldout f',round(m['f'],3),'llr',round(m['llr'],1),'| fit-part llr',round(m2['llr'],1),round(time.time()-t),flush=True)
