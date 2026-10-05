import csv,collections,numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
v=np.array([int(r['value']) for r in R]); n=len(v)
img=np.array([int(r['img']) for r in R]); line=[(r['img'],r['line']) for r in R]
col=np.array([int(r['col']) for r in R])
lmax=collections.defaultdict(int)
for k,r in enumerate(R): lmax[line[k]]=max(lmax[line[k]],int(r['col']))
W=collections.OrderedDict()
for k,r in enumerate(R): W.setdefault(r['word_gid'],[]).append(k)
st=np.array([w[0] for w in W.values()]); ln=np.array([len(w) for w in W.values()])
def cls(d):
    c=collections.Counter()
    for s,L in zip(st,ln):
        a=s+d
        if L<6 or a<0 or a+L>n: continue
        for j in range(a,a+L-5):
            if v[j]==v[j+5]:
                c['L'+('6' if L==6 else '7' if L==7 else '8' if L==8 else '9+')]+=1
                c['crossline' if line[j]!=line[j+5] else 'sameline']+=1
                t=col[j]/max(lmax[line[j]],1); c['col '+('1st' if t<1/3 else '2nd' if t<2/3 else '3rd')+' third']+=1
                c['pos '+('start' if j==a else 'end' if j+5==a+L-1 else 'inner')]+=1
                c['half '+('A' if img[j]<=44 else 'B')]+=1
    return c
real=cls(0); sh=[cls(d) for d in list(range(-40,0))+list(range(1,41))]
for k in sorted(set(real)|set().union(*sh)):
    xs=np.array([s[k] for s in sh]); print(f"{k:16s} real {real[k]:3d} med {np.median(xs):5.1f} >= {(xs>=real[k]).sum():2d} <= {(xs<=real[k]).sum():2d}")
# share of cross-line pairs among all echo pairs: real vs shifts; and by half
fr=np.array([s['crossline']/max(s['crossline']+s['sameline'],1) for s in sh]); fr0=real['crossline']/104
print('crossline share real',round(fr0,3),'shift med',round(np.median(fr),3),'>=',(fr>=fr0).sum())
def half(d,h):
    c=collections.Counter()
    for s,L in zip(st,ln):
        a=s+d
        if L<6 or a<0 or a+L>n: continue
        for j in range(a,a+L-5):
            if v[j]==v[j+5] and (img[j]<=44)==(h=='A'): c['x' if line[j]!=line[j+5] else 's']+=1
    return c
for h in 'AB':
    r=half(0,h); S=[half(d,h) for d in list(range(-40,0))+list(range(1,41))]; xs=np.array([s['x'] for s in S])
    print(h,'crossline real',r['x'],'med',np.median(xs),'>=',(xs>=r['x']).sum(),' sameline',r['s'],'med',np.median([s['s'] for s in S]))
