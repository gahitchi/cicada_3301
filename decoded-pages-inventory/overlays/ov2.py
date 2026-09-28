import csv,numpy as np,collections
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['x'] and r['y']]
rng=np.random.default_rng(3301)
def prep(rows):
    x=np.array([float(r['x']) for r in rows]); y=np.array([float(r['y']) for r in rows])
    line=np.array([int(r['line']) for r in rows])
    cx=((x-600)//40).astype(int).clip(0,29)   # 30 columns of 40 px
    cell=line*30+cx
    return cell
def chi(cell,lab,K):
    # contingency cell x label
    ncell=cell.max()+1
    T=np.zeros((ncell,K)); np.add.at(T,(cell,lab),1)
    E=T.sum(1,keepdims=True)*T.sum(0,keepdims=True)/T.sum()
    m=E>0
    return ((T-E)**2/np.where(m,E,1))[m].sum(), T
def test(name,cell,lab,K,n=1000):
    s,_=chi(cell,lab,K)
    null=np.array([chi(cell,rng.permutation(lab),K)[0] for _ in range(n)])
    p=(1+(null>=s).sum())/(n+1)
    print(f'{name}: chi2 {s:.1f} null mean {null.mean():.1f} sd {null.std():.1f} z {(s-null.mean())/null.std():.2f} p {p:.4f}')
    return p
U=[r for r in R if r['part']=='LP2' and r['solved']!='True']
cell=prep(U); val=np.array([int(r['value']) for r in U])
test('LP2 unsolved: rune value vs (line, 40px column)',cell,val,29)
# per-page-independent: value vs column only, and vs line only
line=np.array([int(r['line']) for r in U]); col=cell%30
test('LP2 unsolved: value vs column',col,val,29)
test('LP2 unsolved: value vs line',line,val,29)
# red
red=np.array([1 if r['red'] and float(r['red'])>0.5 else 0 for r in U])
test('LP2 unsolved: red vs cell',cell,red,2)
# doublets: rune equals previous rune in stream order (within page order)
Us=sorted(U,key=lambda r:int(r['rune_gid']))
vals=[int(r['value']) for r in Us]
dbl=np.array([0]+[1 if vals[i]==vals[i-1] else 0 for i in range(1,len(vals))])
test('LP2 unsolved: doublet (2nd rune) vs cell',prep(Us),dbl,2)
print('doublets',dbl.sum())
# Cardan-style: same (line, char index in line) across pages -> value agreement
ci=collections.defaultdict(list)
for r in U: ci[(int(r['line']),int(r['col']))].append(int(r['value']))
def agree(groups):
    return sum(max(collections.Counter(g).values()) for g in groups if len(g)>=10)
groups=list(ci.values()); s=agree(groups)
flat=np.concatenate([np.array(g) for g in groups]); sizes=[len(g) for g in groups]
null=[]
for _ in range(1000):
    p=rng.permutation(flat); k=0; gg=[]
    for z in sizes: gg.append(list(p[k:k+z])); k+=z
    null.append(agree(gg))
null=np.array(null); print(f'Grille (same line & char slot across pages, max-value agreement): {s} null {null.mean():.1f}±{null.std():.1f} p {(1+(null>=s).sum())/1001:.4f}')
