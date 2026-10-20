# TG13: edge softness of the three-dot rows (img 50 full size, img 56 at 0.47): radial profile, 10-90 % rise in px
import sys, numpy as np
from PIL import Image
D=sys.argv[1]
def edge(i,cx,cy,R):
    g=np.asarray(Image.open(D+'%02d.jpg'%i).convert('L')).astype(float)
    ys,xs=np.mgrid[cy-R:cy+R,cx-R:cx+R]; v=g[cy-R:cy+R,cx-R:cx+R].ravel(); d=np.hypot(ys-cy,xs-cx).ravel()
    bins=np.arange(0,R,1.0); prof=np.array([v[(d>=b)&(d<b+1)].mean() if ((d>=b)&(d<b+1)).any() else np.nan for b in bins]); ok=~np.isnan(prof); bins,prof=bins[ok],prof[ok]; lo,hi=prof[:3].mean(),prof[-6:].mean()
    f=lambda t: float(np.interp(lo+t*(hi-lo),np.maximum.accumulate(prof),bins))
    return round(f(0.9)-f(0.1),2), round(f(0.5),2)
for i,(x,y),R in ((50,(767,1744),70),(50,(1184,1744),70),(50,(1662,1744),70),(56,(1298,1693),35),(56,(1494,1693),35),(56,(1718,1693),35),(24,(1297,2867),70),(40,(993,508),70),(73,(1104,2448),70)):
    w,r=edge(i,x,y,R); print(f'img {i} dot ({x},{y}): radius {r} px, edge 10-90 % {w} px')
