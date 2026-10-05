# T312: drawing key points mapped onto the text grid of the same page (observation; shifted copies as internal check)
import csv, glob, re, json, numpy as np
from PIL import Image
from scipy import ndimage as nd
A='/mnt/project-files/atomic/'; IM='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
L=[r for r in csv.DictReader(open(A+'lines.csv')) if r['located']=='True']
C=[r for r in csv.DictReader(open(A+'chars.csv')) if r['x'] and r['y']]
pts=[]  # (img, x, y, label)
for f in sorted(glob.glob('/mnt/project-files/image-key/crops/*.png')):
    i,y0,x0=map(int,re.findall(r'i(\d+)_y(\d+)_x(\d+)',f)[0])
    if not 17<=i<=74: continue
    m=np.asarray(Image.open(f).convert('L'))<128
    ys,xs=np.nonzero(m)
    if not len(ys): continue
    nm=f.split('/')[-1][:-4]
    for lab,k in [('top',ys.argmin()),('bottom',ys.argmax()),('left',xs.argmin()),('right',xs.argmax())]:
        pts.append((i,x0+int(xs[k]),y0+int(ys[k]),nm+':'+lab))
    pts.append((i,x0+int(xs.mean()),y0+int(ys.mean()),nm+':centre'))
# dot figures (big round dots; relaxed size for img 56)
for i in (24,40,50,56,73):
    g=np.asarray(Image.open(IM+'%02d.jpg'%i).convert('L'))<100
    lab,n=nd.label(g); sz=nd.sum(g,lab,np.arange(1,n+1)); sl=nd.find_objects(lab)
    lo=300 if i==56 else 1500
    for k in np.where((sz>lo)&(sz<8000))[0]:
        s=sl[k]; h=s[0].stop-s[0].start; w=s[1].stop-s[1].start
        if 0.8<h/w<1.25 and sz[k]>0.7*h*w*0.785:
            pts.append((i,s[1].start+w//2,s[0].start+h//2,'dot%d'%i))
def where(i,x,y):
    ls=[l for l in L if l['img']==str(i)]
    if not ls: return 'no text on page',None
    l=min(ls,key=lambda l:abs(int(l['y'])-y)); dy=y-int(l['y'])
    row=f"line {l['line']}"
    cs=[c for c in C if c['img']==str(i) and c['line']==l['line']]
    if abs(dy)>50: return f'gap ({row} dy {dy:+d})',None
    if x<int(l['x_start'])-40: c=cs[0]; side='left margin, row starts'
    elif x>int(l['x_end_img'])+40: c=cs[-1]; side='right margin, row ends'
    else:
        c=min([c for c in cs if int(float(c['x']))<=x+10] or cs[:1],key=lambda c:x-int(float(c['x']))); side='on'
    tag=c['kind']+(' RED' if c['red'] and float(c['red'])>0.5 else '')+(' DROPCAP' if c['dropcap']=='True' else '')
    return f"{side} {tag} '{c['ch']}' ({row})", c
out=[]; cats={}
for p in pts:
    s,c=where(*p[:3]); out.append((p,s))
    k=s.split(' (')[0].split(" '")[0] if c else s.split(' (')[0]; cats[k]=cats.get(k,0)+1
for p,s in out: print(p[0],p[3],p[1],p[2],'->',s)
print('\nREAL categories',sorted(cats.items(),key=lambda t:-t[1]))
# internal check: same points moved by small random offsets on own page
rng=np.random.default_rng(312); tot={}
for r in range(50):
    for i,x,y,_ in pts:
        s,c=where(i,x+int(rng.integers(-150,151)),y+int(rng.integers(-94,95)))
        k=s.split(' (')[0].split(" '")[0] if c else s.split(' (')[0]; tot[k]=tot.get(k,0)+1
print('SHIFTED mean per run',sorted(((k,round(v/50,1)) for k,v in tot.items()),key=lambda t:-t[1]))
