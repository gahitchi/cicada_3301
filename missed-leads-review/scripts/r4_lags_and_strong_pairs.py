# Review check R4: (a) in-word echo at lags 1-9 by word-sum parity class (is the even-word key period 5?);
# (b) even-even word pairs with >=2 aligned equal runes in first 5, near (1-5 words) vs far (6-20): are there
# confidently shared-key pairs usable for plaintext differences?
import csv, collections
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['solved']=='False' and r['kind']=='rune']
byw=collections.OrderedDict()
for r in R: byw.setdefault(int(r['word_gid']),[]).append(int(r['value']))
ws=list(byw.values()); N=len(ws); par=[sum(w)%2 for w in ws]
for L in range(1,10):
    a=[[0,0],[0,0]]
    for w,p in zip(ws,par):
        for i in range(len(w)-L): a[p][1]+=1; a[p][0]+=w[i]==w[i+L]
    print('lag %d  even %d/%d  odd %d/%d  (exp at 1/29: %.0f / %.0f)' % (L,a[0][0],a[0][1],a[1][0],a[1][1],a[0][1]/29,a[1][1]/29))
for cls in (0,1):
    for nm,(lo,hi) in (('near',(1,5)),('far',(6,20))):
        hist=collections.Counter(); tot=0
        for x in range(N):
            if par[x]!=cls: continue
            for y in range(x+lo,min(N,x+hi+1)):
                if par[y]!=cls: continue
                L=min(5,len(ws[x]),len(ws[y]))
                if L<3: continue
                tot+=1; hist[sum(ws[x][j]==ws[y][j] for j in range(L))]+=1
        print('%s %s pairs (both len>=3): %d, with >=2 aligned equal: %d, >=3: %d' % ('even' if cls==0 else 'odd',nm,tot,sum(v for k,v in hist.items() if k>=2),sum(v for k,v in hist.items() if k>=3)))
