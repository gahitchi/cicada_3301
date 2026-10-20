"""T288a: 2D Fourier of each LP2 page image (img 17-72). Peaks of the power spectrum, in pixels per cycle."""
import numpy as np, json
from PIL import Image
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
out=[]
for img in range(17,73):
    a=np.asarray(Image.open(D+'%02d.jpg'%img).convert('L').resize((600,900),Image.BILINEAR)).astype(float)
    ink=255-a; ink-=ink.mean()
    ink*=np.outer(np.hanning(900),np.hanning(600))
    P=np.abs(np.fft.fftshift(np.fft.fft2(ink)))**2
    cy,cx=450,300; P[cy-2:cy+3,cx-2:cx+3]=0
    # top 6 peaks, local maxima, half-plane (fy>0 or fy==0,fx>0)
    from scipy.ndimage import maximum_filter
    m=(P==maximum_filter(P,size=7))
    ys,xs=np.where(m); vals=P[ys,xs]
    keep=[(v,y-cy,x-cx) for v,y,x in zip(vals,ys,xs) if (y-cy>0 or (y==cy and x>cx))]
    keep.sort(reverse=True); tot=P.sum()/2
    pk=[]
    for v,fy,fx in keep[:6]:
        # period in full-resolution pixels (x4) along each axis
        py=round(900*4/fy,1) if fy else None; px=round(600*4/fx,1) if fx else None
        pk.append(dict(fy=int(fy),fx=int(fx),period_y_px=py,period_x_px=px,power_share_rank=len(pk)+1))
    out.append(dict(img=img,peaks=pk))
    print(img,[(p['fy'],p['fx'],p['period_y_px'],p['period_x_px']) for p in pk])
json.dump(out,open('/mnt/project-files/fourier/t288_page_peaks.json','w'),indent=0)
