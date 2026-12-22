import csv,random,collections
W=[r for r in csv.DictReader(open('/mnt/project-files/atomic/words.csv')) if r['solved']=='False']
idx={}
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['solved']=='False' and r['kind']=='rune']
byw=collections.defaultdict(list)
for r in R: byw[int(r['word_gid'])].append(int(r['value']))
ws=[byw[int(w['word_gid'])] for w in W if int(w['word_gid']) in byw]
print('words',len(ws),'runes',sum(map(len,ws)))
def echo(w):
    h=t=0
    for i in range(len(w)-5):
        t+=1;h+=w[i]==w[i+5]
    return h,t
def split(lab,sel=range(len(ws))):
    a=[0,0,0,0]
    for i in sel:
        h,t=echo(ws[i]); k=lab[i]
        a[2*k]+=h;a[2*k+1]+=t
    return a
def show(name,lab):
    full=split(lab);half=len(ws)//2
    A=split(lab,range(half));B=split(lab,range(half,len(ws)))
    print(name,'class0 %d/%d class1 %d/%d'%tuple(full),'| halfA',A,'halfB',B)
par=[sum(w)%2 for w in ws]
show('sum%2',par)
# permutation null: shuffle labels among same-length words
random.seed(1)
bylen=collections.defaultdict(list)
for i,w in enumerate(ws): bylen[len(w)].append(i)
obs=full=split(par); d0=obs[0]/obs[1]-obs[2]/obs[3]
cnt=0
for _ in range(5000):
    lab=par[:]
    for L,ix in bylen.items():
        v=[par[i] for i in ix]; random.shuffle(v)
        for i,x in zip(ix,v): lab[i]=x
    a=split(lab); d=a[0]/a[1]-a[2]/a[3]
    cnt+=abs(d)>=abs(d0)
print('perm |diff|>=obs',cnt,'/5000')
# family: other partitions
for m in (3,4,5):
    for r in range(m):
        show('sum%%%d==%d'%(m,r),[int(sum(w)%m==r) for w in ws])
gp=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
show('gpsum%2(=count of F parity)',[sum(gp[x] for x in w)%2 for w in ws])
show('len%2',[len(w)%2 for w in ws])
show('first%2',[w[0]%2 for w in ws])
show('last%2',[w[-1]%2 for w in ws])
# relabelled alphabet: random permutation of indices, count how often |z| as big
import math
def z(a):
    p=(a[0]+a[2])/(a[1]+a[3]); 
    return (a[0]/a[1]-a[2]/a[3])/math.sqrt(p*(1-p)*(1/a[1]+1/a[3]))
print('z obs',round(z(split(par)),2))
big=0;N=2000
for _ in range(N):
    pm=list(range(29));random.shuffle(pm)
    if abs(z(split([sum(pm[x] for x in w)%2 for w in ws])))>=abs(z(split(par))): big+=1
print('random relabel reaching |z|:',big,'/',N)
print('--- first-rune avoidance')
def fr(sel_par,maxd):
    h=t=0
    for i in range(len(ws)):
        if par[i]!=sel_par: continue
        for j in range(i+1,min(len(ws),i+maxd+1)):
            if par[j]==sel_par and len(ws[j])==len(ws[i]):
                t+=1;h+=ws[i][0]==ws[j][0]
    return h,t
for sp in (0,1):
    for d in (5,10):
        h,t=fr(sp,d);print('par',sp,'wd<=',d,h,'/',t,'exp',round(t/29,1))
# halves for odd d<=5
half=len(ws)//2
def fr2(lo,hi):
    h=t=0
    for i in range(lo,hi):
        if par[i]!=1: continue
        for j in range(i+1,min(hi,i+6)):
            if par[j]==1 and len(ws[j])==len(ws[i]): t+=1;h+=ws[i][0]==ws[j][0]
    return h,t
print('halfA',fr2(0,half),'halfB',fr2(half,len(ws)))
# same for last rune
h=t=0
for i in range(len(ws)):
    if par[i]!=1: continue
    for j in range(i+1,min(len(ws),i+6)):
        if par[j]==1 and len(ws[j])==len(ws[i]): t+=1;h+=ws[i][-1]==ws[j][-1]
print('odd last-rune',h,t,round(t/29,1))
