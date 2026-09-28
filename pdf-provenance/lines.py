import sys
from PIL import Image
def analyze(f, verbose=False, x0=560, x1=1850):
    im=Image.open(f).convert('L'); W,H=im.size
    px=im.load()
    # row ink profile
    rows=[sum(1 for x in range(x0,x1,2) if px[x,y]<128) for y in range(H)]
    lines=[];inl=False
    for y,v in enumerate(rows):
        if v>0 and not inl: s=y;inl=True
        if v==0 and inl:
            inl=False
            if y-s>40: lines.append((s,y))
    out=[]
    for (a,b) in lines:
        cols=[any(px[x,y]<128 for y in range(a,b,2)) for x in range(x0,x1)]
        segs=[];inc=False
        for x,c in enumerate(cols):
            if c and not inc: s=x;inc=True
            if not c and inc: inc=False; segs.append((s+x0,x+x0))
        if not segs: continue
        gaps=[segs[i+1][0]-segs[i][1] for i in range(len(segs)-1)]
        out.append((a,b,segs[0][0],segs[-1][1],len(segs),gaps))
    return out
if __name__=='__main__':
    for f in sys.argv[1:]:
        for a,b,l,r,n,g in analyze(f):
            print(f,'y%4d-%4d h%3d L%4d R%4d n%3d'%(a,b,b-a,l,r,n),'gaps',sorted(g)[:6],'..',sorted(g)[-4:])
