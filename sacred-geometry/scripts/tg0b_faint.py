# TG0b: very faint ink (min channel 225-250, low saturation) away from darker ink: any hidden background drawings?
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
D=sys.argv[1]
for i in range(75):
    a=np.asarray(Image.open(D+'%02d.jpg'%i).convert('RGB')).astype(int); m=a.min(2); sat=a.max(2)-m
    g=(m>=225)&(m<=250)&(sat<30)&~nd.binary_dilation(m<225,np.ones((9,9)))
    lab,n=nd.label(nd.binary_closing(g,np.ones((7,7))))
    if n==0: continue
    s=nd.sum(g,lab,range(1,n+1)); big=np.nonzero(s>=3000)[0]
    if len(big): sl=nd.find_objects(lab); print(i,[(sl[k][1].start,sl[k][0].start,sl[k][1].stop-sl[k][1].start,sl[k][0].stop-sl[k][0].start,int(s[k])) for k in big][:5],flush=True)
