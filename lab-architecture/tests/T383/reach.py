# T383b: how many consecutive windows of LP sizes reach LP's lag-12 values (s1-s6 1,783 words 0.103; LP1 739 words 0.161).
import sys,re,numpy as np
sys.argv=[sys.argv[0],sys.argv[1]]
exec(open('/mnt/project-files/lab-architecture/tests/T383/hermetic.py').read().split('for n,t in T.items()')[0])
for n,t in T.items():
    x=np.array([runes(w) for w in words(t)],float); x=x[x>0]; out=[]
    for win,thr in ((1783,0.103),(739,0.161)):
        nw=len(x)//win
        if nw==0: continue
        v=[prof(x[k*win:(k+1)*win])[11] for k in range(nw)]
        out.append(f'{win}-word windows {nw}: lag12 max {max(v):.3f}, reaching {thr}: {sum(a>=thr for a in v)}')
    print(n,'|','; '.join(out))
