# T315: simple-curve fits on drawing point sets (raw residuals; random/shuffled copies as internal check)
import numpy as np
from PIL import Image
from scipy import ndimage as nd, optimize as op
IM='/tmp/claude-0/-home-claude/8fed55f4-3109-5b55-9d54-769a168a427f/scratchpad/lp/scream314/assets/2014/liber-primus-complete/'
rng=np.random.default_rng(315)
def page(i): return np.asarray(Image.open(IM+'%d.jpg'%i).convert('L')).astype(int)
def circ(P):
    A=np.c_[2*P,np.ones(len(P))]; b=(P**2).sum(1); c=np.linalg.lstsq(A,b,rcond=None)[0]
    r=np.sqrt(c[2]+c[0]**2+c[1]**2); return c[:2],r,np.sqrt(((np.hypot(*(P-c[:2]).T)-r)**2).mean())
def ell(P):  # algebraic conic fit, rms algebraic->geometric approx via sampson
    x,y=P.T; D=np.c_[x*x,x*y,y*y,x,y,np.ones_like(x)]; _,_,V=np.linalg.svd(D); a=V[-1]
    F=D@a; gx=2*a[0]*x+a[1]*y+a[3]; gy=a[1]*x+2*a[2]*y+a[4]; return np.sqrt((F**2/(gx**2+gy**2)).mean())
five={24:[(1297,2867),(1528,2937),(797,3106),(1480,3128),(993,3167)],40:[(993,508),(1480,547),(797,569),(1528,738),(1297,808)],73:[(1104,2448),(874,2517),(1604,2687),(922,2708),(1408,2748)]}
print('== five-dot figures')
for i,p in five.items():
    P=np.array(p,float); c,r,res=circ(P); e=ell(P)
    ang=np.sort(np.degrees(np.arctan2(*(P-c)[:,::-1].T))%360); gaps=np.diff(np.r_[ang,ang[0]+360])
    lo,hi=P.min(0),P.max(0); R=[circ(rng.uniform(lo,hi,(5,2)))[2] for _ in range(200)]
    Rs=sorted(R)
    print(f'img {i}: circle centre ({c[0]:.0f},{c[1]:.0f}) r {r:.1f} rms {res:.1f} px; ellipse rms {e:.2f} px (5 pts fix a conic exactly); angular gaps {np.round(gaps,1)}; random 5 pts same box circle rms median {Rs[100]:.1f}, min {Rs[0]:.1f}')
    d=np.sort([np.hypot(*(P[a]-P[b])) for a in range(5) for b in range(a+1,5)]); print('   10 distances',np.round(d,1),' ratios to shortest',np.round(d/d[0],3))
