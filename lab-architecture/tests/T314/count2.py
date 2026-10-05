# T314b: threshold stability of stipple counts; bar counts of crosses via run profile
import numpy as np
from PIL import Image
from scipy import ndimage as nd
IM='/tmp/claude-0/-home-claude/8fed55f4-3109-5b55-9d54-769a168a427f/scratchpad/lp/scream314/assets/2014/liber-primus-complete/'
def crop(i,y,x,h,w): return np.asarray(Image.open(IM+'%d.jpg'%i).convert('L'))[y:y+h,x:x+w].astype(int)
P=np.asarray(Image.open(IM+'74.jpg').convert('L')).astype(int)
for t in (100,128,160,200):
    m=P[2100:3150,780:1700]<t; lab,n=nd.label(m); sz=nd.sum(m,lab,np.arange(1,n+1))
    print('PARABLE insect area thr',t,'components',n,'>=3px',int((sz>=3).sum()),'>=10px',int((sz>=10).sum()))
# crossbars: rows where ink width > 2x shaft width, grouped
for nm,(i,y,x,h,w,ax) in {'cross17':(17,634,1847,1288,502,0),'cross39':(39,2223,621,403,1130,1)}.items():
    m=crop(i,y,x,h,w)<128; prof=m.sum(1-ax) if ax==0 else m.sum(0)
    shaft=np.median(prof[prof>0]); bars=prof>2*shaft
    lab,n=nd.label(bars); print(nm,'shaft width',int(shaft),'bars',n,[ (s[0].start,s[0].stop) for s in nd.find_objects(lab)])
