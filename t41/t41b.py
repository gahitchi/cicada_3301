_a=open('t41a.py').read()
exec(_a.split("cells=[")[0]); exec("def synth"+_a.split("def synth")[1].split("eng=")[0])
import statistics as st
def pairs_d(d): return [(w[j-d],w[j]) for w in sp for j in range(d,len(w))]
P={d:pairs_d(d) for d in range(1,8)}
def stat(c,d):
    tab=collections.defaultdict(collections.Counter)
    for a,b in P[d]: tab[c[a]][c[b]]+=1
    return sum(max(t.values()) for t in tab.values())
words=re.findall('[a-z]+',open('../corp/gutenberg/chesterton-thursday.txt').read().lower())[2000:60000]
by=collections.defaultdict(list)
for w in words: by[len(runes(w,True))].append(runes(w,True))
def plant(r,d=5):
    f=[r.randrange(29) for _ in range(29)]; out=[0]*len(S)
    for w in sp:
        L=len(w); lst=by.get(L) or [[r.randrange(29) for _ in range(L)]]; p=lst[r.randrange(len(lst))]
        for j,i in enumerate(w):
            while True:
                k=f[out[w[j-d]]] if j>=d else r.randrange(29)
                x=(p[j]+k)%29
                if i>0 and x==out[i-1] and r.random()<0.81 and j<d: continue
                break
            out[i]=x
    return out
r=random.Random(42); N=300
nul=[synth(r) for _ in range(N)]
for d in range(1,8):
    ns=[stat(c,d) for c in nul]; m=st.mean(ns); s=st.pstdev(ns); v=stat(S,d)
    print('d',d,'real',v,'null %.1f sd %.1f'%(m,s),'z %.1f'%((v-m)/s),'P %.4f'%((1+sum(x>=v for x in ns))/(N+1)))
    if d==5:
        for t in range(2): cv=stat(plant(r),5); print('  control',cv,'z %.1f'%((cv-m)/s))
