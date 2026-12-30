"""T435: room under the text and closing-picture size on section last pages. Run from the repo root."""
import csv
import numpy as np
from PIL import Image
D='external/primary/iddqd/liber-primus__images--full/'
L=list(csv.DictReader(open('atomic/lines.csv')))
ys={}
for l in L:
    if l['y']: ys.setdefault(int(l['img']),[]).append(int(float(l['y'])))
# side frames sit outside these x windows; 39 and 49 have no frame
WIN={19:(610,1790),24:(610,1790),31:(610,1850),39:(0,2400),49:(0,2400),70:(610,1790),72:(610,1790),73:(0,2400),74:(0,2400)}
full=[ys[n][-1] for n in ys if 17<=n<=72 and len(ys[n])==12]
print('12th-line y on 12-line pages:',sorted(set(full)))
BOT=730+11*188+57          # ink bottom of a full page's 12th line (runes span y-57..y+57)
rows=[]
for n,(a,b) in WIN.items():
    g=np.array(Image.open(D+f'{n}.jpg').convert('L'))<200
    last=ys[n][-1]+57
    top=last+15
    sub=g[top:,a:b]
    r=np.where(sub.sum(1)>=3)[0]
    # runs of inked rows, joined over gaps under 60 px
    runs=[]
    for y in r:
        if runs and y-runs[-1][1]<60: runs[-1][1]=y
        else: runs.append([y,y])
    parts=[]
    for y0,y1 in runs:
        c=np.where(sub[y0:y1+1].any(0))[0]
        parts.append((int(y0+top),int(y1+top),int(c[0]+a),int(c[-1]+a)))
    print(n,'lines',len(ys[n]),'last',last,'room',BOT-last,'parts',parts)
