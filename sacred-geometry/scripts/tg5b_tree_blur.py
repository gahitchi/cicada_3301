# TG5b: blur img 49 is compared with blurred img 72 outline (and its flips); both blurred alike, larger search window
import sys, numpy as np, cv2
from PIL import Image
D=sys.argv[1]
def grey(i): return np.asarray(Image.open(D+'%02d.jpg'%i).convert('L')).astype(np.float32)
O=(grey(72)[1400:2500,600:1800]<235).astype(np.float32); ys,xs=np.nonzero(O); O=O[ys.min():ys.max()+1,xs.min():xs.max()+1]
d49=255-grey(49)[1750:3600,300:2100]
res=[]
for op,f in (('I',lambda a:a),('H',lambda a:a[:,::-1]),('V',lambda a:a[::-1]),('R180',lambda a:a[::-1,::-1])):
    for s in np.arange(0.86,1.141,0.02):
        A=cv2.GaussianBlur(cv2.resize(f(O),None,fx=s,fy=s,interpolation=cv2.INTER_AREA),(0,0),22)
        B=cv2.GaussianBlur(d49,(0,0),12)
        R=cv2.matchTemplate(B,A,cv2.TM_CCOEFF_NORMED); _,mx,_,(x,y)=cv2.minMaxLoc(R)
        res.append((round(mx,3),op,round(s,2),(x+300,y+1750)))
for op in ('I','H','V','R180'):
    r=max(x for x in res if x[1]==op); print(op,r)
