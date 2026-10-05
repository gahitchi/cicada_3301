# T376: sentence ends (clause ends, 4-dot marks) and commas, counted in words mod 12, s1-s6 vs s7-s9. Word index from the start of LP2 (img 17).
import csv,json,collections,numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],(int(r['img']),r['clause_gid']))
wl=list(W.values())
ends=[i for i in range(len(wl)) if i==len(wl)-1 or wl[i+1][1]!=wl[i][1]]
com=[c for c in json.load(open('T359/marks.json'))['commas'] if c is not None]
for nm,lo,hi in (('s1-s6',17,49),('s7-s9',50,72)):
    e=[i for i in ends if lo<=wl[i][0]<=hi]; c=[i for i in com if lo<=wl[i][0]<=hi]
    start=min(i for i in range(len(wl)) if wl[i][0]>=lo)
    for ref,off in (('from LP2 start',0),('from group start',start)):
        cnt=collections.Counter((i-off)%12 for i in e)
        print(nm,ref,'sentence ends',len(e),'by residue 0-11:',[cnt[k] for k in range(12)],' commas',[ (i-off)%12 for i in c])
    # shuffle control: max residue count for random end positions of same number
    rng=np.random.default_rng(2); n=sum(1 for i in range(len(wl)) if lo<=wl[i][0]<=hi)
    mx=[max(collections.Counter(rng.choice(n,len(e),replace=False)%12).values()) for _ in range(1000)]
    print('  random end sets: max residue count median',np.median(mx),'95th',np.quantile(mx,.95))
