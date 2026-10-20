# TG12: small LP2 drawing pieces against the 29 rune glyph shapes (atomic glyph templates): 8 turns/flips, scaled to the piece's box
import sys, json, numpy as np, cv2
OUT=sys.argv[1]
meta=json.load(open(OUT+'/pieces.json')); _z=np.load(OUT+'/pieces.npz'); Z={k:_z[k] for k in _z.files}
def mask(m): return np.unpackbits(Z[m['key']])[:m['h']*m['w']].reshape(m['h'],m['w']).astype(np.uint8)
G=np.load('/mnt/project-files/atomic/derived/glyph_templates.npz')
T={}
for k in G.files:
    g=G[k].astype(np.float32); g=(g>0.5*g.max()) if g.max()>1.5 else (g>0.5)
    if g.mean()>0.5: g=~g
    ys,xs=np.nonzero(g)
    if len(ys)<20: continue
    T[chr(int(k[1:],16))]=g[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8)
OPS={'I':lambda a:a,'H':lambda a:a[:,::-1],'V':lambda a:a[::-1],'R180':lambda a:a[::-1,::-1],'R90':lambda a:np.rot90(a,-1),'R270':lambda a:np.rot90(a,1),'T':lambda a:a.T,'AT':lambda a:np.rot90(a,2).T}
def near(A,B,tol=2):
    P=6; Bp=cv2.copyMakeBorder(B,P,P,P,P,cv2.BORDER_CONSTANT,0); Bd=cv2.dilate(Bp,np.ones((2*tol+1,)*2,np.uint8))
    R=cv2.matchTemplate(Bd.astype(np.float32),A.astype(np.float32),cv2.TM_CCORR); _,_,_,(x,y)=cv2.minMaxLoc(R)
    Ap=np.zeros_like(Bp); Ap[y:y+A.shape[0],x:x+A.shape[1]]=A; Ad=cv2.dilate(Ap,np.ones((2*tol+1,)*2,np.uint8))
    return min((Ap&Bd).sum()/max(1,Ap.sum()),(Bp&Ad).sum()/max(1,Bp.sum()))
print('glyph shapes',len(T),''.join(T))
seen=set()
for m in meta:
    if m['img']<17 or m['area']<800 or max(m['h'],m['w'])>450 or min(m['h'],m['w'])<25: continue
    k=(round(m['x0']/15),round(m['y0']/15),round(m['w']/10),round(m['h']/10))
    if k in seen: continue
    seen.add(k); B=mask(m); best=(0,)
    for ch,g in T.items():
        for op,f in OPS.items():
            A=f(g); ar=A.shape[0]/A.shape[1]; br=B.shape[0]/B.shape[1]
            if not (0.8<ar/br<1.25): continue
            A=(cv2.resize(A.astype(np.float32),(B.shape[1],B.shape[0]),interpolation=cv2.INTER_AREA)>0.3).astype(np.uint8)
            s=near(A,B)
            if s>best[0]: best=(round(s,3),ch,op)
    print(m['img'],m['level'],[m['x0'],m['y0'],m['w'],m['h']],best,flush=True)
