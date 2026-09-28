import jpeglib, numpy as np, sys
from PIL import Image
def recon(p, red):
    im=np.asarray(Image.open(p).convert('RGB')).astype(int)
    pal=np.array([[255,255,255],[0,0,0],red])
    d=((im[:,:,None,:]-pal[None,None,:,:])**2).sum(-1)
    idx=d.argmin(-1)
    return pal[idx].astype(np.uint8)
def compare(p, red, save=None):
    D=jpeglib.read_dct(p)
    R=recon(p,red)
    tmp='/tmp/claude-0/dct/_rgb.jpg'
    Image.fromarray(R).save(tmp,qtables=[list(map(int,D.qt[0].ravel())),list(map(int,D.qt[1].ravel()))],subsampling=2)
    E=jpeglib.read_dct(tmp)
    by=~(D.Y==E.Y).all(axis=(2,3)); bc=~((D.Cb==E.Cb).all(axis=(2,3))&(D.Cr==E.Cr).all(axis=(2,3)))
    return by,bc
if __name__=='__main__':
    p=sys.argv[1]
    im=np.asarray(Image.open(p).convert('RGB')).astype(int)
    m=(im[:,:,0]>150)&(im[:,:,1]<40)
    print('median red',np.median(im[m],axis=0))
    best=None
    for r in range(170,200,2):
      for g in (0,2,4,6):
        by,bc=compare(p,[r,g,g])
        s=by.sum()+bc.sum()
        if best is None or s<best[0]: best=(s,r,g,by.sum(),bc.sum())
    print(best)
