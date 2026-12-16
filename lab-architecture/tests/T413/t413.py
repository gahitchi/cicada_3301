import itertools, numpy as np, sys
sys.argv=['x']; exec(open('/mnt/project-files/solved-template/sections/columns.py').read().split("names=list(F)")[0])
F['10-dot ornament']='000000110'
names=list(F); X=np.array([[c=='1' for c in F[k]] for k in names])
P={'odd':'101010101','prime-numbered':'011010100','first five':'111110000','first six':'111111000'}
PA=np.array([[c=='1' for c in v] for v in P.values()])
def rules(X):
    inc=[];
    for a,b in itertools.permutations(range(len(X)),2):
        x,y=X[a],X[b]
        if 2<=x.sum()<=7 and y.sum()<9 and not (x==y).all() and (y[x]).all(): inc.append((a,b))
    part=[(c,j) for c in range(len(X)) for j in range(len(PA)) if (X[c]==PA[j]).all() or (X[c]!=PA[j]).all()]
    return inc,part
inc,part=rules(X)
print('real: inclusions',len(inc),'partition matches',len(part))
for c,j in part: print('  ',names[c],'=',list(P)[j])
rng=np.random.default_rng(413); ni=[];npart=[]
for _ in range(5000):
    Y=np.array([rng.permutation(x) for x in X]); a,b=rules(Y); ni.append(len(a)); npart.append(len(b))
ni=np.array(ni); npart=np.array(npart)
print(f'null inclusions median {np.median(ni):.0f}, 95th {np.quantile(ni,.95):.0f}; tables >= real {(ni>=len(inc)).sum()}/5000')
print(f'null partition matches: tables with >= {len(part)}: {(npart>=len(part)).sum()}/5000')
# ledger-13 rules by name
L=[('prime rune count','lowered first line'),('prime rune count','marked kind'),('10-dot ornament','digits'),('unframed','grey ink (T346)')]
for a,b in L:
    x=X[names.index(a)]; y=X[names.index(b)]
    neg = b=='marked kind'
    ok = (~y[x]).all() if neg else y[x].all()
    print(f'ledger rule {a} -> {"not " if neg else ""}{b}: holds {ok} (antecedent {x.sum()} sections)')
