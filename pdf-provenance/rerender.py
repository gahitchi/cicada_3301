import jpeglib, numpy as np, sys, os
from PIL import Image
def test(p, thr=128):
    d=jpeglib.read_dct(p); Y=d.Y; qt=d.qt[0]
    im=Image.open(p)
    L=im.convert('L') if im.mode!='L' else im
    B=L.point(lambda v:255 if v>=thr else 0)
    tmp='/tmp/claude-0/dct/_rr.jpg'
    # gs path: RGB render -> libjpeg Y; binary black/white gives Y 0/255 as well
    B.save(tmp,qtables=[list(map(int,qt.ravel()))],subsampling=0)
    Y2=jpeglib.read_dct(tmp).Y
    eq=(Y==Y2); blk=eq.all(axis=(2,3))
    return eq.mean(), blk.mean(), (~blk).sum()
if __name__=='__main__':
    for p in sys.argv[1:]:
        a,b,n=test(p); print(os.path.basename(p),'coef match %.5f'%a,'block match %.5f'%b,'mismatched blocks',n)

def full(p):
    d=jpeglib.read_dct(p); Y=d.Y; qt=d.qt[0]
    im=Image.open(p); L=im.convert('L') if im.mode!='L' else im
    B=L.point(lambda v:255 if v>=128 else 0)
    tmp='/tmp/claude-0/dct/_rr.jpg'
    B.save(tmp,qtables=[list(map(int,qt.ravel()))],subsampling=0)
    Y2=jpeglib.read_dct(tmp).Y
    bad=~(Y==Y2).all(axis=(2,3))
    return bad
