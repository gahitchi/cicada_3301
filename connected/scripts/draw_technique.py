# Overnight: drawing technique per piece (stroke width, tone, edge spread) from iddqd pages (pixels = originals, T346 control).
import json, numpy as np, sys
from PIL import Image
from scipy import ndimage as nd
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
J=json.load(open('/mnt/project-files/image-key/results/drawings.json'))
SEC={i:s for s,(a,b) in {1:(17,19),2:(20,24),3:(25,31),4:(32,39),5:(40,43),6:(44,49),7:(50,56),8:(57,70),9:(71,72),10:(73,73),11:(74,74)}.items() for i in range(a,b+1)}
cache={}
def page(f):
    if f not in cache: cache[f]=np.asarray(Image.open(D+'%02d.jpg'%f).convert('RGB')).astype(int)
    return cache[f]
def measure(f,x0,y0,w,h):
    a=page(f)[y0:y0+h, x0:x0+w]; g=a.min(2)
    red=(a[:,:,0]-a[:,:,1]>60)
    ink=(g<128)&~red
    if ink.sum()<200: return None
    dt=nd.distance_transform_edt(ink)
    ridge=(dt>=nd.maximum_filter(dt,size=3))&ink
    sw=2*np.median(dt[ridge])
    edge=ink^nd.binary_erosion(ink)
    mid=((g>=64)&(g<192)&~red).sum()
    grey=((g>=128)&(g<225)&~red).sum()
    return dict(px=int(ink.sum()),stroke=round(float(sw),2),dark=int(np.median(g[ink])),edge_spread=round(mid/max(1,edge.sum()),2),grey_ratio=round(grey/ink.sum(),2))
rows=[]
for x in J:
    m=measure(x['img'],x['x0'],x['y0'],x['w'],x['h'])
    if m: rows.append((x['img'],SEC.get(x['img']),x['name'],m))
# LP1 and extra pieces (boxes from TRANSFORM_GRAPH / earlier checks)
extra=[(5,957,1605,482,170,'LP1 winged cicada'),(14,0,3142,2400,457,'LP1 lying man band'),(16,0,3142,2400,457,'LP1 lying man band'),
       (1,0,288,560,3150,'LP1 img1 left frame'),(3,0,4,560,3470,'LP1 img3 left tree arch'),(10,0,164,560,3376,'LP1 img10 left women'),(6,520,590,45,2670,'LP1 img6 tablet edge')]
for f,x0,y0,w,h,nm in extra:
    m=measure(f,x0,y0,w,h)
    if m: rows.append((f,'LP1',nm,m))
for r in sorted(rows,key=lambda r:r[0]): print(r[0],r[1],r[2],r[3])
json.dump(rows,open('/mnt/project-files/connected/results_draw_technique.json','w'),indent=0,default=str)
