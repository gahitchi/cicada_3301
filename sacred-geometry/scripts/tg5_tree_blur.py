# TG5: img 72 outline tree filled -> blurred, correlated with img 49 blurred tree (normalized cross-correlation), flips and scales
import sys, numpy as np, cv2
from PIL import Image
from scipy import ndimage as nd
D=sys.argv[1]
def grey(i): return np.asarray(Image.open(D+'%02d.jpg'%i).convert('L')).astype(np.float32)
G72=grey(72)[1400:2500,600:1800]; G49=grey(49)
O=(G72<235); S=nd.binary_fill_holes(nd.binary_closing(O,np.ones((5,5))))
ys,xs=np.nonzero(S); S=S[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.float32); o72=(xs.min()+600,ys.min()+1400)
print('img 72 silhouette box',o72,S.shape[::-1],'filled px',int(S.sum()),'outline px',int(O.sum()))
dark49=255-G49[2000:3300,550:1850]
res=[]
for op,f in (('I',lambda a:a),('H',lambda a:a[:,::-1]),('V',lambda a:a[::-1]),('R180',lambda a:a[::-1,::-1])):
    for s in np.arange(0.90,1.101,0.02):
        for sig in (8,14,20,28):
            A=cv2.GaussianBlur(cv2.resize(f(S),None,fx=s,fy=s,interpolation=cv2.INTER_AREA),(0,0),sig)
            if A.shape[0]>dark49.shape[0] or A.shape[1]>dark49.shape[1]: continue
            R=cv2.matchTemplate(dark49,A,cv2.TM_CCOEFF_NORMED); _,mx,_,(x,y)=cv2.minMaxLoc(R)
            res.append((round(mx,3),op,round(s,2),sig,(x+550,y+2000)))
res.sort(key=lambda r:-r[0]); print('best normalized correlation (corr, op, scale, blur sigma px, top-left on img 49):'); [print(' ',r) for r in res[:5]]
print('best per op:',{op:max(r for r in res if r[1]==op)[:3] for op in ('I','H','V','R180')})
