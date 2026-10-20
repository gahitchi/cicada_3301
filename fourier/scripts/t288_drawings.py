"""T288b: each distinct LP2 drawing (image-key/crops, img 17-72) traced as x+iy in four orders:
outer contour walk, row-major ink pixels, column-major ink pixels, polar sweep around the centroid.
Complex FFT of 1024 resampled points; report the strongest harmonics (k != 0)."""
import numpy as np, json, glob, os
from PIL import Image
from scipy import ndimage as nd
N=1024
def outer_contour(m):
    lab,n=nd.label(nd.binary_dilation(m,iterations=3)); 
    if n==0: return None
    big=lab==(np.bincount(lab.ravel())[1:].argmax()+1)
    big=nd.binary_fill_holes(big)
    big=np.pad(big,1)
    # Moore neighbour tracing
    ys,xs=np.where(big); s=(ys[0],xs[0])
    nb=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]
    pts=[s]; cur=s; d=6
    for _ in range(200000):
        for k in range(8):
            dd=(d+k)%8; y,x=cur[0]+nb[dd][0],cur[1]+nb[dd][1]
            if big[y,x]: cur=(y,x); d=(dd+5)%8; break
        if cur==s: break
        pts.append(cur)
    p=np.array(pts,float); return p[:,1]+1j*p[:,0]
def resample(z):
    idx=np.linspace(0,len(z)-1,N); return np.interp(idx,np.arange(len(z)),z.real)+1j*np.interp(idx,np.arange(len(z)),z.imag)
def spec(z):
    z=resample(z); z=z-z.mean(); C=np.fft.fft(z)/N; P=np.abs(C)**2
    k=np.fft.fftfreq(N,1/N).astype(int); order=np.argsort(-P)
    top=[(int(k[i]),round(float(P[i]/P.sum()),4)) for i in order[:5]]
    # harmonics needed so that the leftover power is at most 1/100 of the total (internal measure)
    cum=np.cumsum(np.sort(P)[::-1]); need=int(np.searchsorted(cum,0.99*P.sum())+1)
    return top,need
res=[]
for f in sorted(glob.glob('/mnt/project-files/image-key/crops/i*.png')):
    name=os.path.basename(f)[:-4]; img=int(name[1:3])
    if img>72: continue
    m=np.asarray(Image.open(f))<128
    ys,xs=np.where(m); cx,cy=xs.mean(),ys.mean()
    routes={}
    c=outer_contour(m)
    if c is not None and len(c)>20: routes['contour']=c
    routes['rows']=xs+1j*ys
    o=np.lexsort((ys,xs)); routes['columns']=xs[o]+1j*ys[o]
    ang=np.arctan2(ys-cy,xs-cx); o=np.lexsort((np.hypot(xs-cx,ys-cy),ang)); routes['polar']=xs[o]+1j*ys[o]
    r=dict(name=name,img=img,half='A' if img<=44 else 'B',h=m.shape[0],w=m.shape[1],ink=int(m.sum()))
    for R,z in routes.items(): r[R]=spec(z.astype(complex))
    res.append(r)
    print(name,r['half'],{R:(r[R][0][:3],r[R][1]) for R in routes})
json.dump(res,open('/mnt/project-files/fourier/t288_drawings.json','w'),indent=0)
