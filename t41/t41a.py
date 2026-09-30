import csv,collections,random,re,sys,math
sys.path.insert(0,'../t37'); import os
_c=os.getcwd(); os.chdir('../t37'); sys.argv=['x']; from lang import runes; os.chdir(_c)
R=sorted([r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['solved']!='True' and r['part']=='LP2'],key=lambda r:int(r['rune_gid']))
S=[int(r['value']) for r in R]
sp=collections.OrderedDict()
for i,r in enumerate(R): sp.setdefault(r['word_gid'],[]).append(i)
sp=list(sp.values())
dr=sum(S[i]==S[i-1] for i in range(1,len(S)))/(len(S)-1); q=1-dr*29
cells=[(j,d) for j in range(6) for d in range(2,8) if sum(len(w)>j+d for w in sp)>=40]
def cellstats(c):
    out=[]
    for j,d in cells:
        cnt=collections.Counter((c[w[j]]-c[w[j+d]])%29 for w in sp if len(w)>j+d)
        out.append(max(cnt.values()) if cnt else 0)
    return out
def synth(r):
    c=[r.randrange(29)]
    while len(c)<len(S):
        v=r.randrange(29)
        if v==c[-1] and r.random()<q: continue
        c.append(v)
    return c
eng=runes(' '.join(re.findall('[a-z]+',open('../corp/gutenberg/chesterton-thursday.txt').read().lower())[2000:30000]),True)
def plant(r):
    K=[r.randrange(29) for _ in range(20)]; out=[0]*len(S); pos=0
    # plaintext: english words re-cut to real word lengths is wrong; instead take english words of matching rune length
    import itertools
    words=re.findall('[a-z]+',open('../corp/gutenberg/chesterton-thursday.txt').read().lower())[2000:60000]
    by=collections.defaultdict(list)
    for w in words:
        x=runes(w,True)
        by[len(x)].append(x)
    ptr=collections.Counter()
    for w in sp:
        L=len(w); lst=by.get(L) or [[r.randrange(29) for _ in range(L)]]
        p=lst[(ptr[L]+r.randrange(1000))%len(lst)]; ptr[L]+=1; o=r.randrange(29)
        for j,i in enumerate(w):
            k=(K[j]+o)%29; x=(p[j]+k)%29
            if i>0 and x==out[i-1] and r.random()<0.81:  # redraw: offset changes for rest of word
                o=r.randrange(29); k=(K[j]+o)%29; x=(p[j]+k)%29
            out[i]=x
    return out
r=random.Random(41); N=int(sys.argv[1]) if len(sys.argv)>1 else 300
nul=[cellstats(synth(r)) for _ in range(N)]
mu=[sum(x[k] for x in nul)/N for k in range(len(cells))]; sd=[max(1e-9,(sum((x[k]-mu[k])**2 for x in nul)/N)**.5) for k in range(len(cells))]
Z=lambda s: sum((s[k]-mu[k])/sd[k] for k in range(len(cells)))
nz=[Z(x) for x in nul]
real=cellstats(S); zr=Z(real)
print('cells',len(cells),'real Z %.1f'%zr,'P %.4f'%((1+sum(z>=zr for z in nz))/(N+1)))
print('per-cell z:',[(cells[k],round((real[k]-mu[k])/sd[k],1)) for k in range(len(cells)) if abs((real[k]-mu[k])/sd[k])>2])
for t in range(3):
    c=plant(r); zc=Z(cellstats(c)); print('control Z %.1f P %.4f'%(zc,(1+sum(z>=zc for z in nz))/(N+1)))
