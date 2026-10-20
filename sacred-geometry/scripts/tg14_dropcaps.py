# TG14: red drop caps as figures: size, and whether same-rune drop caps are exact copies; drop cap vs body glyph template (scaled)
import sys, csv, numpy as np, cv2, collections
from PIL import Image
from scipy import ndimage as nd
D=sys.argv[1]
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['dropcap']=='True']
G=np.load('/mnt/project-files/atomic/derived/glyph_templates.npz')
def tpl(ch):
    k='u%04x'%ord(ch)
    if k not in G.files: return None
    g=G[k].astype(np.float32); g=(g>0.5*g.max()) if g.max()>1.5 else (g>0.5)
    if g.mean()>0.5: g=~g
    ys,xs=np.nonzero(g); return g[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8)
def near(A,B,tol=3):
    P=10; Bp=cv2.copyMakeBorder(B,P,P,P,P,cv2.BORDER_CONSTANT,0); Bd=cv2.dilate(Bp,np.ones((2*tol+1,)*2,np.uint8))
    if A.shape[0]>Bp.shape[0] or A.shape[1]>Bp.shape[1]: return 0
    Rm=cv2.matchTemplate(Bd.astype(np.float32),A.astype(np.float32),cv2.TM_CCORR); _,_,_,(x,y)=cv2.minMaxLoc(Rm)
    Ap=np.zeros_like(Bp); Ap[y:y+A.shape[0],x:x+A.shape[1]]=A; Ad=cv2.dilate(Ap,np.ones((2*tol+1,)*2,np.uint8))
    return round(min((Ap&Bd).sum()/Ap.sum(),(Bp&Ad).sum()/Bp.sum()),3)
caps=[]
pages={}
for r in R:
    i=int(r['img']); x,y=int(float(r['x'])),int(float(r['y']))
    if i not in pages: pages[i]=np.asarray(Image.open(D+'%02d.jpg'%i).convert('RGB')).astype(int)
    a=pages[i]; red=(a[...,0]-np.minimum(a[...,1],a[...,2])>60)
    win=red[max(0,y-120):y+700,max(0,x-40):x+400]; lab,n=nd.label(nd.binary_closing(win,np.ones((5,5))))
    if n==0: continue
    s=nd.sum(win,lab,range(1,n+1)); k=int(np.argmax(s))+1; sl=nd.find_objects(lab)[k-1]
    m=(lab[sl]==k)&win[sl]; caps.append((i,r['ch'],r['line'],m.astype(np.uint8),(max(0,x-40)+sl[1].start,max(0,y-120)+sl[0].start)))
print('drop caps',len(caps))
for i,ch,ln,m,o in caps: print(f'img {i:2d} line {ln:>2} {ch} box {o} w {m.shape[1]} h {m.shape[0]}')
by=collections.defaultdict(list)
for c in caps: by[c[1]].append(c)
print('--- same rune, different places')
for ch,L in by.items():
    for a in range(len(L)):
        for b in range(a+1,len(L)):
            A,B=L[a][3],L[b][3]; s=B.shape[0]/A.shape[0]
            A2=(cv2.resize(A.astype(np.float32),(B.shape[1],B.shape[0]),interpolation=cv2.INTER_AREA)>0.4).astype(np.uint8)
            print(f'{ch} img {L[a][0]} -> img {L[b][0]}: size ratio h {s:.3f} w {B.shape[1]/A.shape[1]:.3f}, copy score {near(A2,B)}, mirror {near(A2[:,::-1],B)}')
print('--- drop cap vs body glyph template stretched to its box')
for i,ch,ln,m,o in caps:
    t=tpl(ch)
    if t is None: continue
    A=(cv2.resize(t.astype(np.float32),(m.shape[1],m.shape[0]),interpolation=cv2.INTER_AREA)>0.4).astype(np.uint8)
    print(f'img {i} {ch}: template {t.shape[1]}x{t.shape[0]} -> cap {m.shape[1]}x{m.shape[0]} (x{m.shape[1]/t.shape[1]:.2f} wide, x{m.shape[0]/t.shape[0]:.2f} high) score {near(A,m)}')
