# T341: step-12 per section two ways, and change point under section-order shuffles
import csv, collections, itertools, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
ws=list(W.values()); L=np.array([len(w) for w in ws],float); img=np.array([int(w[0]['img']) for w in ws]); n=len(L)
st=[0,158,413,796,1233,1457,1783,2161,2830,n]
z=(L-L.mean())/L.std(); p=z[:-12]*z[12:]
print('sec  words  pairs inside section | pairs starting in section (may cross into next)')
for s in range(9):
    a,b=st[s],st[s+1]
    inside=p[a:b-12].mean() if b-a>12 else float('nan'); start=p[a:min(b,n-12)].mean()
    print(f's{s+1} {b-a:5d}  {inside:+.3f} ({b-a-12} pairs) | {start:+.3f} ({min(b,n-12)-a} pairs)')
def cp(x):
    q=x[:-12]*x[12:]; c=np.cumsum(q-q.mean()); return int(np.argmax(c))
k=cp(z); print('LP2 change point word',k,'img',img[k],'; nearest section start',min(st,key=lambda b:abs(b-k)),'distance',min(abs(b-k) for b in st))
blocks=[z[st[s]:st[s+1]] for s in range(9)]
res=[];onb=0;on7=0
for perm in itertools.permutations(range(9)):
    if perm==tuple(range(9)): continue
    x=np.concatenate([blocks[i] for i in perm]); k2=cp(x)
    bounds=np.cumsum([0]+[len(blocks[i]) for i in perm]); d=int(min(abs(bounds-k2)))
    res.append(d)
    if d<=104: onb+=1
    j=list(perm).index(6); 
    if abs(bounds[j]-k2)<=104: on7+=1
res=np.array(res); N=len(res)
print(f'{N} section orders: change point within 104 words of some section start {onb}; within 104 words of s7 start {on7}; median distance to nearest start {int(np.median(res))}')
