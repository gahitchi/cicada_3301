exec(open('ov4.py').read().split('real=stats')[0])
real=stats(typeset(seqs))
null=[]
for k in range(300):
    sh={}
    for p,s in seqs.items():
        r=[ch for ch in s if ch not in '-.']; perm=iter(rng.permutation(r))
        sh[p]=[ch if ch in '-.' else next(perm) for ch in s]
    null.append(stats(typeset(sh)))
null=np.array(null)
for j,n in enumerate(['value vs 40px column','grille agreement']):
    print(f'within-page shuffle, {n}: real {real[j]:.1f} null {null[:,j].mean():.1f}±{null[:,j].std():.1f} p {(1+(null[:,j]>=real[j]).sum())/301:.3f}')
# which slots drive the grille
out=typeset(seqs); g=collections.defaultdict(list)
for ch,l,c,x in out: g[(l,c)].append(ch)
exp=collections.Counter(runes); N=len(runes)
rows=[]
for k,v in g.items():
    if len(v)>=10:
        ch,m=collections.Counter(v).most_common(1)[0]
        e=len(v)*exp[ch]/N
        rows.append((m-e,k,len(v),ch,m,round(e,1)))
rows.sort(reverse=True)
for r in rows[:12]: print(r)
