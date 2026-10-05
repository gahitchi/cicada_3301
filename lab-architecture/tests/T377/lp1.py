exec(open('T377/split.py').read().split("for nm,lo,hi")[0])
L=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune' and (int(r['img'])<=16 or int(r['img'])>=73) and r['plain_value']!='']
V=collections.OrderedDict()
for r in L:
    k=(r['segment'],r['word_gid'])
    if k not in V: V[k]=[0,r['clause_gid']]
    V[k][0]+=1
x=np.array([v[0] for v in V.values()],float); u=np.array([hash(v[1]) for v in V.values()])
d,s=stats(x,u); sh=[stats(rng.permutation(x),u) for _ in range(2000)]
print(f"LP1 plaintext sentence units {len(set(u))}: inside-edge {d:+.3f} (shuffles >= {sum(a>=d for a,b in sh)}), spread {s:.3f} (shuffles >= {sum(b>=s for a,b in sh)}) /2000")
