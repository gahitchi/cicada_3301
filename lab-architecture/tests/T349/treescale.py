# T349: exact scale between the grey trees img 72 (outline) and img 49 (blurred): fit scale 0.88-1.00 by correlation of blurred grey masks
import numpy as np
from PIL import Image
from scipy import ndimage
D='/tmp/claude-0/-home-claude/8fed55f4-3109-5b55-9d54-769a168a427f/scratchpad/lp/scream314/assets/2014/liber-primus-complete/'
def grey(i):
    a=np.asarray(Image.open(D+f'{i}.jpg').convert('RGB')).astype(float); v=a.mean(2); sat=a.max(2)-a.min(2)
    dark=ndimage.binary_dilation(v<100,iterations=4); g=(v>=120)&(v<235)&(sat<25)&~dark
    lab,n=ndimage.label(g); s=ndimage.sum(g,lab,range(1,n+1)); keep=np.isin(lab,np.where(s>=200)[0]+1)
    return np.where(keep,255-v,0)
g72=grey(72)[1440:2480,670:1730]; g49=grey(49)[2130:3180,700:1700]
b72=ndimage.gaussian_filter(g72,6); b49=ndimage.gaussian_filter(g49,6)
ys,xs=np.nonzero(g72>0); print('img72 grey bbox h',np.ptp(ys)+1,'w',np.ptp(xs)+1)
ys2,xs2=np.nonzero(g49>0); print('img49 grey bbox h',np.ptp(ys2)+1,'w',np.ptp(xs2)+1,'-> ratio h',round((np.ptp(ys2)+1)/(np.ptp(ys)+1),4),'w',round((np.ptp(xs2)+1)/(np.ptp(xs)+1),4))
from numpy.fft import fft2, ifft2
def ncc(a,b):
    H=max(a.shape[0],b.shape[0])*2; W=max(a.shape[1],b.shape[1])*2
    A=np.zeros((H,W));B=np.zeros((H,W)); A[:a.shape[0],:a.shape[1]]=a-a.mean(); B[:b.shape[0],:b.shape[1]]=b-b.mean()
    c=np.real(ifft2(fft2(A)*np.conj(fft2(B)))); return c.max()/np.sqrt((A**2).sum()*(B**2).sum())
res=[]
for s in np.arange(0.88,1.001,0.005):
    z=ndimage.zoom(b72,s,order=1); res.append((round(s,3),round(float(ncc(b49,z)),4)))
best=max(res,key=lambda t:t[1]); print('scale (72 -> 49), correlation:',res); print('best',best)
