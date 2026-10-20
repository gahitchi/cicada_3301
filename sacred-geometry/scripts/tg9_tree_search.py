# TG9: the img 72 tree outline (blurred) against every page, every flip, scales 0.3-2.0: where else is this tree?
import sys, numpy as np, cv2
from PIL import Image
D=sys.argv[1]
def grey(i): return np.asarray(Image.open(D+'%02d.jpg'%i).convert('L')).astype(np.float32)
O=(grey(72)[1400:2500,600:1800]<235).astype(np.float32); ys,xs=np.nonzero(O); O=O[ys.min():ys.max()+1,xs.min():xs.max()+1]
q=4  # quarter resolution
res=[]
for i in range(75):
    if i==72: continue
    P=cv2.GaussianBlur(cv2.resize(255-grey(i),None,fx=1/q,fy=1/q,interpolation=cv2.INTER_AREA),(0,0),3)+np.random.default_rng(i).normal(0,2,(3600//q,2400//q)).astype(np.float32)
    best=(-1,)
    for op,f in (('I',lambda a:a),('H',lambda a:a[:,::-1]),('V',lambda a:a[::-1]),('R180',lambda a:a[::-1,::-1])):
        for s in (0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.94,1.0,1.1,1.25,1.4,1.6,1.8,2.0):
            A=cv2.GaussianBlur(cv2.resize(f(O),None,fx=s/q,fy=s/q,interpolation=cv2.INTER_AREA),(0,0),5)
            if A.shape[0]>=P.shape[0] or A.shape[1]>=P.shape[1]: continue
            R=cv2.matchTemplate(P,A,cv2.TM_CCOEFF_NORMED); _,mx,_,(x,y)=cv2.minMaxLoc(R)
            if mx>best[0]: best=(round(mx,3),op,s,(x*q,y*q))
    res.append((best[0],i,best[1:])); print(i,best,flush=True)
res.sort(reverse=True); print('top:',res[:8])
