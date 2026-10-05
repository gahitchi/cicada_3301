import sys, numpy as np, time, os
sys.path.insert(0,'/mnt/project-files/lab-architecture'); sys.path.insert(0,'/mnt/project-files/lab-architecture/tests/T239')
from bench import lm, warmth
from cyc import fit, fit_staged
_f=np.bincount(lm.heldout_text(300000,np.random.default_rng(1)),minlength=29)+1.0; PU=_f/_f.sum()
N=12956
def enc(rng,P=None):
    p=np.array(lm.heldout_text(N+5,rng))[:N]; K=rng.integers(0,29,P) if P else None; out=np.zeros(N,np.int64); last=-1; j=0
    for i,x in enumerate(p):
        while True:
            k=K[j%P] if P else rng.integers(0,29); y=int((x+k)%29); j+=1
            if y!=last or rng.random()>0.8: break
        out[i]=y; last=y
    return out
betas=eval(os.environ.get('BETAS','None'))
for kind,s in (('plant',729),('null',1),('null',2)):
    rng=np.random.default_rng(s); c=enc(rng,729 if kind=='plant' else None); t=time.time()
    ll,p,_=fit_staged(c,729,PU,rng,restarts=1); m=warmth.meter(p); print(kind,round(ll),round(m['f'],3),round(m['llr'],1),round(time.time()-t),flush=True)
