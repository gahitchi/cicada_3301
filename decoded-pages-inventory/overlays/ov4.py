import csv,json,numpy as np,collections
adv=json.load(open('/mnt/project-files/atomic/glyph_metrics.json'))['adv']
C=[r for r in csv.DictReader(open('/mnt/project-files/atomic/chars.csv')) if r['part']=='LP2' and int(r['page'])<=70]
pages=collections.OrderedDict()
for c in C: pages.setdefault(c['page'],[]).append(c)
seqs={}
for p,L in pages.items():
    s=[c['ch'] for c in L if c['ch'] in adv]   # runes, '-', '.'
    seqs[p]=s
runes=[ch for s in seqs.values() for ch in s if ch not in '-.']
rng=np.random.default_rng(1033)
def typeset(seqs):
    out=[] # (value/char, line, colidx, xbin)
    for p,s in seqs.items():
        x=600; line=0; col=0
        for ch in s:
            w=adv[ch]
            if x+w>1800+1: x=600; line+=1; col=0
            if ch not in '-.': out.append((ch,line,col,int((x-600)//40)))
            x+=w; col+=1
    return out
chars=sorted(set(runes)); idx={c:i for i,c in enumerate(chars)}
def stats(out):
    val=np.array([idx[o[0]] for o in out]); line=np.array([o[1] for o in out]); col=np.array([o[2] for o in out]); xb=np.array([o[3] for o in out]).clip(0,29)
    def chi(cell,lab,K):
        T=np.zeros((cell.max()+1,K)); np.add.at(T,(cell,lab),1)
        E=T.sum(1,keepdims=True)*T.sum(0,keepdims=True)/T.sum(); m=E>0
        return ((T-E)**2/np.where(m,E,1))[m].sum()
    g=collections.defaultdict(list)
    for v,l,c in zip(val,line,col): g[(l,c)].append(v)
    ag=sum(max(collections.Counter(x).values()) for x in g.values() if len(x)>=10)
    return chi(xb,val,len(chars)), ag
real=stats(typeset(seqs))
null=[]
for k in range(300):
    perm=list(rng.permutation(runes)); it=iter(perm)
    sh={p:[ch if ch in '-.' else next(it) for ch in s] for p,s in seqs.items()}
    null.append(stats(typeset(sh)))
null=np.array(null)
for j,n in enumerate(['value vs 40px column','grille agreement (line,slot)']):
    print(f'{n}: real {real[j]:.1f} typeset-null {null[:,j].mean():.1f}±{null[:,j].std():.1f} p {(1+(null[:,j]>=real[j]).sum())/301:.3f}')
