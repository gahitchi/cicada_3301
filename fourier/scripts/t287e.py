import sys; sys.path.insert(0,'/mnt/project-files/fourier/scripts')
src=open('/mnt/project-files/fourier/scripts/t287c.py').read()
# drop table lines (any digit or latin cell) before building grids
src=src.replace("cg={p:page_grid2(p) for p in PAGES}","cg={p:[r for r in page_grid2(p) if not any(x[3] in ('digit','latin') for x in r)] for p in PAGES}")
src=src.replace("t287_separators.json","t287_separators_notables.json")
exec(src)
# word-length sequence, whole book reading order, vs whole-book word shuffles
import pandas as pd
w=pd.read_csv('/mnt/project-files/atomic/words.csv'); w=w[(w.page_start>=15)&(w.page_end<=70)]
L=w.length.values.astype(float)
def wl(x,h):
    x=x-x.mean(); P=np.abs(np.fft.rfft(x))**2; return P
for h,(a,b) in {'all':(15,70),'A':(15,42),'B':(43,70)}.items():
    x=w[(w.page_start>=a)&(w.page_end<=b)].length.values.astype(float)
    real=np.array([np.corrcoef(x[:-k],x[k:])[0,1] for k in range(1,61)])
    nl=np.array([[np.corrcoef(y[:-k],y[k:])[0,1] for k in range(1,61)] for y in [rng.permutation(x) for _ in range(200)]])
    hi=(nl>=real).sum(0); lo=(nl<=real).sum(0)
    print('word lengths',h,len(x),'words; lags outside all 200 shuffles:',[k+1 for k in range(60) if hi[k]==0 or lo[k]==0])
