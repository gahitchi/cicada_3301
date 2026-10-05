import csv,collections,numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
v=np.array([int(r['value']) for r in R]); n=len(v); img=np.array([int(r['img']) for r in R])
wid=np.array([int(r['word_gid']) for r in R])
lid=[];prev=None;c=-1
for r in R:
    k=(r['img'],r['line'])
    if k!=prev: c+=1; prev=k
    lid.append(c)
lid=np.array(lid); xs=np.array([float(r['x']) if r['x'] else np.nan for r in R])
SH=[s for s in range(-12,13) if abs(s)>=5]  # shifts sharing no crossing pairs with the real breaks
j=np.arange(n-5); eq=v[:-5]==v[5:]; inw=wid[:-5]==wid[5:]
def cross(L): return L[:-5]!=L[5:]
def cnt(L,mask): x=cross(L)&mask; return int((eq&x).sum()),int(x.sum())
print('(a) distance 5 across a break: real eq/pairs; shift median; shifts >= real (|s|>=5, n=%d)'%len(SH))
for nm,m in (('in-word',inw),('not in-word',~inw),('all',np.ones_like(inw))):
    for h,hm in (('all',np.ones(n-5,bool)),('A',img[:-5]<=44),('B',img[:-5]>44)):
        r=cnt(lid,m&hm); s=[cnt(np.roll(lid,t),m&hm)[0] for t in SH]
        print(f"  {nm:12s} {h}: {r[0]}/{r[1]}  med {np.median(s)}  >= {sum(x>=r[0] for x in s)}")
# (b) the 32 in-word pairs
llen=collections.Counter(lid); pos=np.zeros(n,int); seen=collections.Counter()
for k in range(n): pos[k]=seen[lid[k]]; seen[lid[k]]+=1
P=[k for k in j if eq[k] and inw[k] and lid[k]!=lid[k+5]]
print('(b) n',len(P))
fe=[llen[lid[k]]-1-pos[k] for k in P]; fs=[pos[k+5] for k in P]
print('  first rune from line end',sorted(collections.Counter(fe).items()))
print('  second rune from line start',sorted(collections.Counter(fs).items()))
print('  sum (fe+fs, = 4 always in stream terms)',sorted(collections.Counter(a+b for a,b in zip(fe,fs)).items()))
print('  line lengths first/second',sorted(collections.Counter(llen[lid[k]] for k in P).items()),sorted(collections.Counter(llen[lid[k+5]] for k in P).items()))
allx=[k for k in j if inw[k] and lid[k]!=lid[k+5]]
print('  baseline all 460 crossing: from line end',sorted(collections.Counter(llen[lid[k]]-1-pos[k] for k in allx).items()))
# (c) 2D grid: rune on next line of the same page, column offset dx (rune index), and x-nearest
byline=collections.defaultdict(list)
for k in range(n): byline[lid[k]].append(k)
pg={l:img[ks[0]] for l,ks in byline.items()}
def grid(gap):
    c=collections.Counter(); t=collections.Counter()
    for l,ks in byline.items():
        m=byline.get(l+gap)
        if m is None or pg[l+gap]!=pg[l]: continue
        for i,k in enumerate(ks):
            for dx in range(-5,6):
                if 0<=i+dx<len(m): t[dx]+=1; c[dx]+=int(v[k]==v[m[i+dx]])
    return c,t
print('(c) next line, column offset dx -5..5 (eq/pairs); control = 2 and 3 lines down')
for gap in (1,2,3):
    c,t=grid(gap); print('  gap',gap,' '.join(f"{dx}:{c[dx]}/{t[dx]}" for dx in range(-5,6)))
# x-nearest below
def xbelow(gap):
    e=0;tt=0
    for l,ks in byline.items():
        m=byline.get(l+gap)
        if m is None or pg[l+gap]!=pg[l]: continue
        mx=xs[m]
        if np.isnan(mx).all(): continue
        for k in ks:
            if np.isnan(xs[k]): continue
            q=m[int(np.nanargmin(np.abs(mx-xs[k])))]; tt+=1; e+=int(v[k]==v[q])
    return e,tt
print('  x-nearest rune below: gap1',xbelow(1),'gap2',xbelow(2),'gap3',xbelow(3))
