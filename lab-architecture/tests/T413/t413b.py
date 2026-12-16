# deviation from prereg, stated in the report: part (b) without the two group columns (they ARE partitions by definition)
exec(open('t413.py').read().split("inc,part=rules(X)")[0])
keep=[i for i,n in enumerate(names) if not n.startswith('group')]; X2=X[keep]
_,part=rules(X2); print('partition matches without group columns:',len(part))
rng=np.random.default_rng(4131); npart=np.array([len(rules(np.array([rng.permutation(x) for x in X2]))[1]) for _ in range(5000)])
print(f'null tables with >= {len(part)}: {(npart>=len(part)).sum()}/5000')
