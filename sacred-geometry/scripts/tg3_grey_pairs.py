# TG3: grey drawings tested directly: img 39 corpse band vs LP1 img 14 lying man; img 49 tree vs img 72 tree; scale and D4 search
import sys, numpy as np, cv2
from PIL import Image
sys.argv, D = sys.argv[:1], sys.argv[1]
sys.path.insert(0,'/mnt/project-files/sacred-geometry/scripts')
OPS={'I':lambda a:a,'H':lambda a:a[:,::-1],'V':lambda a:a[::-1],'R180':lambda a:a[::-1,::-1],'R90':lambda a:np.rot90(a,-1),'R270':lambda a:np.rot90(a,1),'T':lambda a:a.T,'AT':lambda a:np.rot90(a,2).T}
def ink(i,box,lo=0,hi=235):
    x,y,w,h=box; a=np.asarray(Image.open(D+'%02d.jpg'%i).convert('RGB')).astype(int)[y:y+h,x:x+w]; m=a.min(2); s=a.max(2)-m
    return ((m>=lo)&(m<hi)&(s<60)).astype(np.uint8)
def crop(m):
    ys,xs=np.nonzero(m); return m[ys.min():ys.max()+1,xs.min():xs.max()+1],(xs.min(),ys.min())
def score(A,B,tol=3):
    P=40; H=max(A.shape[0],B.shape[0])+2*P; W=max(A.shape[1],B.shape[1])+2*P
    Bp=np.zeros((H,W),np.uint8); oy=(H-B.shape[0])//2; ox=(W-B.shape[1])//2; Bp[oy:oy+B.shape[0],ox:ox+B.shape[1]]=B
    Bd=cv2.dilate(Bp,np.ones((2*tol+1,2*tol+1),np.uint8)).astype(np.float32)
    R=cv2.matchTemplate(Bd,A.astype(np.float32),cv2.TM_CCORR); _,_,_,(x,y)=cv2.minMaxLoc(R)
    Ap=np.zeros((H,W),np.uint8); Ap[y:y+A.shape[0],x:x+A.shape[1]]=A; Ad=cv2.dilate(Ap,np.ones((2*tol+1,2*tol+1),np.uint8))
    fa=(Ap&(Bd>0)).sum()/Ap.sum(); fb=(Bp&Ad).sum()/Bp.sum(); return min(fa,fb),fa,fb,(x-ox,y-oy)
def best(A0,B,scales):
    out=[]
    for op,f in OPS.items():
        A1=f(A0)
        for s in scales:
            A=(cv2.resize(A1.astype(np.float32),(max(1,round(A1.shape[1]*s)),max(1,round(A1.shape[0]*s))),interpolation=cv2.INTER_AREA)>0.3).astype(np.uint8)
            if A.shape[0]>B.shape[0]+70 or A.shape[1]>B.shape[1]+70: continue
            sc=score(A,B); out.append((round(sc[0],3),op,round(s,3),round(sc[1],3),round(sc[2],3)))
    out.sort(key=lambda x:-x[0]); return out[:4]
# (a) bottom bands
A,oa=crop(ink(14,(0,3150,2400,450))); B,ob=crop(ink(39,(0,3150,2400,450)))
print('img 14 bottom grey+black band',A.shape,'origin',oa,'| img 39 bottom band',B.shape,'origin',ob)
print('  14 -> 39 best:',best(A,B,[0.98,0.99,1.0,1.01,1.02]))
for j in (15,16):
    C,oc=crop(ink(j,(0,3150,2400,450))); print(f'  14 vs {j} (identity check):',best(A,C,[1.0])[:1])
# grey-only part
A2,_=crop(ink(14,(0,3150,2400,450),150,235)); B2,_=crop(ink(39,(0,3150,2400,450),150,235))
print('  grey-only 14 -> 39:',best(A2,B2,[0.99,1.0,1.01])[:2])
# (b) trees
T49,o49=crop(ink(49,(700,2100,1000,1100))); T72,o72=crop(ink(72,(650,1420,1100,1080)))
print('tree 49',T49.shape,'origin',(o49[0]+700,o49[1]+2100),'| tree 72',T72.shape,'origin',(o72[0]+650,o72[1]+1420))
s0=(T72.shape[0]/T49.shape[0]*T72.shape[1]/T49.shape[1])**.5
print('  49 -> 72 best:',best(T49,T72,list(s0*np.array([0.96,0.98,1,1.02,1.04]))+list(s0*T49.shape[0]/T49.shape[1]*np.array([0.98,1,1.02]))))
# (c) is the img 72 tree the outline of the img 49 tree? edge of 49's ink vs 72's ink, identity and flips, scale near 1
E49=cv2.morphologyEx(T49,cv2.MORPH_GRADIENT,np.ones((5,5),np.uint8))
print('  edge(49) -> 72 best:',best(E49,T72,[0.97,0.98,0.99,1.0,1.01,1.02,1.03]))
# exact offset for the 39 mirror and the 49->72 move
def place(A,B):
    sc=score(A,B); return sc
A,oa=crop(ink(14,(0,3150,2400,450))); B,ob=crop(ink(39,(0,3150,2400,450)))
ys,xs=np.nonzero(ink(14,(0,3150,2400,450))); ys2,xs2=np.nonzero(ink(39,(0,3150,2400,450)))
print('  14 band ink x range',xs.min(),xs.max(),'centre',(xs.min()+xs.max())/2,'| 39 band ink x range',xs2.min(),xs2.max(),'| mirror axis from extents',(xs.min()+xs2.max())/2,(xs.max()+xs2.min())/2, '| ink y range',ys.min()+3150,ys.max()+3150,ys2.min()+3150,ys2.max()+3150)
