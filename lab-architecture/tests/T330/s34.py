# T331: the s3/s4 word-start lag-5 pairs: where they sit (line start, after a mark, page), and repeated cipher words of 5+ runes book-wide
import csv, collections, json
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
for k,r in enumerate(R): r['s']=k
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
P=json.load(open('/mnt/project-files/lab-architecture/tests/T327/pairs.json'))
lines=collections.defaultdict(list)
for r in R: lines[(r['img'],r['line'])].append(r['s'])
wl=list(W.values()); first={rs[0]['s']:i for i,rs in enumerate(wl)}
for p in P:
    if 25<=p['img']<=39 and p['pos']==0:
        i=first.get(p['s']); rs=wl[i]
        lstart=min(lines[(rs[0]['img'],rs[0]['line'])])==rs[0]['s']
        prevclause= i>0 and wl[i-1][0]['clause_gid']!=rs[0]['clause_gid']
        print(p['img'],'line',p['line'],'len',p['n'],'val',p['val'],'line-start' if lstart else '','clause-start' if prevclause else '',p['word'],'word#',i)
# repeated cipher words (5+ runes)
rep=collections.defaultdict(list)
for i,rs in enumerate(wl):
    if len(rs)>=5: rep[''.join(r['ch'] for r in rs)].append((i,int(rs[0]['img']),rs[0]['s']))
for w,o in rep.items():
    if len(o)>1: print('repeat',w,len(w),o,'stream gaps',[o[k+1][2]-o[k][2] for k in range(len(o)-1)])
# words whose first and last rune are equal, by length and section
sec=lambda i:(1 if i<=19 else 2 if i<=24 else 3 if i<=31 else 4 if i<=39 else 5 if i<=43 else 6 if i<=49 else 7 if i<=56 else 8 if i<=70 else 9)
fl=collections.Counter(); tot=collections.Counter()
for rs in wl:
    n=len(rs)
    if n<3: continue
    s=sec(int(rs[0]['img'])); tot[(s,n)]+=1
    if rs[0]['value']==rs[-1]['value']: fl[(s,n)]+=1
print('first==last by length (all sections): ',[(n,sum(fl[(s,n)] for s in range(1,10)),sum(tot[(s,n)] for s in range(1,10))) for n in range(3,15)])
print('first==last by section (all lengths 3+):',[(s,sum(v for (a,n),v in fl.items() if a==s),sum(v for (a,n),v in tot.items() if a==s)) for s in range(1,10)])
print('first==last 6-rune words by section:',[(s,fl[(s,6)],tot[(s,6)]) for s in range(1,10)])
