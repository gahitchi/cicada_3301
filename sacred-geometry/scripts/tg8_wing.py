# TG8: img 44 single wing (s6 first page) vs the wings of the winged cicada (img 70 = img 72; LP1 img 5) and the img 31 mayfly:
# free rotation (2 deg steps), mirror, scale. Score = symmetric near-share (3 px) on edge maps.
import sys, numpy as np, cv2
from PIL import Image
D=sys.argv[1]
def ink(i,x,y,w,h,th=200):
    a=np.asarray(Image.open(D+'%02d.jpg'%i).convert('L'))[y:y+h,x:x+w]<th; ys,xs=np.nonzero(a); return a[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8)
def rot(a,deg):
    h,w=a.shape; M=cv2.getRotationMatrix2D((w/2,h/2),deg,1); c,s=abs(M[0,0]),abs(M[0,1]); nw,nh=int(h*s+w*c)+2,int(h*c+w*s)+2
    M[0,2]+=nw/2-w/2; M[1,2]+=nh/2-h/2; r=cv2.warpAffine(a.astype(np.float32),M,(nw,nh))>0.5; ys,xs=np.nonzero(r); return r[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8)
def near(A,B,tol=3):
    P=40; Bp=cv2.copyMakeBorder(B,P,P,P,P,cv2.BORDER_CONSTANT,0); Bd=cv2.dilate(Bp,np.ones((2*tol+1,)*2,np.uint8))
    if A.shape[0]>Bp.shape[0] or A.shape[1]>Bp.shape[1]: return 0,0,0
    R=cv2.matchTemplate(Bd.astype(np.float32),A.astype(np.float32),cv2.TM_CCORR); _,_,_,(x,y)=cv2.minMaxLoc(R)
    Ap=np.zeros_like(Bp); Ap[y:y+A.shape[0],x:x+A.shape[1]]=A; Ad=cv2.dilate(Ap,np.ones((2*tol+1,)*2,np.uint8))
    fa=(Ap&Bd).sum()/Ap.sum(); fb=(Bp&Ad).sum()/Bp.sum(); return min(fa,fb),fa,fb
W44=ink(44,630,500,1170,370)
cands={'cicada70 left wing':(70,630,2700,500,330),'cicada70 right wing':(70,1270,2700,500,330),'mayfly31 wings':(31,1180,2100,450,300)}
print('img 44 wing box',W44.shape[::-1])
for nm,(i,x,y,w,h) in cands.items():
    B=ink(i,x,y,w,h); out=[]
    for mir in (0,1):
        A0=W44[:,::-1] if mir else W44
        for deg in range(-180,180,3):
            Ar=rot(A0,deg)
            s0=(B.shape[0]*B.shape[1]/(Ar.shape[0]*Ar.shape[1]))**.5
            for s in s0*np.array([0.9,1.0,1.1]):
                A=(cv2.resize(Ar.astype(np.float32),None,fx=s,fy=s,interpolation=cv2.INTER_AREA)>0.3).astype(np.uint8)
                out.append((round(near(A,B)[0],3),mir,deg,round(s,3)))
    out.sort(key=lambda r:-r[0]); print(nm,'box',B.shape[::-1],'best (score, mirrored, deg, scale):',out[:3])
