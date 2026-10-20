# TG15: img 44 wing against the separated wing parts of the img 70 cicada and the img 31 mayfly: free rotation (1 deg), mirror, scale fitted to area
import sys, json, numpy as np, cv2
OUT=sys.argv[1]
meta=json.load(open(OUT+'/pieces.json')); _z=np.load(OUT+'/pieces.npz'); Z={k:_z[k] for k in _z.files}
def mask(m): return np.unpackbits(Z[m['key']])[:m['h']*m['w']].reshape(m['h'],m['w']).astype(np.uint8)
def find(img,x,y): return [m for m in meta if m['img']==img and abs(m['x0']-x)<4 and abs(m['y0']-y)<4]
def rot(a,deg):
    h,w=a.shape; M=cv2.getRotationMatrix2D((w/2,h/2),deg,1); c,s=abs(M[0,0]),abs(M[0,1]); nw,nh=int(h*s+w*c)+2,int(h*c+w*s)+2
    M[0,2]+=nw/2-w/2; M[1,2]+=nh/2-h/2; r=cv2.warpAffine(a.astype(np.float32),M,(nw,nh))>0.5; ys,xs=np.nonzero(r); return r[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8)
def near(A,B,tol=3):
    P=30; Bp=cv2.copyMakeBorder(B,P,P,P,P,cv2.BORDER_CONSTANT,0); Bd=cv2.dilate(Bp,np.ones((2*tol+1,)*2,np.uint8))
    if A.shape[0]>Bp.shape[0] or A.shape[1]>Bp.shape[1]: return 0
    R=cv2.matchTemplate(Bd.astype(np.float32),A.astype(np.float32),cv2.TM_CCORR); _,_,_,(x,y)=cv2.minMaxLoc(R)
    Ap=np.zeros_like(Bp); Ap[y:y+A.shape[0],x:x+A.shape[1]]=A; Ad=cv2.dilate(Ap,np.ones((2*tol+1,)*2,np.uint8))
    return min((Ap&Bd).sum()/Ap.sum(),(Bp&Ad).sum()/Bp.sum())
W=mask(find(44,643,514)[0])
parts=[m for m in meta if m['img'] in (70,31,5,74) and m['level']=='part' and m['area']>=1500]+[m for m in meta if m['img'] in (70,31,5) and m['level']=='whole']
for p in parts:
    B=mask(p); best=(0,)
    for mir in (0,1):
        A0=W[:,::-1] if mir else W
        for deg in range(-180,180,2):
            Ar=rot(A0,deg); s=(p['area']/W.sum())**.5
            for f in (0.9,1.0,1.1):
                A=(cv2.resize(Ar.astype(np.float32),None,fx=s*f,fy=s*f,interpolation=cv2.INTER_AREA)>0.3).astype(np.uint8)
                if A.sum()==0: continue
                v=near(A,B)
                if v>best[0]: best=(round(v,3),mir,deg,round(s*f,3))
    print(p['img'],p['level'],[p['x0'],p['y0'],p['w'],p['h']],'best (score, mirrored, deg, scale)',best,flush=True)
