# T315b: trace spirals from their inner skeleton endpoint; fit Archimedean r=a+b*t and log r=a*exp(b*t) with free centre
import numpy as np, glob, re
from PIL import Image
from scipy import ndimage as nd, optimize as op
from skimage.morphology import skeletonize
C='/mnt/project-files/image-key/crops/'
def trace(sk,start,maxn=900):
    path=[start]; seen={start}; p=start
    for _ in range(maxn):
        nb=[(p[0]+dy,p[1]+dx) for dy in (-1,0,1) for dx in (-1,0,1) if (dy or dx)]
        nb=[q for q in nb if 0<=q[0]<sk.shape[0] and 0<=q[1]<sk.shape[1] and sk[q] and q not in seen]
        if not nb: break
        p=nb[0]; seen.add(p); path.append(p)
    return np.array(path,float)
def fit(P,kind):
    def res(par):
        cx,cy,a,b=par; t=np.unwrap(np.arctan2(P[:,0]-cy,P[:,1]-cx)); t=np.abs(t-t[0]); r=np.hypot(P[:,0]-cy,P[:,1]-cx)
        return r-((a+b*t) if kind=='arch' else a*np.exp(b*t))
    c0=P[:5].mean(0); best=None
    for dy in (-15,0,15):
        for dx in (-15,0,15):
            s=op.least_squares(res,[c0[1]+dx,c0[0]+dy,5.0,(8.0 if kind=='arch' else 0.2)],max_nfev=4000)
            if best is None or s.cost<best.cost: best=s
    t=np.unwrap(np.arctan2(P[:,0]-best.x[1],P[:,1]-best.x[0])); return best.x,np.sqrt((best.fun**2).mean()),abs(t[-1]-t[0])/(2*np.pi)
rng=np.random.default_rng(3152)
for f in ['i20_y0690_x0267','i20_y1565_x0178','i57_y0794_x0022','i58_y0794_x1851']:
    m=np.asarray(Image.open(C+f+'.png').convert('L'))<128
    sk=skeletonize(nd.binary_closing(m,iterations=1))
    ys,xs=np.nonzero(sk); nbc=nd.convolve(sk.astype(int),np.ones((3,3)),mode='constant')-1
    ends=[(y,x) for y,x in zip(ys,xs) if nbc[y,x]==1]
    for e in ends:
        hits=0
        for t in np.linspace(0,2*np.pi,16,endpoint=False):
            r=np.arange(4,90); py=(e[0]+r*np.sin(t)).astype(int); px=(e[1]+r*np.cos(t)).astype(int)
            ok=(py>=0)&(py<m.shape[0])&(px>=0)&(px<m.shape[1]); hits+=bool(m[py[ok],px[ok]].any())
        if hits<15: continue
        P=trace(sk,e)
        # keep path while it winds: cut where distance from start keeps growing past 2.5 turns
        P=P[:600]
        if len(P)<120: continue
        out=[]
        for kind in ('arch','log'):
            par,rms,turns=fit(P,kind); out.append((kind,np.round(par,3),round(rms,2),round(turns,2)))
        Ps=P[rng.permutation(len(P))]
        sh=fit(Ps,'arch')[1]
        print(f,'inner end',e,'path px',len(P),out,'arch fit on shuffled order rms',round(sh,1))
