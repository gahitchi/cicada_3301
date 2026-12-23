import csv, collections
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['solved']=='False' and r['kind']=='rune']
byw=collections.OrderedDict()
for r in R: byw.setdefault(int(r['word_gid']),[]).append(int(r['value']))
ws=list(byw.values()); par=[sum(w)%2 for w in ws]
start=[0]
for w in ws: start.append(start[-1]+len(w))
H=len(ws)//2
def cell(cond, rng_words=5, by_runes=None):
    out=[]
    for lo,hi in ((0,len(ws)),(0,H),(H,len(ws))):
        h=t=0
        for i in range(lo,hi):
            for j in range(i+1, hi if by_runes else min(hi,i+rng_words+1)):
                if by_runes:
                    d=start[j]-start[i]
                    if d>by_runes[1]: break
                    if d<by_runes[0]: continue
                if cond(i,j): t+=1; h+=ws[i][0]==ws[j][0]
        out.append('%d/%d(exp %.1f)'%(h,t,t/29))
    return out
EQ=lambda i,j: len(ws[i])==len(ws[j])
cells={
 'odd-odd equal len':lambda i,j: par[i]==1 and par[j]==1 and EQ(i,j),
 'odd-odd unequal len':lambda i,j: par[i]==1 and par[j]==1 and not EQ(i,j),
 'odd-even equal len':lambda i,j: par[i]!=par[j] and EQ(i,j),
 'even-even equal len':lambda i,j: par[i]==0 and par[j]==0 and EQ(i,j),
}
for k,f in cells.items(): print(k, '<=5 words  all/halfA/halfB', cell(f))
f=cells['odd-odd equal len']
print('odd-odd equal, rune dist 1-24', cell(f,by_runes=(1,24)))
print('odd-odd equal, rune dist 25-48', cell(f,by_runes=(25,48)))
# extra shape: by word distance
for d in range(1,9):
    h=t=0
    for i in range(len(ws)-d):
        j=i+d
        if f(i,j): t+=1; h+=ws[i][0]==ws[j][0]
    print('odd-odd equal, word dist',d,h,t)
