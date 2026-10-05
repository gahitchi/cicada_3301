# T319: section first/last pages as layout templates; pairwise operation between matching pages
import csv, glob, re, numpy as np
from PIL import Image
A='/mnt/project-files/atomic/'
L=list(csv.DictReader(open(A+'lines.csv'))); M=[m for m in csv.DictReader(open(A+'marks.csv')) if m['kind']=='grid']
R=[r for r in csv.DictReader(open(A+'runes.csv')) if r['dropcap']=='True']
W={11:'c a c',13:'b a b',10:'c b c',23:'b a a a b'}
sec={1:(17,19,'P'),2:(20,24,'M'),3:(25,31,'M'),4:(32,39,'M'),5:(40,43,'P'),6:(44,49,'P'),7:(50,56,'M'),8:(57,70,'M'),9:(71,72,'P'),10:(73,73,'M'),11:(74,74,'P')}
run={17:17,18:17,19:17,20:20,21:20,22:20,23:20,24:24,25:25,26:26,27:27,28:28,29:27,30:30,31:31,41:41,42:42,43:41,50:50,51:51,52:51,53:51,54:51,55:51,56:51}
for i in range(57,73): run[i]=58
crops={}
for f in glob.glob('/mnt/project-files/image-key/crops/*.png'):
    i,y0,x0=map(int,re.findall(r'i(\d+)_y(\d+)_x(\d+)',f)[0])
    if i==73 and y0<1800: continue  # hex text crops
    m=np.asarray(Image.open(f).convert('L'))<128; ys,xs=np.nonzero(m)
    if len(ys)==0 or m.sum()<1500: continue
    crops.setdefault(i,[]).append((x0+xs.min(),y0+ys.min(),x0+xs.max(),y0+ys.max()))
extra={24:[(797-35,2867-35,1528+35,3167+35)],40:[(797-35,508-35,1528+35,808+35)],73:[(874-35,2448-35,1604+35,2748+35)],50:[(767-35,1744-35,1662+35,1744+35)],56:[(1298-17,1693-17,1718+17,1693+17)]}
def side(b): return (b[2]<620 or b[0]>1780)
def pics(i):
    s=set(b for b in crops.get(i,[]) if not side(b))|set(extra.get(i,[])); return sorted(s,key=lambda b:(b[1],b[0]))
def frame(i):
    return 'framed' if (any(side(b) for b in crops.get(i,[])+crops.get(run.get(i,-1),[])) or i in run) else 'unframed'
def page(i):
    ls=[l for l in L if l['img']==str(i)]; ls=[l for l in ls if l['y']]; ys=[int(l['y']) for l in ls]
    g=[m for m in M if m['img']==str(i)]; g.sort(key=lambda m:(int(m['y0']),int(m['x0'])))
    dc=[(int(float(r['x'])),int(float(r['y']))) for r in R if r['img']==str(i)]
    return dict(n=len(ls),y0=min(ys) if ys else None,y1=max(ys) if ys else None,pics=pics(i),orn=[(W.get(int(m['n']),m['n']),'red' if float(m['red'] or 0)>0.5 else 'black',int(m['y0'])) for m in g],dc=dc)
rows=[]
for s,(a,b,k) in sec.items():
    for role,i in (('first',a),('last',b)):
        p=page(i); rows.append((s,k,role,i,p))
        half='A' if i<=44 else ('B' if i<=72 else 'end')
        print(f"s{s} {k} {role} img {i} ({half}) {frame(i)}: lines {p['n']} y {p['y0']}-{p['y1']}; drop caps {p['dc']}; closing ornament {p['orn'][-1] if p['orn'] else None}")
        for bx in p['pics']: print(f"     pic x {bx[0]}-{bx[2]} y {bx[1]}-{bx[3]} centre ({(bx[0]+bx[2])//2},{(bx[1]+bx[3])//2}) size {bx[2]-bx[0]}x{bx[3]-bx[1]}")
print('\n== pairwise matches (same line count and first y within 20 px; pictures compared)')
def cen(b): return np.array([(b[0]+b[2])/2,(b[1]+b[3])/2]); 
def sz(b): return np.array([b[2]-b[0],b[3]-b[1]])
for x in range(len(rows)):
    for y in range(x+1,len(rows)):
        s1,k1,r1,i1,p1=rows[x]; s2,k2,r2,i2,p2=rows[y]
        if i1==i2 or p1['n']!=p2['n'] or p1['y0'] is None or abs(p1['y0']-p2['y0'])>20: continue
        ops=[]
        for b1 in p1['pics']:
            for b2 in p2['pics']:
                c1,c2=cen(b1),cen(b2); r=sz(b2)/np.maximum(sz(b1),1)
                for nm,c in (('copy',c1),('mirror x',np.array([2400-c1[0],c1[1]])),('flip y',np.array([c1[0],3600-c1[1]]))):
                    if np.hypot(*(c-c2))<60: ops.append(f'{nm} d={np.hypot(*(c-c2)):.0f} size ratio {r[0]:.2f}x{r[1]:.2f}')
        print(f"s{s1}{k1} {r1} img{i1} ~ s{s2}{k2} {r2} img{i2}: lines {p1['n']}, y0 {p1['y0']}/{p2['y0']}; picture ops {ops if ops else 'none'}")
