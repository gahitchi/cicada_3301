import csv,numpy as np,collections
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['x']]
byimg=collections.defaultdict(list)
for r in R: byimg[int(r['img'])].append(r)
F={24:[(1297,2867),(1528,2937),(797,3106),(1480,3128),(993,3167)],40:[(993,508),(1480,547),(797,569),(1528,738),(1297,808)],73:[(1104,2448),(874,2517),(1604,2687),(922,2708),(1408,2748)],50:[(767,1744),(1184,1744),(1662,1744)]}
def rot(p,k,c=(1200,1800)):
    x,y=p[0]-c[0],p[1]-c[1]
    for _ in range(k): x,y=-y,x
    return (x+c[0],y+c[1])
def under(img,pt,tol=40):
    best=None
    for r in byimg[img]:
        cx=float(r['x'])+20; cy=float(r['y'])-30
        d=abs(cx-pt[0])+abs(cy-pt[1])
        if d<tol*2 and (best is None or d<best[0]): best=(d,r)
    return best[1] if best else None
for f,pts in F.items():
    for img in [1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,73,74]:
        s=[]
        for k in range(4):
            for p in pts:
                r=under(img,rot(p,k)); s.append(r['plain_latin'] if r else '.')
        hit=sum(c!='.' for c in s)
        if hit>=5: print('fig',f,'img',img,'turns 0/90/180/270:',' | '.join(''.join(s[k*len(pts):(k+1)*len(pts)]) for k in range(4)))
