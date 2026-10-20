# TG11: each distinct drawing against its own mirror, flip and half turn (about its own box centre, best shift +-8 px).
import sys, json, numpy as np, cv2
OUT=sys.argv[1]
meta=json.load(open(OUT+'/pieces.json')); _z=np.load(OUT+'/pieces.npz'); Z={k:_z[k] for k in _z.files}
def mask(m): return np.unpackbits(Z[m['key']])[:m['h']*m['w']].reshape(m['h'],m['w']).astype(np.uint8)
def near(A,B,tol=2):
    P=8; Bp=cv2.copyMakeBorder(B,P,P,P,P,cv2.BORDER_CONSTANT,0); Bd=cv2.dilate(Bp,np.ones((2*tol+1,)*2,np.uint8))
    R=cv2.matchTemplate(Bd.astype(np.float32),A.astype(np.float32),cv2.TM_CCORR); _,_,_,(x,y)=cv2.minMaxLoc(R)
    Ap=np.zeros_like(Bp); Ap[y:y+A.shape[0],x:x+A.shape[1]]=A; Ad=cv2.dilate(Ap,np.ones((2*tol+1,)*2,np.uint8))
    return round(min((Ap&Bd).sum()/Ap.sum(),(Bp&Ad).sum()/Bp.sum()),3)
seen=set()
for m in meta:
    if m['level']!='whole' or max(m['h'],m['w'])<100 or m['area']<3000: continue
    k=(round(m['x0']/15),round(m['y0']/15),round(m['w']/10),round(m['h']/10))
    if k in seen: continue
    seen.add(k); A=mask(m)
    print(m['img'],[m['x0'],m['y0'],m['w'],m['h']],'H',near(A[:,::-1],A),'V',near(A[::-1],A),'R180',near(A[::-1,::-1],A),flush=True)
