# T404: s7-s9 word-length evenness (V24 lower tail), replication + mechanism + controls. See PREREG.md.
import csv,collections,numpy as np
A='/mnt/project-files/atomic/'; rng=np.random.default_rng(404); N=2000; W=24
rows=list(csv.DictReader(open(A+'runes.csv')))
def words(cond,plain=False):
    D=collections.OrderedDict()
    for r in rows:
        if r['kind']!='rune' or not cond(int(r['img'])): continue
        if plain and r['plain_value']=='': continue
        k=(r['segment'],r['word_gid'])
        if k not in D: D[k]=[0,int(r['img']),int(r['line_gid'])]
        D[k][0]+=1
    v=np.array(list(D.values())); seg=np.array([int(k[0]) for k in D])
    return v[:,0].astype(float),seg,v[:,1],v[:,2]
def V(x,g):
    m=[]
    for s in np.unique(g):
        xs=x[g==s]; mu=xs.mean()
        m+=[xs[i:i+W].mean()-mu for i in range(0,len(xs)-W+1,W)]
    return np.var(m)
def shuf(x,grp):
    y=x.copy()
    for s in np.unique(grp):
        i=np.nonzero(grp==s)[0]; y[i]=y[rng.permutation(i)]
    return y
def low(x,seg,grp=None,n=N):
    grp=seg if grp is None else grp; r=V(x,seg)
    nl=np.array([V(shuf(x,grp),seg) for _ in range(n)]); return r,np.median(nl),int((nl<=r).sum()),n
def show(nm,o): print(f'{nm}: V24 {o[0]:.4f} null med {o[1]:.4f}, shuffles <= real {o[2]}/{o[3]}')
x,seg,img,line=words(lambda g:50<=g<=72)
print('s7-s9 words',len(x))
show('whole s7-s9 (seg null)',low(x,seg))
# replication split at page boundary nearest word midpoint
mid=len(x)/2; bounds=[i for i in range(1,len(x)) if img[i]!=img[i-1]]
c=min(bounds,key=lambda b:abs(b-mid)); print('cut at word',c,'img',img[c],'(H1 img 50-%d, H2 img %d-72)'%(img[c-1],img[c]))
show('H1',low(x[:c],seg[:c])); show('H2',low(x[c:],seg[c:]))
m=seg<=14; show('s7 (seg13-14)',low(x[m],seg[m])); show('s8-s9 (seg15)',low(x[~m],seg[~m]))
# mechanism: within-page, within-line nulls (group also split by segment)
show('null inside page',low(x,seg,seg*1000+img)); show('null inside line',low(x,seg,seg*100000+line))
# controls
x1,s1,_,_=words(lambda g:g<=16 or g>=73,True); show('LP1 plaintext',low(x1,s1))
x6,s6,_,_=words(lambda g:17<=g<=49); show('LP2 s1-s6',low(x6,s6))
# planted even dealing on LP1 tiled to s7-s9 size
n=len(x); xt=np.tile(x1,int(np.ceil(n/len(x1))))[:n]; st=np.zeros(n,int)
def plant(f):
    y=rng.permutation(xt).copy()  # start from shuffled text (scrambled like LP2)
    blocks=[np.arange(i,i+W) for i in range(0,n-W+1,W)]
    pick=[b for b in blocks if rng.random()<f]
    if len(pick)>1:
        idx=np.concatenate(pick); vals=np.sort(y[idx])[::-1]; k=len(pick); out=[[] for _ in range(k)]
        for j,v in enumerate(vals): out[(j if (j//k)%2==0 else -j-1)%k].append(v)   # snake deal
        for b,o in zip(pick,out): y[b]=rng.permutation(o)
    return y
for f in (0.25,0.5):
    hits=sum(low(plant(f),st,n=300)[2]<=15 for _ in range(20)); print(f'planted f={f}: detected (<=15/300) {hits}/20')
hits=sum(low(rng.permutation(xt),st,n=300)[2]<=15 for _ in range(20)); print(f'planted f=0 (plain shuffle): {hits}/20')
