import csv,collections,numpy as np,sys,time
t0=time.time()
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if 15<=int(r['page'])<=70]
W=[];cur=None;key=None
for r in R:
    k=(r['word_gid'],r['page'])
    if k!=key: W.append([]);key=k
    W[-1].append((int(r['value']),int(r['img'])))
words=[np.array([v for v,_ in w]) for w in W]; half=[0 if w[0][1]<=44 else 1 for w in W]
L=6
A=np.arange(1,29); B=np.arange(29)
def counts(ws,sel=None):
    # returns array [3 groups: all, halfA, halfB] x 28 x 29 counts of c[i+L]==a*c[i]+b
    C=np.zeros((3,29,29),int)  # pair table x->y
    for w,h in zip(ws,half):
        if len(w)>L:
            x=w[:-L];y=w[L:]
            np.add.at(C[0],(x,y),1); np.add.at(C[1+h],(x,y),1)
    out=np.zeros((3,28,29),int)
    xs=np.arange(29)
    for ai,a in enumerate(A):
        for b in B:
            out[:,ai,b]=C[:,xs,(a*xs+b)%29].sum(1)
    return out,C
real,Creal=counts(words)
print('pairs',Creal[0].sum(),Creal[1].sum(),Creal[2].sum())
rng=np.random.default_rng(6)
N=int(sys.argv[1])
S=np.zeros((N,3,28,29),int); eq5=[]
for n in range(N):
    sh=[rng.permutation(w) for w in words]
    S[n],_=counts(sh)
mu=S.mean(0); sd=S.std(0)
z=(real-mu)/sd
ai=list(A).index(27)
for g,name in enumerate(('all','A img17-44','B img45-72')):
    print(name,'rule 27x+24: real',real[g,ai,24],'shuffle mean %.1f sd %.1f'%(mu[g,ai,24],sd[g,ai,24]),
          'shuffles >= real',int((S[:,g,ai,24]>=real[g,ai,24]).sum()),'of',N)
    # rank of the rule among 812 by z
    order=np.argsort(-z[g].ravel()); rank=list(order).index(ai*29+24)+1
    top=[(int(A[i//29]),int(i%29),int(real[g,i//29,i%29]),round(float(z[g].ravel()[i]),2)) for i in order[:5]]
    print('   rank of 27x+24 by z among 812:',rank,' top5 (a,b,real,z):',top)
    # family-wise: max z in each shuffle vs real max z
    zs=((S[:,g]-mu[g])/sd[g]).reshape(N,-1).max(1)
    print('   real max z %.2f; shuffles whose own max z >= that: %d of %d'%(z[g].max(),(zs>=z[g].max()).sum(),N))
# equality at lag6 (a=1,b=0)
print('lag-6 equality: real',real[:,0,0],'shuffle mean',mu[:,0,0].round(1))
# rule contribution per starting rune x
xs=np.arange(29)
print('rule hits by first rune x (all):',{int(x):int(Creal[0][x,(27*x+24)%29]) for x in xs if Creal[0][x,(27*x+24)%29]>4})
print('time',round(time.time()-t0))
np.save('/tmp/t6/real.npy',real)
# tie to lag-5 echo: words with both a lag-5 equality and a rule hit; rule hits sharing a position with a lag-5 equal pair
def tie(ws):
    both=share=0
    for w in ws:
        if len(w)<7: continue
        e5={i for i in range(len(w)-5) if w[i]==w[i+5]}
        r6=[i for i in range(len(w)-6) if w[i+6]==(27*w[i]+24)%29]
        if e5 and r6: both+=1
        for i in r6:
            if i in e5 or (i+1) in e5: share+=1
    return both,share
rt=tie(words); rng2=np.random.default_rng(7)
ts=np.array([tie([rng2.permutation(w) for w in words]) for _ in range(N)])
print('tie real (words with both, rule hits sharing a lag-5 pair):',rt,' shuffle mean',ts.mean(0).round(1),' shuffles >= real:',(ts[:,0]>=rt[0]).sum(),(ts[:,1]>=rt[1]).sum())
# position inside word of rule hits
pos=collections.Counter()
for w in words:
    for i in range(len(w)-6):
        if w[i+6]==(27*w[i]+24)%29: pos[(i,len(w))]+=1
print('rule hits by word length:',sorted(collections.Counter(l for (i,l),c in pos.items() for _ in range(c)).items()))
print('rule hits by start index:',sorted(collections.Counter(i for (i,l),c in pos.items() for _ in range(c)).items()))
