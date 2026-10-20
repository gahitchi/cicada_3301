"""T289: LP2's own numbers used directly as drawing instructions. Figures -> fourier/t289/*.png, facts -> facts.json"""
import json, numpy as np, pandas as pd
from PIL import Image, ImageDraw
OUT='/mnt/project-files/fourier/t289/'
N=json.load(open(OUT+'numbers.json')); B=np.array(N['base60_values'],float); P=np.array(N['p30'],float)
rng=np.random.default_rng(289)
def canvas(pts,closed=False,dots=False,size=600,title=''):
    pts=np.asarray(pts); x,y=pts.real,pts.imag
    m=40; sx=(size-2*m)/max(np.ptp(x),1e-9); sy=(size-2*m)/max(np.ptp(y),1e-9); s=min(sx,sy)
    X=m+(x-x.min())*s; Y=size-m-(y-y.min())*s
    im=Image.new('RGB',(size,size+24),'white'); d=ImageDraw.Draw(im)
    xy=list(zip(X,Y))
    if dots:
        for a,b in xy: d.ellipse([a-3,b-3,a+3,b+3],fill='black')
    else:
        d.line(xy+([xy[0]] if closed else []),fill='black',width=1)
        d.ellipse([xy[0][0]-4,xy[0][1]-4,xy[0][0]+4,xy[0][1]+4],outline='red')
    d.text((8,size+6),title,fill='black'); return im
def turtle(vals,mod,step=None):
    h=np.cumsum(np.asarray(vals)*2*np.pi/mod); st=np.ones(len(vals)) if step is None else step
    return np.concatenate([[0],np.cumsum(st*np.exp(1j*h))])
def epicycles(vals):
    v=np.asarray(vals); c=v[0::2]+1j*v[1::2]; c=c-c.mean(); n=len(c)
    k=np.arange(n)-n//2; t=np.linspace(0,1,2048,endpoint=False)
    return (c[None,:]*np.exp(2j*np.pi*np.outer(t,k))).sum(1)
def closure(z): return float(abs(z[-1]-z[0])/np.sum(abs(np.diff(z))))
def sym_points(v):
    pts=set(zip(v[0::2].astype(int),v[1::2].astype(int))); M=int(max(v))
    return dict(points=len(pts),mirror_diag=sum((b,a) in pts for a,b in pts),mirror_x=sum((M-a,b) in pts for a,b in pts),
                mirror_y=sum((a,M-b) in pts for a,b in pts),rot180=sum((M-a,M-b) in pts for a,b in pts))
facts={}
for name,v,mod in [('base60',B,256),('p30',P,None)]:
    figs=[]
    pts=v[0::2]+1j*v[1::2]
    figs.append(canvas(pts,dots=True,title=f'{name}: pairs as (x,y) points'))
    figs.append(canvas(pts,title=f'{name}: pairs joined in order'))
    th=2*np.pi*np.arange(len(v))/len(v); figs.append(canvas(v*np.exp(1j*th),closed=True,title=f'{name}: polar, radius = value'))
    md=mod if mod else 360
    tz=turtle(v,md); figs.append(canvas(tz,title=f'{name}: turtle, turn = value x 360/{md}'))
    ez=epicycles(v); figs.append(canvas(ez,closed=True,title=f'{name}: epicycles, pairs as coefficients'))
    side=int(np.sqrt(len(v))); g=(v/v.max()*255).reshape(side,side).astype(np.uint8)
    figs.append(Image.fromarray(255-g).resize((600,600),Image.NEAREST).convert('RGB').crop((0,0,600,624)))
    sheet=Image.new('RGB',(1800,1248),'white')
    for i,f in enumerate(figs): sheet.paste(f,((i%3)*600,(i//3)*624))
    sheet.save(OUT+f'{name}.png')
    # shuffled-order controls for the order-dependent figures (internal steer only)
    sh=[closure(turtle(rng.permutation(v),md)) for _ in range(200)]
    facts[name]=dict(n=len(v),distinct=int(len(set(v))),turtle_end_to_start_over_path=round(closure(tz),4),
                     turtle_shuffles_lower=int(sum(s<=closure(tz) for s in sh)),turtle_net_turn_deg=float(v.sum()*360/md%360),
                     sum=float(v.sum()))
    if name=='base60': facts[name]['point_symmetry']=sym_points(v)
    sp=[sym_points(rng.permutation(v)) for _ in range(200)] if name=='base60' else []
    if sp: facts[name]['point_symmetry_shuffled_max']={k:max(s[k] for s in sp) for k in sp[0]}
# rune-value turtle per section and both halves; word-length turtle
r=pd.read_csv('/mnt/project-files/atomic/runes.csv'); r=r[(r.page>=15)&(r.page<=70)]
w=pd.read_csv('/mnt/project-files/atomic/words.csv'); w=w[(w.page_start>=15)&(w.page_end<=70)]
figs=[]
for lab,d,dw in [('half A img 17-44',r[r.page<=42],w[w.page_end<=42]),('half B img 45-72',r[r.page>=43],w[w.page_start>=43])]:
    tz=turtle(d.value.values,29); figs.append(canvas(tz,title=f'runes {lab}: turn = value x 360/29'))
    facts['runes '+lab]=dict(n=len(d),end_over_path=round(closure(tz),4),shuffles_lower=int(sum(closure(turtle(rng.permutation(d.value.values),29))<=closure(tz) for _ in range(200))))
    wz=turtle(dw.length.values,max(dw.length.max(),1)+1); figs.append(canvas(wz,title=f'word lengths {lab}: turn = len x 360/{dw.length.max()+1}'))
    facts['words '+lab]=dict(n=len(dw),end_over_path=round(closure(wz),4),shuffles_lower=int(sum(closure(turtle(rng.permutation(dw.length.values),dw.length.max()+1))<=closure(wz) for _ in range(200))))
sheet=Image.new('RGB',(1200,1248),'white')
for i,f in enumerate(figs): sheet.paste(f,((i%2)*600,(i//2)*624))
sheet.save(OUT+'streams.png')
json.dump(facts,open(OUT+'facts.json','w'),indent=1); print(json.dumps(facts,indent=1))
