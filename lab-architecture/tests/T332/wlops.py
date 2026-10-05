# T332: is any stretch of the word-length sequence a copy or a mirror of another stretch (operations lens on the text)? null = LP2's own word lengths shuffled
import csv, collections, random
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
L=[len(v) for v in W.values()]; I=[int(v[0]['img']) for v in W.values()]
def longest(a,b,same):
    # longest common run between a and b; if same, require non-overlapping, distance>=run
    best=(0,0,0); n,m=len(a),len(b); prev=[0]*(m+1)
    for i in range(1,n+1):
        cur=[0]*(m+1); ai=a[i-1]
        for j in range(1,m+1):
            if ai==b[j-1]:
                c=prev[j-1]+1
                if same and abs(i-j)<c: c=0
                cur[j]=c
                if c>best[0]: best=(c,i-c,j-c)
        prev=cur
    return best
copy=longest(L,L,True); rev=L[::-1]
mir=longest(L,rev,False)
N=len(L)
print('words',N)
print('copy: run',copy[0],'at words',copy[1],copy[2],'imgs',I[copy[1]],I[copy[2]],L[copy[1]:copy[1]+copy[0]])
print('mirror: run',mir[0],'at word',mir[1],'and reversed word',N-1-mir[2],'imgs',I[mir[1]],I[N-1-mir[2]],L[mir[1]:mir[1]+mir[0]])
random.seed(1); cs=[];ms=[]
for t in range(20):
    s=L[:]; random.shuffle(s); cs.append(longest(s,s,True)[0]); ms.append(longest(s,s[::-1],False)[0])
print('shuffles (20): copy runs',sorted(cs),'mirror runs',sorted(ms))
