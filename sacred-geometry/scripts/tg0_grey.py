# TG0: light-grey ink (min channel 150-235, not red) on every page, counted in connected regions >= 2000 px after 5 px closing
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
D=sys.argv[1]
for i in range(75):
    a=np.asarray(Image.open(D+'%02d.jpg'%i).convert('RGB')).astype(int); m=a.min(2); sat=a.max(2)-m
    g=(m>150)&(m<235)&(sat<40)
    # drop anti-alias fringes: grey not within 3 px of dark ink
    dark=nd.binary_dilation(m<150,np.ones((7,7)))
    g&=~dark
    lab,n=nd.label(nd.binary_closing(g,np.ones((5,5))))
    if n==0: continue
    s=nd.sum(g,lab,range(1,n+1)); big=[k for k in range(n) if s[k]>=2000]
    if big:
        sl=nd.find_objects(lab)
        print(i,'grey regions',len(big),'grey px',int(s[big].sum()),[ (sl[k][1].start,sl[k][0].start,sl[k][1].stop-sl[k][1].start,sl[k][0].stop-sl[k][0].start,int(s[k])) for k in big][:6],flush=True)
