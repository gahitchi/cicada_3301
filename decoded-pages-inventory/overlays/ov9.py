import csv,numpy as np,collections
from PIL import Image
from scipy import ndimage
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['x'] and r['y']]
byimg=collections.defaultdict(list)
for r in R: byimg[int(r['img'])].append(r)
def artmask(i):
    a=np.asarray(Image.open('gh/%02d.jpg'%i).convert('L'))<128
    m=a.copy()
    # remove text: blank rows of every located line band and the text column where runes sit
    for r in byimg[i]:
        x=int(float(r['x'])); y=int(float(r['y']))
        m[max(0,y-80):y+80, max(0,x-10):x+90]=False
    lab,n=ndimage.label(ndimage.binary_dilation(m,iterations=6))
    sz=ndimage.sum(m,lab,range(1,n+1))
    keep=np.isin(lab,1+np.nonzero(sz>2500)[0])
    return keep&a
arts={}
for i in range(75):
    m=artmask(i)
    inside=m[650:3000,620:1780].sum()
    if inside>3000: arts[i]=m
print('pages with art inside the text column:',sorted(arts))
solved=[i for i in byimg if byimg[i] and byimg[i][0]['solved']=='True']
for a,m in arts.items():
    md=ndimage.binary_dilation(m[::4,::4],iterations=3)
    for t in solved:
        if t==a: continue
        sel=[r for r in sorted(byimg[t],key=lambda r:int(r['rune_gid'])) if md[int(float(r['y'])-30)//4, int(float(r['x'])+20)//4]]
        if len(sel)>=4:
            print('art',a,'over',t,len(sel),''.join(r['plain_latin'] for r in sel))
