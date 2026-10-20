# TG6: small loop ornaments on img 17-19 (top y 618, bottom y 2943) vs the img 32 lemniscate: D4 x scale
import sys, numpy as np, cv2
from PIL import Image
D=sys.argv[1]
OPS={'I':lambda a:a,'H':lambda a:a[:,::-1],'V':lambda a:a[::-1],'R180':lambda a:a[::-1,::-1]}
def ink(i,x,y,w,h):
    a=np.asarray(Image.open(D+'%02d.jpg'%i).convert('L'))[y:y+h,x:x+w]<128; ys,xs=np.nonzero(a); return a[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8),(x+xs.min(),y+ys.min())
def score(A,B,tol=3):
    P=30; Bp=cv2.copyMakeBorder(B,P,P,P,P,cv2.BORDER_CONSTANT,0); Bd=cv2.dilate(Bp,np.ones((2*tol+1,)*2,np.uint8))
    if A.shape[0]>Bp.shape[0] or A.shape[1]>Bp.shape[1]: return (0,0,0)
    R=cv2.matchTemplate(Bd.astype(np.float32),A.astype(np.float32),cv2.TM_CCORR); _,_,_,(x,y)=cv2.minMaxLoc(R)
    Ap=np.zeros_like(Bp); Ap[y:y+A.shape[0],x:x+A.shape[1]]=A; Ad=cv2.dilate(Ap,np.ones((2*tol+1,)*2,np.uint8))
    fa=(Ap&Bd).sum()/Ap.sum(); fb=(Bp&Ad).sum()/Bp.sum(); return (round(min(fa,fb),3),round(fa,3),round(fb,3))
L32,o32=ink(32,840,1480,620,240)
for nm,(i,x,y) in {'img17 top':(17,1126,612),'img17 bottom':(17,1126,2937),'img18 top':(18,1126,612),'img19 top':(19,1126,612)}.items():
    A0,oa=ink(i,x,y,128,52)
    print(nm,'box',oa,A0.shape[::-1],'| lemniscate 32 box',o32,L32.shape[::-1])
    out=[]
    for op,f in OPS.items():
        A1=f(A0)
        for sx in np.arange(4.2,5.4,0.1):
            for sy in np.arange(4.2,5.4,0.1):
                A=(cv2.resize(A1.astype(np.float32),(round(A1.shape[1]*sx),round(A1.shape[0]*sy)),interpolation=cv2.INTER_LINEAR)>0.5).astype(np.uint8)
                out.append((score(A,L32),op,round(sx,2),round(sy,2)))
    out.sort(key=lambda r:-r[0][0]); print('  best:',out[:3])
    print('  best per op:',{op:max((r for r in out if r[1]==op),key=lambda r:r[0][0])[0][0] for op in OPS})
