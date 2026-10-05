# T354: does the in-word lag-k excess follow the real word boundaries? Keep the stream, move every boundary by d runes (same word lengths), recount in-word equal pairs at lags 2-8.
import csv, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
v=np.array([int(r['value']) for r in R]); n=len(v)
W=collections.OrderedDict()
for k,r in enumerate(R): W.setdefault(r['word_gid'],[]).append(k)
starts=np.array([w[0] for w in W.values()]); lens=np.array([len(w) for w in W.values()])
half=np.array([int(R[w[0]]['img'])<=44 for w in W.values()])
def count(d,lags=range(2,9),mask=None):
    c={k:0 for k in lags}; slots={k:0 for k in lags}
    for s,L,h in zip(starts,lens,half):
        if mask is not None and h!=mask: continue
        a=s+d
        if a<0 or a+L>n: continue
        w=v[a:a+L]
        for k in lags:
            if L>k: c[k]+=int((w[:-k]==w[k:]).sum()); slots[k]+=L-k
    return c,slots
for name,m in (('all',None),('A',True),('B',False)):
    real,sl=count(0,mask=m)
    sh=[count(d,mask=m)[0] for d in list(range(-40,0))+list(range(1,41))]
    print(name,'slots',sl)
    for k in range(2,9):
        xs=np.array([s[k] for s in sh]); print(f'  lag {k}: real {real[k]}; 80 shifted boundaries: median {int(np.median(xs))}, range {xs.min()}-{xs.max()}, shifts >= real {(xs>=real[k]).sum()}, <= real {(xs<=real[k]).sum()}')
# split: by value, by start position, by doublet inside the span, real vs shifted boundaries
def detail(d):
    val=collections.Counter(); pos=collections.Counter(); dbl=collections.Counter(); slpos=collections.Counter()
    for s,L in zip(starts,lens):
        a=s+d
        if a<0 or a+L>n or L<6: continue
        w=v[a:a+L]
        for k in range(L-5):
            slpos[min(k,3)]+=1
            if w[k]==w[k+5]:
                val[int(w[k])]+=1; pos[min(k,3)]+=1
                dbl[bool((w[k:k+5]==w[k+1:k+6]).any())]+=1
    return val,pos,dbl,slpos
rv,rp,rd,rs=detail(0)
sh=[detail(d) for d in list(range(-40,0))+list(range(1,41))]
print('\nstart position (0,1,2,3+): real',[rp[i] for i in range(4)],'slots',[rs[i] for i in range(4)],'; shifted medians',[int(np.median([s[1][i] for s in sh])) for i in range(4)])
print('pairs with a cipher doublet inside the 6-rune span: real',rd[True],'without',rd[False],'; shifted medians',int(np.median([s[2][True] for s in sh])),int(np.median([s[2][False] for s in sh])))
top=sorted(rv.items(),key=lambda t:-t[1])[:8]; print('values, real (value:count) top',top)
print('  same values, shifted median',[(k,float(np.median([s[0][k] for s in sh]))) for k,_ in top])
print('value 15 share of runes',int((v==15).sum()),'of',n,'; shifted value-15 pairs max',max(s[0][15] for s in sh),'; real max over values',max(rv.values()),'; shifted max-over-values median',int(np.median([max(s[0].values()) for s in sh])),'max',max(max(s[0].values()) for s in sh))
pr=[(int(R[s]['img']),''.join(R[s+j]['ch'] for j in range(L))) for s,L in zip(starts,lens) if L>=6 for k in range(L-5) if v[s+k]==15 and v[s+k+5]==15]
print('value-15 pairs (img, word):',pr)
