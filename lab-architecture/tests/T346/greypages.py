# T346b: grey ink per LP2 page = mid-tone pixels (brightness 120-230, colour spread <25) with no dark pixel (<100) within 4 px (so not antialiasing round black ink)
import numpy as np
from PIL import Image
from scipy import ndimage
D='/tmp/claude-0/-home-claude/8fed55f4-3109-5b55-9d54-769a168a427f/scratchpad/lp/scream314/assets/2014/liber-primus-complete/'
for i in range(17,75):
    a=np.asarray(Image.open(D+f'{i}.jpg').convert('RGB')).astype(int); v=a.mean(2); sat=a.max(2)-a.min(2)
    paper=np.median(v)
    dark=ndimage.binary_dilation(v<100,iterations=4)
    g=(v>=120)&(v<min(230,paper-12))&(sat<25)&~dark
    lab,n=ndimage.label(g); sizes=ndimage.sum(g,lab,range(1,n+1)) if n else np.array([])
    big=int((sizes>=200).sum()); px=int(sizes[sizes>=200].sum()) if n else 0
    if px>2000:
        ys,xs=np.where(np.isin(lab,np.where(sizes>=200)[0]+1)); print(f'img {i}: paper {paper:.0f}, grey px in blobs>=200: {px}, blobs {big}, mean tone {v[ys,xs].mean():.0f}, bbox x {xs.min()}-{xs.max()} y {ys.min()}-{ys.max()}')
    else: print(f'img {i}: paper {paper:.0f}, grey px {px}')
