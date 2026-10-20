# TG2: all-pairs transform test on drawing pieces. Transforms: the 8 turns/flips of the square (D4) times a uniform scale.
# Score = min(share of A's ink within 2 px of B's ink, share of B's ink within 2 px of A's ink) at the best shift (+-10 px).
import sys, json, numpy as np, cv2, itertools as it
from multiprocessing import Pool
OUT=sys.argv[1]; LEVEL=sys.argv[2] if len(sys.argv)>2 else 'whole'
meta=[m for m in json.load(open(OUT+'/pieces.json'))]
_z=np.load(OUT+'/pieces.npz'); Z={k:_z[k] for k in _z.files}
def mask(m): return np.unpackbits(Z[m['key']])[:m['h']*m['w']].reshape(m['h'],m['w']).astype(np.uint8)
OPS={'I':lambda a:a,'H':lambda a:a[:,::-1],'V':lambda a:a[::-1],'R180':lambda a:a[::-1,::-1],
     'R90':lambda a:np.rot90(a,-1),'R270':lambda a:np.rot90(a,1),'T':lambda a:a.T,'AT':lambda a:np.rot90(a,2).T}
def hu(a):
    h=cv2.HuMoments(cv2.moments(a,True)).ravel()[:6]; return -np.sign(h)*np.log10(np.abs(h)+1e-30)
def score(A,B,tol=2):
    # A, B binary uint8; A already transformed and scaled to about B's size
    P=12; H=max(A.shape[0],B.shape[0])+2*P; W=max(A.shape[1],B.shape[1])+2*P
    Bp=np.zeros((H,W),np.uint8); oy=(H-B.shape[0])//2; ox=(W-B.shape[1])//2; Bp[oy:oy+B.shape[0],ox:ox+B.shape[1]]=B
    Bd=cv2.dilate(Bp,np.ones((2*tol+1,2*tol+1),np.uint8))
    best=(-1,0,0)
    cy=(H-A.shape[0])//2; cx=(W-A.shape[1])//2
    for dy in range(-10,11,2):
        for dx in range(-10,11,2):
            y,x=cy+dy,cx+dx
            if y<0 or x<0 or y+A.shape[0]>H or x+A.shape[1]>W: continue
            s=(A&Bd[y:y+A.shape[0],x:x+A.shape[1]]).sum()
            if s>best[0]: best=(s,dy,dx)
    _,dy,dx=best; y,x=cy+dy,cx+dx
    # refine 1 px
    for ddy in (-1,0,1):
        for ddx in (-1,0,1):
            yy,xx=y+ddy,x+ddx
            if yy<0 or xx<0 or yy+A.shape[0]>H or xx+A.shape[1]>W: continue
            s=(A&Bd[yy:yy+A.shape[0],xx:xx+A.shape[1]]).sum()
            if s>best[0]: best=(s,dy+ddy,dx+ddx); y2,x2=yy,xx
    try: y,x=y2,x2
    except NameError: pass
    Ap=np.zeros((H,W),np.uint8); Ap[y:y+A.shape[0],x:x+A.shape[1]]=A
    Ad=cv2.dilate(Ap,np.ones((2*tol+1,2*tol+1),np.uint8))
    fa=(Ap&Bd).sum()/max(1,Ap.sum()); fb=(Bp&Ad).sum()/max(1,Bp.sum())
    return min(fa,fb),fa,fb,(y-oy,x-ox)
def test(pair):
    i,j=pair; a,b=meta[i],meta[j]; A0,B=mask(a),mask(b); out=[]
    for op,f in OPS.items():
        A1=f(A0); sh=A1.shape
        sy,sx=b['h']/sh[0],b['w']/sh[1]
        if not (0.85<sy/sx<1.18): continue
        s0=(sy*sx)**.5; best=None
        for s in s0*np.array([0.97,0.985,1,1.015,1.03]):
            nh,nw=max(1,round(sh[0]*s)),max(1,round(sh[1]*s))
            A=(cv2.resize(A1.astype(np.float32),(nw,nh),interpolation=cv2.INTER_AREA)>0.35).astype(np.uint8)
            sc=score(A,B)
            if best is None or sc[0]>best[0][0]: best=(sc,s)
        out.append((best[0][0],op,best[1],best[0][1],best[0][2],best[0][3]))
    out.sort(key=lambda x:-x[0])
    return i,j,out[:2]
if __name__=='__main__':
    idx=[k for k,m in enumerate(meta) if m['level']==LEVEL and min(m['h'],m['w'])>=8]
    H={k:hu(mask(meta[k])) for k in idx}
    pairs=[]
    for i,j in it.combinations(idx,2):
        a,b=meta[i],meta[j]
        r=b['area']/a['area']
        if not (1/40<r<40): continue
        s=r**.5; ok=False
        for (h,w) in ((a['h'],a['w']),(a['w'],a['h'])):
            if abs(h*s/b['h']-1)<0.2 and abs(w*s/b['w']-1)<0.2: ok=True
        if not ok: continue
        if np.abs(H[i][:4]-H[j][:4]).max()>0.6: continue
        pairs.append((i,j))
    print(LEVEL,'pieces',len(idx),'candidate pairs',len(pairs),flush=True)
    with Pool(4) as p: res=p.map(test,pairs,chunksize=20)
    rows=[]
    for i,j,out in res:
        for sc,op,s,fa,fb,sh in out[:1]:
            a,b=meta[i],meta[j]
            rows.append(dict(a=a['key'],b=b['key'],img_a=a['img'],img_b=b['img'],box_a=[a['x0'],a['y0'],a['w'],a['h']],box_b=[b['x0'],b['y0'],b['w'],b['h']],
                             op=op,scale=round(float(s),4),score=round(float(sc),4),fa=round(float(fa),4),fb=round(float(fb),4),second=[(round(float(x[0]),3),x[1]) for x in out[1:2]]))
    rows.sort(key=lambda r:-r['score'])
    json.dump(rows,open(OUT+f'/matches_{LEVEL}_r40.json','w'))
    print('pairs scored',len(rows),'score>=0.9:',sum(r['score']>=0.9 for r in rows),'>=0.8:',sum(r['score']>=0.8 for r in rows))
