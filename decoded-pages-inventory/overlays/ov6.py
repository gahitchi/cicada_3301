exec(open('ov4.py').read().split('real=stats')[0])
real=stats(typeset(seqs))
null=[]
for k in range(500):
    sh={}
    for p,s in seqs.items():
        r=[ch for ch in s if ch not in '-.']; o=int(rng.integers(max(len(r),1))); r=r[o:]+r[:o]; it=iter(r)
        sh[p]=[ch if ch in '-.' else next(it) for ch in s]
    null.append(stats(typeset(sh)))
null=np.array(null)
for j,n in enumerate(['value vs 40px column','grille agreement']):
    print(f'circular-shift null, {n}: real {real[j]:.1f} null {null[:,j].mean():.1f}±{null[:,j].std():.1f} p {(1+(null[:,j]>=real[j]).sum())/501:.3f}')
# also: real positions from atomic, pages shifted by whole lines? use real line/col with page-order permutation of runes circular shift
