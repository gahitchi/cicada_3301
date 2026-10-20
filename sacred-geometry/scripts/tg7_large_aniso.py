# TG7: large pieces (longest side >= 250 px), unique per bitmap, every pair: 4 flips (I,H,V,R180) and 4 quarter-turn variants,
# with independent x and y scale (stretch allowed). Coarse grid at 1/4 resolution, then the best refined at full resolution.
import sys, json, numpy as np, cv2, itertools as it
OUT=sys.argv[1]
meta=json.load(open(OUT+'/pieces.json')); _z=np.load(OUT+'/pieces.npz'); Z={k:_z[k] for k in _z.files}
def mask(m): return np.unpackbits(Z[m['key']])[:m['h']*m['w']].reshape(m['h'],m['w']).astype(np.uint8)
OPS={'I':lambda a:a,'H':lambda a:a[:,::-1],'V':lambda a:a[::-1],'R180':lambda a:a[::-1,::-1],'R90':lambda a:np.rot90(a,-1),'R270':lambda a:np.rot90(a,1),'T':lambda a:a.T,'AT':lambda a:np.rot90(a,2).T}
big=[m for m in meta if m['level']=='whole' and max(m['h'],m['w'])>=250]
# unique bitmaps: drop later copies at the same place with same size/area
U=[];seen=set()
for m in big:
    k=(round(m['x0']/15),round(m['y0']/15),round(m['w']/10),round(m['h']/10),round(m['area']/500))
    if k in seen: continue
    seen.add(k);U.append(m)
print('large pieces',len(big),'unique',len(U),flush=True)
def fit(A,B,tol=2):
    # A resized to B's box exactly; best shift +-6 px; symmetric near-share
    Bd=cv2.dilate(B,np.ones((2*tol+1,)*2,np.uint8)); best=(0,0,0)
    P=6; Bp=cv2.copyMakeBorder(Bd,P,P,P,P,cv2.BORDER_CONSTANT,0)
    R=cv2.matchTemplate(Bp.astype(np.float32),A.astype(np.float32),cv2.TM_CCORR); _,_,_,(x,y)=cv2.minMaxLoc(R)
    Ap=np.zeros_like(Bp); Ap[y:y+A.shape[0],x:x+A.shape[1]]=A; Ad=cv2.dilate(Ap,np.ones((2*tol+1,)*2,np.uint8))
    Bq=cv2.copyMakeBorder(B,P,P,P,P,cv2.BORDER_CONSTANT,0)
    fa=(Ap&Bp).sum()/max(1,Ap.sum()); fb=(Bq&Ad).sum()/max(1,Bq.sum()); return min(fa,fb),fa,fb
rows=[]
M={m['key']:mask(m) for m in U}
for a,b in it.combinations(U,2):
    A0,B=M[a['key']],M[b['key']]
    best=None
    for op,f in OPS.items():
        A1=f(A0)
        sx,sy=B.shape[1]/A1.shape[1],B.shape[0]/A1.shape[0]
        if not (0.2<sx<5 and 0.2<sy<5): continue
        # resize A to B's box (this is the stretch), quarter resolution first
        q=4
        Aq=(cv2.resize(A1.astype(np.float32),(max(1,B.shape[1]//q),max(1,B.shape[0]//q)),interpolation=cv2.INTER_AREA)>0.25).astype(np.uint8)
        Bq=(cv2.resize(B.astype(np.float32),(max(1,B.shape[1]//q),max(1,B.shape[0]//q)),interpolation=cv2.INTER_AREA)>0.25).astype(np.uint8)
        s=fit(Aq,Bq,1)
        if best is None or s[0]>best[0]: best=(s[0],op,round(sx,3),round(sy,3))
    if best is None: continue
    rows.append(dict(a=a['key'],b=b['key'],img_a=a['img'],img_b=b['img'],box_a=[a['x0'],a['y0'],a['w'],a['h']],box_b=[b['x0'],b['y0'],b['w'],b['h']],score=round(float(best[0]),3),op=best[1],sx=best[2],sy=best[3]))
rows.sort(key=lambda r:-r['score']); json.dump(rows,open(OUT+'/matches_large_aniso.json','w'))
for r in rows[:70]: print(r['score'],r['op'],r['sx'],r['sy'],r['img_a'],r['box_a'],'->',r['img_b'],r['box_b'])
