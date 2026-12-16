import numpy as np, itertools
rng=np.random.default_rng(0)
res=[];res2=[]
for _ in range(5000):
    M=rng.random((9,12))<rng.uniform(.25,.6,12)
    n=0
    for a,b in itertools.permutations(range(12),2):
        A=M[:,a]; 
        if 3<=A.sum()<=6 and (M[A,b]).all() and M[:,b].sum()<9: n+=1
    res.append(n)
    # exact match to one of 4 named partitions (odd, prime, marked, first-half) or complement
    parts=[np.array([i%2==0 for i in range(9)]),np.array([i+1 in(2,3,5,7) for i in range(9)]),np.array([i+1 in(2,3,4,7,8) for i in range(9)]),np.array([i<5 for i in range(9)])]
    res2.append(sum(any((M[:,c]==p).all() or (M[:,c]!=p).all() for p in parts) for c in range(12)))
r=np.array(res);r2=np.array(res2)
print('zero-exception implications (antecedent 3-6 sections): median',np.median(r),'10th pct',np.percentile(r,10))
print('columns exactly matching a named partition: mean',r2.mean(),'share of tables with >=1',(r2>=1).mean())