# three-dot rows
print('== three-dot rows: img 50 x 767,1184,1662 gaps',1184-767,1662-1184,'ratio',round((1184-767)/(1662-1184),4))
# lemniscate img 32: ink pixels -> fit Bernoulli r^2=a^2 cos2t with centre/rotation free, and Gerono
g=page(32)[1504:1504+189,869:869+551]<128; ys,xs=np.nonzero(g); P=np.c_[xs,ys].astype(float)
# centreline via thinning-free approach: use all ink, measure lobe extents
lab,n=nd.label(~g); 
cols=xs; L=P[:,0]<np.median(P[:,0])
def lobe(Q): return Q[:,0].max()-Q[:,0].min()+1,Q[:,1].max()-Q[:,1].min()+1
# crossing point: column with min ink vertical extent in the middle
ext=[(np.ptp(ys[xs==x]) if (xs==x).any() else 999) for x in range(xs.min(),xs.max()+1)]
mid=xs.min()+int(np.argmin(ext[len(ext)//4:3*len(ext)//4]))+len(ext)//4
Lw=mid-xs.min(); Rw=xs.max()-mid
Lh=np.ptp(ys[xs<mid]); Rh=np.ptp(ys[xs>mid])
print(f'== lemniscate img 32: width {np.ptp(xs)+1} height {np.ptp(ys)+1}; crossing at x {mid+869}; left lobe w {Lw} h {Lh}, right lobe w {Rw} h {Rh}; lobe ratio w {Lw/Rw:.3f} h {Lh/Rh:.3f}; Bernoulli lobe h/w = 0.354*2=0.707 per lobe? (Bernoulli total h/w 0.354)')
def bern(par,Q):
    cx,cy,a,th=par; X=Q-[cx,cy]; c,s=np.cos(th),np.sin(th); x=c*X[:,0]+s*X[:,1]; y=-s*X[:,0]+c*X[:,1]
    return ((x*x+y*y)**2-a*a*(x*x-y*y))/(4*a**3)  # approx distance scale
Q=P[::5]
sol=op.least_squares(bern,[mid,94,np.ptp(xs)/2,0],args=(Q,)); print('   Bernoulli fit a',round(sol.x[2],1),'rms',round(np.sqrt((sol.fun**2).mean()),2),'(normalised units)')
Qs=Q.copy(); Qs[:,1]=rng.permutation(Qs[:,1]); sol2=op.least_squares(bern,[mid,94,np.ptp(xs)/2,0],args=(Qs,)); print('   same fit on y-shuffled points rms',round(np.sqrt((sol2.fun**2).mean()),2))
# spiral on img 20 scroll: rays from spiral centre, ink crossing radii
print('== spirals (rays from centre: successive crossing radii)')
for nm,(i,y0,x0,h,w) in {'scroll20 top':(20,1565,178,300,200),'scroll20 frame0':(20,690,267,300,300)}.items():
    a=page(i)[y0:y0+h,x0:x0+w]<128
    # centre = innermost point: max distance-to-ink among enclosed background near top cluster
    dt=nd.distance_transform_edt(~a); lab,n=nd.label(~a)
    # spiral ink component = largest; centre = ink pixel set centroid of inner turns: use local search
    ys,xs=np.nonzero(a); cy,cx=np.median(ys[ys<ys.min()+120]),np.median(xs[ys<ys.min()+120])
    rows=[]
    for t in np.radians(np.arange(0,360,30)):
        rs=np.arange(0,140); px=(cx+rs*np.cos(t)).astype(int); py=(cy+rs*np.sin(t)).astype(int)
        ok=(px>=0)&(px<w)&(py>=0)&(py<h); v=np.zeros(len(rs),bool); v[ok]=a[py[ok],px[ok]]
        lab1,k=nd.label(v); cr=[float(np.mean(rs[lab1==j])) for j in range(1,k+1)]; rows.append(cr)
    D=[np.diff(c) for c in rows if len(c)>=3]; Rr=[c[1:]/np.maximum(c[:-1],1) for c in rows if len(c)>=3]
    if D:
        d=np.concatenate(D); q=np.concatenate(Rr)
        print(f'   {nm}: centre ({cx+x0:.0f},{cy+y0:.0f}); rays with >=3 crossings {len(D)}; diffs mean {d.mean():.1f} sd {d.std():.1f}; ratios mean {q.mean():.2f} sd {q.std():.2f}')
        print('     sample rays',[np.round(c,0).tolist() for c in rows[:4]])
# PARABLE stipple: body axis line fit
D=np.load('/mnt/project-files/lab-architecture/tests/T314/parable_dots.npy'); x,y=D[:,0],D[:,1]; body=(x>1027)&(x<1381)&(y>2300)
P=np.c_[x[body],y[body]]; m=P.mean(0); U,S,Vt=np.linalg.svd(P-m); res=(P-m)@Vt[1]
print(f'== PARABLE stipple body (n {body.sum()}): axis angle {np.degrees(np.arctan2(Vt[0,1],Vt[0,0]))%180:.1f} deg, line rms {res.std():.1f} px, half-width spread (sd along axis) {((P-m)@Vt[0]).std():.0f} px')
xs1=x[body]; print('   dot x mod 4 counts',np.bincount((D[body,0]*2).astype(int)%8)[:8])
