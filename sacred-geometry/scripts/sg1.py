# SG1: classic sacred-geometry measures on LP2 figures and layout. Raw values; internal checks use random points/positions.
import numpy as np, csv, re, os, itertools as it
from PIL import Image
rng=np.random.default_rng(1)
PHI=(1+5**.5)/2
CROPS='/mnt/project-files/image-key/crops/'
# --- 1. five-dot figure: all 45 ratios of the 10 distances, all 30 triangle angles
five={24:[(1297,2867),(1528,2937),(797,3106),(1480,3128),(993,3167)]}
TARGET_R={'phi':PHI,'sqrt2':2**.5,'sqrt3':3**.5,'2':2.0,'phi^2':PHI**2}
TARGET_A=[30,36,45,54,60,72,90,108,120]
def measures(P):
    d={(a,b):np.hypot(*(P[a]-P[b])) for a,b in it.combinations(range(5),2)}
    D=np.array(list(d.values())); R=[x/y for x,y in it.permutations(D,2) if x>y]
    A=[]
    for t in it.combinations(range(5),3):
        for j in range(3):
            a,b,c=P[t[j]],P[t[(j+1)%3]],P[t[(j+2)%3]]; u,v=b-a,c-a
            A.append(np.degrees(np.arccos(np.clip(u@v/np.linalg.norm(u)/np.linalg.norm(v),-1,1))))
    return d,np.array(R),np.array(A)
def hits(R,A):
    hr={k:int((abs(R-v)<0.01).sum()) for k,v in TARGET_R.items()}
    ha=int(sum((abs(A-t)<1).sum() for t in TARGET_A)); return hr,ha
P=np.array(five[24],float); d,R,A=measures(P); hr,ha=hits(R,A)
print('== five dots img 24 (40, 73 are exact flips)')
lab='ABCDE'
for (a,b),v in sorted(d.items(),key=lambda x:x[1]): print(f'  {lab[a]}{lab[b]} {v:.1f}')
print('  dots', {lab[i]:tuple(P[i].astype(int)) for i in range(5)})
print('  triangle angles', np.round(np.sort(A),1).tolist())
print('  ratio hits (+-0.01):',hr,' angle hits (+-1 deg of 30,36,45,54,60,72,90,108,120):',ha)
for k,v in TARGET_R.items():
    for (p,q),x in d.items():
        for (r,s),y in d.items():
            if x>y and abs(x/y-v)<0.01: print(f'   {k}: {lab[p]}{lab[q]}/{lab[r]}{lab[s]} = {x/y:.4f}')
lo,hi=P.min(0),P.max(0); RH=[];AH=[]
for _ in range(1000):
    Q=rng.uniform(lo,hi,(5,2)); _,r,a=measures(Q); h1,h2=hits(r,a); RH.append(sum(h1.values())); AH.append(h2)
print('  1000 random 5-point sets in the same box: ratio hits median',int(np.median(RH)),'range',min(RH),max(RH),'| angle hits median',int(np.median(AH)),'range',min(AH),max(AH),
      '| sets with >= real ratio hits',sum(x>=sum(hr.values()) for x in RH),'with >= real angle hits',sum(x>=ha for x in AH))
# --- 2. page and text block proportions
print('== page 2400 x 3600: height/width', 3600/2400)
L=[r for r in csv.DictReader(open('/mnt/project-files/atomic/lines.csv')) if int(r['img'])>=17 and r['x_start'] and r['x_end_img'] and r['y']]
pages={}
for r in L:
    pages.setdefault(int(r['img']),[]).append(r)
rat=[]
for i,ls in sorted(pages.items()):
    if len(ls)<10: continue
    x0=min(int(float(r['x_start'])) for r in ls); x1=max(int(float(r['x_end_img'])) for r in ls); y0=min(int(float(r['y'])) for r in ls); y1=max(int(float(r['y'])) for r in ls)
    rat.append((i,x0,x1,y0,y1,len(ls)))
a=np.array([r[1:5] for r in rat])
print('  pages with >=10 lines:',len(rat),' left x median',int(np.median(a[:,0])),' right x median',int(np.median(a[:,1])),' first baseline median',int(np.median(a[:,2])),' last baseline median',int(np.median(a[:,3])))
w=a[:,1]-a[:,0]; h=a[:,3]-a[:,2]
print('  text block (baseline to baseline) h/w median',round(float(np.median(h/w)),3),'range',round(float((h/w).min()),3),round(float((h/w).max()),3))
print('  margins: left',int(np.median(a[:,0])),'right',2400-int(np.median(a[:,1])),'top',int(np.median(a[:,2])),'bottom',3600-int(np.median(a[:,3])))
# --- 3. drawings: h/w and edge positions against golden cuts
cr=[]
for f in sorted(os.listdir(CROPS)):
    m=re.match(r'i(\d+)_y(\d+)_x(\d+)\.png',f)
    if not m: continue
    i,y,x=map(int,m.groups())
    g=np.asarray(Image.open(CROPS+f).convert('L'))<128; ys,xs=np.nonzero(g)
    if len(ys)<50: continue
    cr.append((i,y+ys.min(),y+ys.max(),x+xs.min(),x+xs.max()))
cuts_y=[3600/PHI**2,3600/PHI]; cuts_x=[2400/PHI**2,2400/PHI]
def edgehits(C,tol=10):
    n=0;who=[]
    for (i,ya,yb,xa,xb) in C:
        for v in (ya,yb,(ya+yb)/2):
            if any(abs(v-c)<=tol for c in cuts_y): n+=1;who.append((i,'y',int(v)))
        for v in (xa,xb,(xa+xb)/2):
            if any(abs(v-c)<=tol for c in cuts_x): n+=1;who.append((i,'x',int(v)))
    return n,who
n,who=edgehits(cr)
print('== drawings: %d crops; golden cuts y %s x %s; edge/centre within 10 px of a cut: %d'%(len(cr),[int(c) for c in cuts_y],[int(c) for c in cuts_x],n),who)
N=[]
for _ in range(1000):
    C=[]
    for (i,ya,yb,xa,xb) in cr:
        dy=rng.uniform(0,3600-(yb-ya)); dx=rng.uniform(0,2400-(xb-xa)); C.append((i,dy,dy+yb-ya,dx,dx+xb-xa))
    N.append(edgehits(C)[0])
print('  same crops placed at random: median',int(np.median(N)),'range',min(N),max(N),'runs with >= real',sum(x>=n for x in N))
hw=[(i,round((yb-ya+1)/(xb-xa+1),3)) for (i,ya,yb,xa,xb) in cr if (yb-ya)>100 and (xb-xa)>100]
print('  h/w of crops >100 px both ways:',hw)
for k,v in {'phi':PHI,'phi^2':PHI**2,'phi^3':PHI**3,'1/phi':1/PHI,'sqrt2':2**.5,'sqrt3':3**.5,'1/sqrt3':3**-.5}.items():
    print(f'   near {k} {v:.3f} (+-0.02):',[x for x in hw if abs(x[1]-v)<=0.02])
