import sys; sys.path.insert(0,'/tmp/claude-0')
from lines import analyze
from PIL import Image
out=[]
for img in [int(a) for a in sys.argv[1:]] or range(17,75):
    im=Image.open('lp/%02d.jpg'%img).convert('L'); px=im.load()
    for (a,b,l,r,n,g) in analyze('lp/%02d.jpg'%img):
        if not (95<=b-a<=135): continue
        cols=[any(px[x,y]<128 for y in range(a,b)) for x in range(560,1850)]
        segs=[];inc=False
        for x,c in enumerate(cols):
            if c and not inc: st=x;inc=True
            if not c and inc: inc=False; segs.append((st+560,x+560))
        for k,(x0,x1) in enumerate(segs):
            ys=[y for y in range(a,b) if any(px[x,y]<128 for x in range(x0,x1))]
            top,bot=min(ys),max(ys)
            if bot < a+(b-a)*0.8 and top < a+(b-a)*0.35 and x1-x0<40 and bot-top>20:
                # count sub-strokes (for " vs ')
                strokes=sum(1 for x in range(x0,x1) if px[x,top+5]<128 and px[x-1,top+5]>=128)
                out.append((img,a,x0,x1-x0,bot-top,strokes,k,len(segs)))
for o in out: print('img %d line_y %d x %d w %d h %d strokes %d seg %d/%d'%o)
print(len(out))
