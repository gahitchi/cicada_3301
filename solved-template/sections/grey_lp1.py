# T346b: grey ink per LP2 page = mid-tone pixels (brightness 120-230, colour spread <25) with no dark pixel (<100) within 4 px (so not antialiasing round black ink)
import numpy as np
from PIL import Image
from scipy import ndimage
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
for i in list(range(0,17))+[31,39,49,72,71]:
    a=np.asarray(Image.open(D+f'{i:02d}.jpg').convert('RGB')).astype(int); v=a.mean(2); sat=a.max(2)-a.min(2)
    paper=np.median(v)
    dark=ndimage.binary_dilation(v<100,iterations=4)
    g=(v>=120)&(v<min(230,paper-12))&(sat<25)&~dark
    lab,n=ndimage.label(g); sizes=ndimage.sum(g,lab,range(1,n+1)) if n else np.array([])
    big=int((sizes>=200).sum()); px=int(sizes[sizes>=200].sum()) if n else 0
    if px>2000:
        ys,xs=np.where(np.isin(lab,np.where(sizes>=200)[0]+1)); print(f'img {i}: paper {paper:.0f}, grey px in blobs>=200: {px}, blobs {big}, mean tone {v[ys,xs].mean():.0f}, bbox x {xs.min()}-{xs.max()} y {ys.min()}-{ys.max()}')
    else: print(f'img {i}: paper {paper:.0f}, grey px {px}')
