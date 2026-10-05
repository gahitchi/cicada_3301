import json,csv,collections,sys
sys.argv=['x']; exec(open('T370/pairing.py').read().split("mirror=[")[0])
allm=[m for o in range(1,10) for m in matchings([x for x in range(1,10) if x!=o])]
S5=[(1,9),(2,8),(3,7),(4,6)]
strict=[2,3,4,5,6,8,10,1]  # frame, flip, ornaments, number block, grey, step12, LP1 figure, prime
def rank(score,hi=True):
    sc=[score(m) for m in allm]; v=score(S5)
    better=sum((x>v) if hi else (x<v) for x in sc); eq=sum(x==v for x in sc)
    return v,better,eq,len(sc)
for nm,cols in (('strict',strict),('loose',list(range(12)))):
    ag=lambda a,b:sum(C[a][i]==C[b][i] for i in cols)
    print(nm,len(cols),'cols: s5 mirror score, better, equal (incl itself), of',rank(lambda m:sum(ag(*p) for p in m)))
A='/mnt/project-files/atomic/'
first={1:17,2:20,3:25,4:32,5:40,6:44,7:50,8:57,9:71}
sec=lambda i:max(s for s,f in first.items() if f<=i)
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
N={'runes':collections.Counter(),'words':collections.Counter(),'pages':collections.Counter(),'lines':collections.Counter()}
sw=set();sp=set();sl=set()
for r in R:
    s=sec(int(r['img'])); N['runes'][s]+=1
    if r['word_gid'] not in sw: sw.add(r['word_gid']); N['words'][s]+=1
    if r['img'] not in sp: sp.add(r['img']); N['pages'][s]+=1
    if (r['img'],r['line']) not in sl: sl.add((r['img'],r['line'])); N['lines'][s]+=1
for q,c in N.items():
    print(q,[c[s] for s in range(1,10)],'mirror sums',[c[a]+c[b] for a,b in S5],'diffs',[abs(c[a]-c[b]) for a,b in S5])
    print('  sum spread: value, pairings smaller, equal, of',rank(lambda m:max(c[a]+c[b] for a,b in m)-min(c[a]+c[b] for a,b in m),hi=False),
          ' diff spread:',rank(lambda m:max(abs(c[a]-c[b]) for a,b in m)-min(abs(c[a]-c[b]) for a,b in m),hi=False))
names=['kind','prime','frame','flip','orn','numblock','grey','exc','step12','mid','LP1fig','y']
for a,b in S5: print((a,b),[names[i] for i in strict if C[a][i]==C[b][i]])
# leave-one-column-out ranks (strict)
for d in strict:
    cols=[i for i in strict if i!=d]; ag=lambda a,b:sum(C[a][i]==C[b][i] for i in cols)
    print(' drop',names[d],rank(lambda m:sum(ag(*p) for p in m))[:3])
