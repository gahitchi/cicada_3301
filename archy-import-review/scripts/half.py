import csv,collections,random
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['kind']=='rune' and r['part']=='LP2' and 17<=int(r['img'])<=72]
random.seed(1)
for a,b,n,k in ((17,44,60,4),(45,72,44,7)):
    pool=[r['ch'] for r in R if a<=int(r['img'])<=b]; S=sum(1 for x in pool if x=='ᛋ')
    gs=gm=0;T=100000
    for _ in range(T):
        c=collections.Counter(random.choice(pool) for _ in range(n))
        gs+=c['ᛋ']>=k; gm+=max(c.values())>=k
    print(a,b,'S runes',S,'of',len(pool),'S>=%d %d/%d any>=%d %d/%d'%(k,gs,T,k,gm,T))
