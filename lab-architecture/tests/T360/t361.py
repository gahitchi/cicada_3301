import csv,json,numpy as np,collections
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
v=np.array([int(r['value']) for r in R]); n=len(v); img=np.array([int(r['img']) for r in R])
D=json.load(open('T356/doublets.json')); L=[d['i'] for d in D]
assert all(v[i]==v[i+1] for i in L), 'index check'
def lag(k,mask=None):
    e=(v[k:]==v[:-k]); 
    if mask is not None: e=e[mask[k:]]
    return int(e.sum()), len(e)
hA=img<=44
print('book lag1..10:',[lag(k) for k in range(1,11)])
for nm,m in (('A',hA),('B',~hA)):
    print(nm,[lag(k,m)[0] for k in range(1,11)], 'pairs',lag(2,m)[1])
# at leaks: pair (i,i+1); two back of i+1 is i-1; two ahead of i is i+2
bk=sum(v[i-1]==v[i] for i in L if i>0); fw=sum(v[i+2]==v[i] for i in L if i+2<n)
x2=sum(v[i+1]==v[i-1] for i in L)  # same as bk
# lag-2 around leaks: v[i-1] vs v[i+1] and v[i] vs v[i+2] are triples; also v[i-1] vs v[i+1]?? ; outer: v[i-1]==v[i+2]
outer=sum(v[i-1]==v[i+2] for i in L)
print('leaks',len(L),'triple back',bk,'triple fwd',fw,'outer i-1==i+2',outer)
# lag-2 at the leak's neighbours: v[i-2]==v[i], v[i+1]==v[i+3]
l2b=sum(v[i-2]==v[i] for i in L); l2f=sum(v[i+3]==v[i+1] for i in L)
print('lag2 before leak',l2b,'after leak',l2f)
# baseline rate of lag2 across all positions
r2=lag(2)[0]/lag(2)[1]; print('lag2 rate per pair',round(r2,4),'expected among 86x2 =',round(172*r2,1))
# shuffle control: 2000 positions-sets of 86 random non-leak positions, count lag2 before+after
rng=np.random.default_rng(1); ok=np.array([i for i in range(2,n-3)])
s=[]
for _ in range(2000):
    P=rng.choice(ok,86,replace=False); s.append(int((v[P-2]==v[P]).sum()+(v[P+3]==v[P+1]).sum()))
s=np.array(s); print('random 86 positions lag2 before+after: median',np.median(s),'>= real',(s>=l2b+l2f).sum(),'<=',(s<=l2b+l2f).sum())
for nm,m in (('A',[i for i in L if img[i]<=44]),('B',[i for i in L if img[i]>44])):
    print(nm,len(m),'lag2 b/f',sum(v[i-2]==v[i] for i in m),sum(v[i+3]==v[i+1] for i in m),'outer',sum(v[i-1]==v[i+2] for i in m))
