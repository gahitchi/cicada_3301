import csv,collections
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['solved']=='False' and r['kind']=='rune']
byw=collections.OrderedDict(); seg={}
for r in R:
    byw.setdefault(int(r['word_gid']),[]).append(int(r['value'])); seg[int(r['word_gid'])]=int(r['segment'])
c=collections.defaultdict(lambda:[0,0,0,0])
for g,w in byw.items():
    p=sum(w)%2
    for i in range(len(w)-5):
        c[seg[g]][2*p+1]+=1; c[seg[g]][2*p]+=w[i]==w[i+5]
for s in sorted(c): print(s,'even %d/%d odd %d/%d'%tuple(c[s]))
