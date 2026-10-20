# TG10: drawings without a partner so far (PARABLE insect img 74, mayfly img 31, wing img 44) against the insect frames (img 41-42),
# the cicadas and each other: blurred silhouettes, normalized correlation, 8 turns/flips, scales 0.3-3.5
import sys, numpy as np, cv2
from PIL import Image
D=sys.argv[1]
def sil(i,x,y,w,h,th=235):
    g=np.asarray(Image.open(D+'%02d.jpg'%i).convert('L'))[y:y+h,x:x+w]; m=(g<th).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); ys,xs=np.nonzero(m); return m[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.float32)
F={'parable74':(74,780,2150,900,900),'insect41L':(41,190,1250,250,1080),'insect42L':(42,190,1250,250,1080),'mayfly31':(31,1030,2100,800,480),
   'wing44':(44,630,500,1170,370),'cicada70':(70,620,2700,1160,420),'sidecicada19':(19,870,2630,700,260),'corpse39':(39,600,2210,1170,430)}
S={k:sil(*v) for k,v in F.items()}
OPS={'I':lambda a:a,'H':lambda a:a[:,::-1],'V':lambda a:a[::-1],'R180':lambda a:a[::-1,::-1],'R90':lambda a:np.rot90(a,-1),'R270':lambda a:np.rot90(a,1),'T':lambda a:a.T,'AT':lambda a:np.rot90(a,2).T}
def ncc(A,B):
    P=60; Bp=cv2.copyMakeBorder(B,P,P,P,P,cv2.BORDER_CONSTANT,0); Bb=cv2.GaussianBlur(Bp,(0,0),6)+np.random.default_rng(0).normal(0,0.01,Bp.shape).astype(np.float32)
    if A.shape[0]>=Bp.shape[0] or A.shape[1]>=Bp.shape[1]: return -1
    R=cv2.matchTemplate(Bb,cv2.GaussianBlur(A,(0,0),6),cv2.TM_CCOEFF_NORMED); return float(R.max())
names=list(S)
for i,a in enumerate(names):
    for b in names[i+1:]:
        A0,B=S[a],S[b]; best=(-1,)
        for op,f in OPS.items():
            A1=f(A0); s0=((B.shape[0]*B.shape[1])/(A1.shape[0]*A1.shape[1]))**.5
            for s in s0*np.array([0.85,0.92,1.0,1.08,1.15]):
                A=cv2.resize(A1,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
                v=ncc(A,B)
                if v>best[0]: best=(round(v,3),op,round(s,3))
        print(f'{a:13s} -> {b:13s} best {best}',flush=True)
print('--- size-matched by height or width, B padded 400 px')
def ncc2(A,B):
    P=400; Bp=cv2.copyMakeBorder(B,P,P,P,P,cv2.BORDER_CONSTANT,0); Bb=cv2.GaussianBlur(Bp,(0,0),6)+np.random.default_rng(0).normal(0,0.01,Bp.shape).astype(np.float32)
    if A.shape[0]>=Bp.shape[0] or A.shape[1]>=Bp.shape[1]: return -1
    return float(cv2.matchTemplate(Bb,cv2.GaussianBlur(A,(0,0),6),cv2.TM_CCOEFF_NORMED).max())
for a,b in (('parable74','insect41L'),('parable74','mayfly31'),('parable74','cicada70'),('wing44','cicada70'),('wing44','mayfly31'),('mayfly31','insect41L')):
    A0,B=S[a],S[b]; best=(-1,)
    for op,f in OPS.items():
        A1=f(A0)
        for s0 in (B.shape[0]/A1.shape[0],B.shape[1]/A1.shape[1]):
            for s in s0*np.array([0.9,1.0,1.1]):
                v=ncc2(cv2.resize(A1,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),B)
                if v>best[0]: best=(round(v,3),op,round(s,3))
    print(f'{a:13s} -> {b:13s} best {best}',flush=True)
