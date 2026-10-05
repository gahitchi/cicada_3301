# T313: first-of-run art copy vs later copy, pixel diff outside text (RGB decode of tar originals)
import sys, csv, numpy as np
from PIL import Image
from scipy import ndimage as nd
D=sys.argv[1]; OUT='/mnt/project-files/lab-architecture/tests/T313/'
R=list(csv.DictReader(open('/mnt/project-files/atomic/chars.csv')))
def textmask(img,shape):
    m=np.zeros(shape,bool)
    for r in R:
        if r['img']==str(img) and r['x'] and r['y']:
            x,y=int(float(r['x'])),int(float(r['y']))
            m[max(0,y-80):y+80, max(0,x-20):x+130]=True
    return m
def load(i): return np.asarray(Image.open(D+'%d.jpg'%i).convert('RGB')).astype(int)
for a,b in [(17,18),(20,21),(25,27),(42,43)]:
    A,B=load(a),load(b); g=lambda X:X.mean(2)
    tm=textmask(a,A.shape[:2])|textmask(b,A.shape[:2])
    ink=nd.binary_dilation((g(A)<128)|(g(B)<128),iterations=6)
    d=np.abs(A-B).max(2)
    ch=(d>48)&ink&~tm
    # bounding region of art = ink in both, outside text
    art=((g(A)<128)&(g(B)<128))&~tm
    ys,xs=np.nonzero(ch)
    lab,n=nd.label(nd.binary_dilation(ch,iterations=2))
    sz=nd.sum(ch,lab,np.arange(1,n+1)) if n else []
    big=sorted(zip(sz,nd.find_objects(lab)),key=lambda t:-t[0])[:6]
    # signed shift: does A ink sit left/right/up/down of B ink?
    best=None
    sub=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1)) if len(ys) else None
    if sub:
        ga=(g(A)<128)&~tm; gb=(g(B)<128)&~tm
        for dy in range(-4,5):
            for dx in range(-4,5):
                s=np.roll(np.roll(gb,dy,0),dx,1)
                c=int((ga[sub]^s[sub]).sum())
                if best is None or c<best[0]: best=(c,dy,dx)
        c0=int((ga[sub]^gb[sub]).sum())
    print(f'img {a} vs {b}: changed px {int(ch.sum())}, art ink px {int(art.sum())}, bbox x{xs.min() if len(xs) else "-"}-{xs.max() if len(xs) else "-"} y{ys.min() if len(ys) else "-"}-{ys.max() if len(ys) else "-"}, blobs {n}')
    if sub: print(f'   ink XOR unshifted {c0}, best shift dy={best[1]} dx={best[2]} XOR {best[0]}')
    for s,sl in big: print('   blob',int(s),'px at x',sl[1].start,'-',sl[1].stop,'y',sl[0].start,'-',sl[0].stop)
    # rows/cols profile in thirds
    if len(ys):
        h=np.histogram(ys,bins=6,range=(ys.min(),ys.max()+1))[0]; w=np.histogram(xs,bins=6,range=(xs.min(),xs.max()+1))[0]
        print('   rows(6 bands)',list(h),' cols(6 bands)',list(w))
    vis=np.full(A.shape[:2]+(3,),255,np.uint8); vis[art]=(200,200,200); vis[ch]=(255,0,0); vis[tm&ink]=(230,230,255)
    Image.fromarray(vis).save(OUT+f'diff_{a}_vs_{b}.png')
