# Overnight mechanism check of batch 9a: systematic page-layout signatures for img 17-74, all matching page pairs,
# counted within/across every contiguous split of s1-s9 (with or without a middle section).
import csv,json,collections,itertools
A='/mnt/project-files/atomic/'
L=[r for r in csv.DictReader(open(A+'lines.csv')) if r['located']=='True']
C=list(csv.DictReader(open(A+'chars.csv')))
D=json.load(open('/mnt/project-files/image-key/results/drawings.json'))
S={1:(17,19),2:(20,24),3:(25,31),4:(32,39),5:(40,43),6:(44,49),7:(50,56),8:(57,70),9:(71,72),10:(73,73),11:(74,74)}
sec={i:s for s,(a,b) in S.items() for i in range(a,b+1)}
red=collections.defaultdict(set)
for r in C:
    if r['kind']=='rune' and r['red'] not in('','0','0.0','False') and float(r['red'])>0.5: red[int(r['img'])].add(int(r['line']))
# pictures: non-side drawing pieces and dot figures (five dots 24/40/73, three-dot rows 50/56)
pics=collections.defaultdict(list)
for x in D:
    cx=x['x0']+x['w']/2
    if 560<cx<1840:
        for p in [x['img']]+x.get('also',[]): pics[p].append((x['y0'],x['y0']+x['h']))
dots={24:(2832,3202),40:(473,843),73:(2413,2783),50:(3150,3170),56:(2280,2300)}
sig={}
for i in range(17,75):
    ls=sorted((r for r in L if int(r['img'])==i),key=lambda r:int(r['y']))
    if not ls: continue
    ys=[int(r['y']) for r in ls]
    gaps=tuple((k,round((b-a)/244)) for k,(a,b) in enumerate(zip(ys,ys[1:])) if abs(b-a-188)>8 and abs(b-a-224)>8)
    rl=tuple(sorted(l for l in red[i] if l>0))
    pp=pics[i]+([dots[i]] if i in dots else [])
    above=any(y1<ys[0] for y0,y1 in pp); below=any(y0>ys[-1] for y0,y1 in pp)
    sig[i]=(ys[0],len(ys),gaps,rl,above,below)
def default(s): return s[2]==() and s[3]==() and not s[4] and not s[5]
pairs=[(i,j) for i,j in itertools.combinations(sorted(sig),2) if sig[i]==sig[j] and sec[i]!=sec[j] and sec[i]<=9 and sec[j]<=9]
print('pages',len(sig),'matching pairs across different sections (s1-s9):',len(pairs))
nd=[(i,j) for i,j in pairs if not default(sig[i])]
print('of which non-default (some gap, mid red line or picture):',len(nd))
for i,j in nd: print('  ',i,j,'s%d~s%d'%(sec[i],sec[j]),sig[i])
dd=collections.Counter((sig[i]) for i,j in pairs if default(sig[i])); print('default signatures',dd)
sp=sorted(set((sec[i],sec[j]) for i,j in nd)); print('non-default section pairs',sp)
spall=sorted(set((sec[i],sec[j]) for i,j in pairs)); print('all section pairs incl defaults',len(spall))
# drawing links between different LP2 sections
draw=[(2,5),(1,4),(6,9),(8,9)]
def splits():
    for k in range(1,9):
        yield ('s1-s%d | s%d-s9'%(k,k+1), set(range(1,k+1)), set(), set(range(k+1,10)))
    for k in range(1,8):
        yield ('s1-s%d | mid s%d | s%d-s9'%(k,k+1,k+2), set(range(1,k+1)), {k+1}, set(range(k+2,10)))
def cls(a,b,g1,m,g3):
    if (a in g1 and b in g1) or (a in g3 and b in g3): return 'within'
    if a in m or b in m: return 'mid'
    return 'cross'
print()
for name,g1,m,g3 in splits():
    lay=collections.Counter(cls(a,b,g1,m,g3) for a,b in sp)
    layall=collections.Counter(cls(a,b,g1,m,g3) for a,b in spall)
    dr=collections.Counter(cls(a,b,g1,m,g3) for a,b in draw)
    base=collections.Counter(cls(a,b,g1,m,g3) for a,b in itertools.combinations(range(1,10),2))
    print('%-28s layout(non-default) %s | layout(all) %s | drawings %s | base 36: %s'%(name,dict(lay),dict(layall),dict(dr),dict(base)))

print('\n=== feature-by-feature (each layout token shared by 2+ sections, s1-s9) ===')
tok=collections.defaultdict(set)
for s in range(1,10):
    a,b=S[s]; first,last=a,b
    f=sig[first]; l=sig[last]
    tok['first_y=%d'%f[0]].add(s)
    if l[1]<12: tok['last page %d lines'%l[1]].add(s)
    if l[5]: tok['last page picture below text'].add(s)
    if not l[5]: tok['last page no picture below'].add(s)
    if f[4]: tok['first page picture above text'].add(s)
    for i in range(a,b+1):
        if i not in sig: continue
        for k,g in sig[i][2]:
            if g>=1: tok['gap %dx244'%g].add(s)
        for rl in sig[i][3]: tok['mid-page red line %d'%rl].add(s)
        if sig[i][3] and i==last: tok['red line on last page'].add(s)
toks={k:v for k,v in tok.items() if 2<=len(v)<=7}
for k,v in sorted(toks.items()): print('  %-34s %s'%(k,sorted(v)))
print()
for name,g1,m,g3 in splits():
    c=collections.Counter()
    for k,v in toks.items():
        for a,b in itertools.combinations(sorted(v),2): c[cls(a,b,g1,m,g3)]+=1
    print('%-28s token-pairs %s'%(name,dict(c)))

print('\n=== distinctive tokens only (shared by 2-3 sections) ===')
dt={k:v for k,v in toks.items() if len(v)<=3}
for name,g1,m,g3 in splits():
    c=collections.Counter(); w=[]
    for k,v in dt.items():
        for a,b in itertools.combinations(sorted(v),2):
            t=cls(a,b,g1,m,g3); c[t]+=1
            if t=='within': w.append('s%d-s%d %s'%(a,b,k))
    dr=collections.Counter(cls(a,b,g1,m,g3) for a,b in draw)
    print('%-28s layout %s drawings %s within: %s'%(name,dict(c),dict(dr),'; '.join(w)))
