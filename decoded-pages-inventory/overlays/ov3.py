exec(open('ov2.py').read().split("U=[r for r")[0])
import collections
U=[r for r in R if r['part']=='LP2' and r['solved']!='True']
# position of rune within its line (rune index), first/last flags
byl=collections.defaultdict(list)
for r in U: byl[(r['page'],r['line'])].append(r)
keep=[]
for k,L in byl.items():
    L=sorted(L,key=lambda r:int(r['col']))
    keep+=L[1:-1]
print('kept',len(keep),'of',len(U))
cell=prep(keep); val=np.array([int(r['value']) for r in keep]); col=cell%30
test('value vs 40px column, line starts/ends removed',col,val,29)
# which columns drive it
_,T=chi(col,val,29)
E_=T.sum(1,keepdims=True)*T.sum(0,keepdims=True)/T.sum()
contrib=((T-E_)**2/np.where(E_>0,E_,1)).sum(1); print('chi2 by column',np.round(contrib).astype(int))
ci=collections.defaultdict(list)
for r in keep: ci[(int(r['line']),int(r['col']))].append(int(r['value']))
groups=list(ci.values()); s=agree(groups)
flat=np.concatenate([np.array(g) for g in groups]); sizes=[len(g) for g in groups]
null=[]
for _ in range(1000):
    p=rng.permutation(flat); k=0; gg=[]
    for z in sizes: gg.append(list(p[k:k+z])); k+=z
    null.append(agree(gg))
null=np.array(null); print(f'Grille without line ends: {s} null {null.mean():.1f}±{null.std():.1f} p {(1+(null>=s).sum())/1001:.4f}')
# first rune only: value distribution vs all
first=[sorted(L,key=lambda r:int(r['col']))[0]['value'] for L in byl.values()]
c=collections.Counter(first); a=collections.Counter(r['value'] for r in U)
print('line-start over-represented:',sorted(((c[v]/len(first))/(a[v]/len(U)),v) for v in a)[-5:])
