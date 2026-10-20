# TG4: img 49 blurred tree vs img 72 outline tree: is 72 the contour of 49 at some grey level (identity/flip, scale ~1)?
import sys, numpy as np, cv2
from PIL import Image
D=sys.argv[1]
def grey(i,x,y,w,h): return np.asarray(Image.open(D+'%02d.jpg'%i).convert('L')).astype(np.float32)[y:y+h,x:x+w]
G49=grey(49,650,2080,1100,1150); G72=grey(72,600,1400,1200,1150)
T72=((G72<235)).astype(np.uint8)
print('img 49 grey levels (5/50/95 pct of ink<235):',np.percentile(G49[G49<235],[5,50,95]).round(),' img 72:',np.percentile(G72[G72<235],[5,50,95]).round())
best=[]
for t in range(60,236,15):
    M=(G49<t).astype(np.uint8)
    if M.sum()<1000: continue
    E=cv2.morphologyEx(M,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))
    for op,f in (('I',lambda a:a),('H',lambda a:a[:,::-1])):
        for s in (0.96,0.98,1.0,1.02,1.04):
            A=(cv2.resize(f(E).astype(np.float32),None,fx=s,fy=s,interpolation=cv2.INTER_AREA)>0.2).astype(np.uint8)
            Bd=cv2.dilate(T72,np.ones((7,7),np.uint8)).astype(np.float32)
            P=200; Bp=cv2.copyMakeBorder(Bd,P,P,P,P,cv2.BORDER_CONSTANT,0)
            if A.shape[0]>Bp.shape[0] or A.shape[1]>Bp.shape[1]: continue
            R=cv2.matchTemplate(Bp,A.astype(np.float32),cv2.TM_CCORR); _,_,_,(x,y)=cv2.minMaxLoc(R)
            Ap=np.zeros(Bp.shape,np.uint8); Ap[y:y+A.shape[0],x:x+A.shape[1]]=A
            T72p=cv2.copyMakeBorder(T72,P,P,P,P,cv2.BORDER_CONSTANT,0); Ad=cv2.dilate(Ap,np.ones((7,7),np.uint8))
            fa=(Ap&(Bp>0)).sum()/Ap.sum(); fb=(T72p&Ad).sum()/T72p.sum()
            best.append((round(min(fa,fb),3),t,op,s,round(fa,3),round(fb,3),(x-P+600-650,y-P+1400-2080)))
best.sort(key=lambda r:-r[0]); print('best (score, grey level, op, scale, share49edge near72, share72 near49edge, shift 49->72 page px incl. crop offsets):'); [print(' ',b) for b in best[:6]]
