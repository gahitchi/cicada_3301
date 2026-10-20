# SG2: lattice type of LP2's other dot/number figures; 23-dot as 3x5 + 13-dot; five dots on ornament templates
import sys, numpy as np, itertools as it
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import Delaunay, cKDTree
D=sys.argv[1]
def page(i): return np.asarray(Image.open(D+'%d.jpg'%i).convert('RGB')).astype(int)
def ink(a): return (a.min(2)<128)|((a[:,:,0]>120)&(a[:,:,1]<90))
def angles(P):
    A=[]
    for t in Delaunay(P).simplices:
        for j in range(3):
            a,b,c=P[t[j]],P[t[(j+1)%3]],P[t[(j+2)%3]]; u,v=b-a,c-a
            A.append(np.degrees(np.arccos(np.clip(u@v/np.linalg.norm(u)/np.linalg.norm(v),-1,1))))
    return np.array(A)
def nn_report(name,P):
    K=min(7,len(P)); d,j=cKDTree(P).query(P,k=K); v=P[j[:,1:]]-P[:,None,:]
    ang=(np.degrees(np.arctan2(v[...,1],v[...,0]))%180)
    nn=d[:,1]; near=v[d[:,1:]<1.25*np.median(nn)]
    dirs=np.degrees(np.arctan2(near[:,1],near[:,0]))%180
    h=np.histogram(dirs,bins=12,range=(0,180))[0]
    A=angles(P) if len(P)>=3 else np.array([])
    print(f'{name}: n {len(P)}; nn spacing median {np.median(nn):.1f} px (q1 {np.percentile(nn,25):.1f}, q3 {np.percentile(nn,75):.1f}); '
          f'Delaunay angles near 60 (50-70) {((A>50)&(A<70)).sum()}, near 90 (80-100) {((A>80)&(A<100)).sum()}, near 45 (35-55) {((A>35)&(A<55)).sum()} of {len(A)}; '
          f'neighbour directions (15-deg bins from 0=horizontal) {h.tolist()}')
# 1a PARABLE stipple
P=np.load('/mnt/project-files/lab-architecture/tests/T314/parable_dots.npy')[:,:2]
nn_report('PARABLE insect img 74 (814 pieces)',P)
Q=P.copy(); rng=np.random.default_rng(2); Q=Q+rng.uniform(-40,40,Q.shape); nn_report('  same points nudged +-40 px (check)',Q)
# pixel-grid check for the stipple: are dot corners on a fixed pitch?
for k in range(2,9):
    print(f'  PARABLE x mod {k}',np.bincount((np.round(P[:,0]*2).astype(int)//2)%k,minlength=k).tolist(),' y mod',np.bincount((np.round(P[:,1]*2).astype(int)//2)%k,minlength=k).tolist())
# 1b five dots, three-dot rows
nn_report('five dots img 24',np.array([(1297,2867),(1528,2937),(797,3106),(1480,3128),(993,3167)],float))
for i in (50,56):
    a=ink(page(i)); lab,n=nd.label(a); s=nd.sum(a,lab,range(1,n+1)); big=[k+1 for k in range(n) if s[k]>2000 and s[k]<12000]
    c=np.array(nd.center_of_mass(a,lab,big))[:,::-1]; c=c[(c[:,1]>2900)|(c[:,1]<600)] if i==50 else c
    print(f'three-dot candidates img {i}:',np.round(c).astype(int).tolist())
# 1c number blocks: token centres
def tokens(i,y0,y1):
    a=ink(page(i))[y0:y1,560:1840]; prof=a.sum(1)>2; rows=[];k=0
    lab,n=nd.label(prof)
    out=[]
    for r in range(1,n+1):
        ys=np.nonzero(lab==r)[0]
        if len(ys)<25: continue
        band=a[ys.min():ys.max()+1]; cols=nd.binary_closing(band.any(0),np.ones(25)); cl,m=nd.label(cols)
        for t in range(1,m+1):
            xs=np.nonzero(cl==t)[0]
            if len(xs)>40: out.append(((xs.min()+xs.max())/2+560,(ys.min()+ys.max())/2+y0,xs.max()-xs.min()))
    return np.array(out)
T=tokens(32,780,1650); print('img 32 block tokens (x,y,width):',np.round(T).astype(int).tolist())
for i,(y0,y1) in {66:(1180,3400),67:(500,3400),68:(500,2240)}.items():
    T=tokens(i,y0,y1); xs=np.sort(T[:,0]); ys=np.unique(np.round(T[:,1]))
    print(f'img {i} base-60 tokens {len(T)}; rows {len(ys)} pitch {np.round(np.diff(ys)).astype(int).tolist()}; column centres (median per column)',
          [int(np.median(c)) for c in np.split(xs,np.nonzero(np.diff(xs)>60)[0]+1)])
    nn_report(f'  img {i} token centres',T[:,:2])
