# T346: grey ink check in RGB from the extracted originals: img 72 tree box, img 49 tree box, controls (img 39 grey band, a black-only drawing, a plain text page)
import sys, numpy as np
from PIL import Image
D='/tmp/claude-0/-home-claude/8fed55f4-3109-5b55-9d54-769a168a427f/scratchpad/lp/scream314/assets/2014/liber-primus-complete/'
def box(i,x,y,w,h,label):
    a=np.asarray(Image.open(D+f'{i}.jpg').convert('RGB')).astype(int)[y:y+h,x:x+w]
    v=a.mean(2); sat=a.max(2)-a.min(2)
    paper=np.median(v)
    hist=[int(((v>=lo)&(v<hi)).sum()) for lo,hi in ((0,60),(60,120),(120,180),(180,220),(220,256))]
    print(f'img {i} {label} box ({x},{y},{w}x{h}): paper median {paper:.0f}; pixels by brightness 0-60 {hist[0]}, 60-120 {hist[1]}, 120-180 {hist[2]}, 180-220 {hist[3]}, 220+ {hist[4]}; colour spread>40: {int((sat>40).sum())}')
box(72,697,1466,1006,984,'tree (survey N2)')
box(49,741,2181,int(1006*0.94),int(984*0.94),'tree (survey N2)')
box(39,0,3149,2400,449,'grey corpse band (R14 grey)')
box(71,697,1466,1006,984,'same box, img 71 (control)')
box(70,697,1466,1006,984,'same box, img 70 (control)')
for i in (45,46,47,48,50,57,60,65,68,69,70,71,72):
    a=np.asarray(Image.open(D+f'{i}.jpg').convert('RGB')).astype(int); v=a.mean(2)
    print(f'img {i}: whole-page pixels 60-180 brightness {int(((v>=60)&(v<180)).sum())}, 0-60 {int((v<60).sum())}')
