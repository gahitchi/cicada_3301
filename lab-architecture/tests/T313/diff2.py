# T313 refined: mask the whole text block (rune extent +-), count art changes, split edge vs interior
import sys, csv, numpy as np
from PIL import Image
from scipy import ndimage as nd
D=sys.argv[1]; OUT='/mnt/project-files/lab-architecture/tests/T313/'
R=list(csv.DictReader(open('/mnt/project-files/atomic/chars.csv')))
def box(img):
    p=[(int(float(r['x'])),int(float(r['y']))) for r in R if r['img']==str(img) and r['x'] and r['y']]
    xs,ys=zip(*p); return min(xs)-90,max(xs)+150,min(ys)-110,max(ys)+90
def load(i): return np.asarray(Image.open(D+'%d.jpg'%i).convert('RGB')).astype(int)
for a,b in [(17,18),(20,21),(25,27),(42,43)]:
    A,B=load(a),load(b); ga,gb=A.mean(2)<128,B.mean(2)<128
    tm=np.zeros(ga.shape,bool)
    for i in (a,b):
        x0,x1,y0,y1=box(i); tm[max(0,y0):y1,max(0,x0):x1]=True
    d=np.abs(A-B).max(2); ch=(d>48)&~tm
    edge=nd.binary_dilation(ga^nd.binary_erosion(ga),iterations=2)|nd.binary_dilation(gb^nd.binary_erosion(gb),iterations=2)
    inner=ch&~edge
    lab,n=nd.label(inner); sz=nd.sum(inner,lab,np.arange(1,n+1)) if n else np.array([])
    ys,xs=np.nonzero(ch)
    print(f'img {a} vs {b}: art ink A {int((ga&~tm).sum())} B {int((gb&~tm).sum())}; changed {int(ch.sum())}; on ink edges {int((ch&edge).sum())}; away from edges {int(inner.sum())} in {n} blobs, largest {int(sz.max()) if n else 0}')
    # where: left vs right of text, top/mid/bottom thirds
    x0,x1,_,_=box(a)
    print('   left of text',int((xs<x0).sum()),' right',int((xs>x1).sum()),' above/below text',int(((xs>=x0)&(xs<=x1)).sum()))
    print('   by height thirds', list(np.histogram(ys,bins=3,range=(0,3600))[0]))
    # A-only vs B-only ink on edges (which copy is fatter)
    print('   ink only in A',int((ga&~gb&~tm).sum()),' only in B',int((gb&~ga&~tm).sum()))
    for s,sl in sorted(zip(sz,nd.find_objects(lab)),key=lambda t:-t[0])[:3]:
        print('   inner blob',int(s),'x',sl[1].start,sl[1].stop,'y',sl[0].start,sl[0].stop)
    vis=np.full(ga.shape+(3,),255,np.uint8); vis[ga&gb&~tm]=(190,190,190); vis[ch&edge]=(255,120,120); vis[inner]=(0,0,255)
    Image.fromarray(vis).save(OUT+f'diff_{a}_vs_{b}.png')
