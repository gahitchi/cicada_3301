# SG2b: dot centres of the 11-, 13-, 10-, 23-dot ornaments; 23 = 3x5 block + 13-dot sides?; five dots on templates; img 32 and base-60 grids
import sys, numpy as np, itertools as it
from PIL import Image
from scipy import ndimage as nd
D=sys.argv[1]
def page(i): return np.asarray(Image.open(D+'%d.jpg'%i).convert('RGB')).astype(int)
def ink(a): return (a.min(2)<128)|((a[:,:,0]>120)&(a[:,:,1]<90))
def dots(i,x0,y0,x1,y1):
    a=ink(page(i)[y0-3:y1+4,x0-3:x1+4]); lab,n=nd.label(a); c=np.array(nd.center_of_mass(a,lab,range(1,n+1)))[:,::-1]
    return c-c.mean(0)  # (x,y) centred
O={11:dots(14,912,687,951,773),13:dots(17,*[0]*0) if False else None}
import csv
M=[r for r in csv.DictReader(open('/mnt/project-files/atomic/marks.csv')) if r['kind']=='grid']
def first(n,img=None):
    for r in M:
        if int(r['n'])==n and (img is None or int(r['img'])==img):
            c=dots(int(r['img']),*[int(r[k]) for k in ('x0','y0','x1','y1')])
            if len(c)==n: return c,int(r['img'])
for n,img in ((13,17),(13,56),(10,53),(23,None)):
    c,i=first(n,img); O[(n,i)]=c
O[(11,14)]=O.pop(11); O.pop(13)
def cols(c):
    xs=np.sort(np.unique(np.round(c[:,0]))); g=np.split(xs,np.nonzero(np.diff(xs)>5)[0]+1); return [float(np.mean(x)) for x in g]
for k,c in O.items():
    cx=cols(c); out=[]
    for x in cx:
        ys=np.sort(c[abs(c[:,0]-x)<4,1]); out.append((round(x,1),np.round(ys,1).tolist(),np.round(np.diff(ys),1).tolist()))
    print('ornament',k,'columns (x, ys, gaps):',out)
# 23 = 3x5 block + the 13-dot's two side columns?
c23=O[(23,74)]; c13=O[(13,17)]
cx=cols(c23); mid=[x for x in cx if abs(x)<20]; outer=[x for x in cx if abs(x)>=20]
B=c23[np.isin(np.round(c23[:,0]).astype(int),[int(round(x)) for x in mid])|(abs(c23[:,0])<20)]
S=c23[abs(c23[:,0])>=20]
print('23-dot: block dots',len(B),'outer dots',len(S))
# build model: 13-dot side columns placed at block outer columns offset by the 13-dot's side offset
cx13=cols(c13); off=np.mean([abs(x-cx13[1]) for x in (cx13[0],cx13[2])])
cen13=c13[abs(c13[:,0]-cx13[1])<4]; side13=c13[abs(c13[:,0]-cx13[1])>=4]
print('13-dot: centre column ys',np.round(np.sort(cen13[:,1]),1).tolist(),'side ys',np.round(np.sort(side13[side13[:,0]<0,1]),1).tolist(),'side offset',round(off,1))
# model: block columns = 13-dot centre column copied at x = mid columns; sides at outer block columns -/+ off
model=[]
for x in mid:
    for y in cen13[:,1]: model.append((x,y))
for sgn,xb in ((-1,min(mid)),(1,max(mid))):
    for y in np.sort(side13[side13[:,0]<0,1]): model.append((xb+sgn*off,y))
model=np.array(model)
# best vertical shift
best=None
for dy in np.arange(-6,6.01,0.25):
    m=model+[0,dy]; d=np.min(np.hypot(*(c23[:,None,:]-m[None]).transpose(2,0,1)),axis=1)
    if best is None or d.mean()<best[0]: best=(d.mean(),dy,d)
print('23 vs (13-dot centre column copied to 3 block columns + 13-dot sides on the outside): model dots',len(model),'mean residual %.2f px, max %.2f px (dy %.2f)'%(best[0],best[2].max(),best[1]))
print('  block column gaps',np.round(np.diff(mid),1).tolist(),'outer offset',[round(min(mid)-min(outer),1),round(max(outer)-max(mid),1)])
# LP1 11-dot inside the 3x5 block? compare pitches
c11=O[(11,14)]; cx11=cols(c11)
print('11-dot column gaps',np.round(np.diff(cx11),1).tolist(),'centre column ys gaps',np.round(np.diff(np.sort(c11[abs(c11[:,0]-cx11[1])<4,1])),1).tolist())
Bk=c23[abs(c23[:,0])<20]
best=None
for drop in it.combinations(range(len(Bk)),4):
    keep=np.delete(Bk,drop,0); a=keep-keep.mean(0); b=c11-c11.mean(0)
    # match by nearest
    d=np.min(np.hypot(*(a[:,None,:]-b[None]).transpose(2,0,1)),axis=1)
    if best is None or d.mean()<best[0]: best=(d.mean(),d.max(),drop)
print('11-dot laid on the 23-dot 3x5 block minus 4 dots: best mean residual %.2f px max %.2f, dropped block dots'%best[:2],[tuple(np.round(Bk[j]).astype(int)) for j in best[2]])
# 3. five dots onto templates (similarity incl. reflection)
F=np.array([(1297,2867),(1528,2937),(797,3106),(1480,3128),(993,3167)],float)
def procb(X,Ys):
    # batched similarity fit (rotation, reflection, scale) of X (5,2) onto each Ys[n] (5,2); rms in template units
    X0=X-X.mean(0); Y0=Ys-Ys.mean(1,keepdims=True); H=np.einsum('nki,kj->nij',Y0,X0); U,s_,Vt=np.linalg.svd(H)
    best=np.full(len(Ys),np.inf)
    for refl in (1,-1):
        Dg=np.diag([1.,refl]); R=U@Dg@Vt; sc=(s_*np.array([1,refl])).sum(1)/(X0**2).sum()
        Z=sc[:,None,None]*np.einsum('kj,nij->nki',X0,R)
        best=np.minimum(best,np.sqrt(((Z-Y0)**2).sum(2).mean(1)))
    return best
rng=np.random.default_rng(3)
for k in ((13,17),(11,14),(10,53)):
    T=O[k]; nn=np.median(np.sort(np.hypot(*(T[:,None]-T[None]).transpose(2,0,1)),1)[:,1])
    P_=np.array(list(it.permutations(range(len(T)),5))); Ys=T[P_]; rs=procb(F,Ys)/nn; j=int(np.argmin(rs)); r=rs[j]; idx=P_[j]
    rr=[]
    for _ in range(30):
        Q=rng.uniform(F.min(0),F.max(0),(5,2)); rr.append(procb(Q,Ys).min()/nn)
    print(f'five dots on {k}: best rms {r:.3f} x dot spacing ({nn:.1f} px); template dots used',[tuple(np.round(T[j]).astype(int)) for j in idx],
          f'| 30 random 5-point sets: best rms median {np.median(rr):.3f}, min {min(rr):.3f}')
