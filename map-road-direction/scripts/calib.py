import json,csv,numpy as np
from checksum_oracle import oracle
from gp import *
rng=np.random.default_rng(29)
seq=json.load(open('../results/solved_seq.json')); PAGES=list(range(15))+[71,72]
APH={0,1,2,3,7,11,14,71,72};KOAN={4,5,6,12,13};DIV={8,9,10}
pages={};cl=[];pi=0
for x in seq:
    if isinstance(x,int): cl.append(x); continue
    if x in '.&$%' and cl: pages.setdefault(PAGES[pi],[]).append(cl); cl=[]
    if x=='%': pi+=1
res={'per_page':{p:oracle(c) for p,c in pages.items()}}
for nm,G in (('aph',APH),('koan',KOAN),('div',DIV)):
    res['group_'+nm]=oracle([c for p in G for c in pages[p]])
# LP2 clause lengths
L=[int(r['n_runes']) for r in csv.DictReader(open('/mnt/project-files/atomic/clauses.csv')) if 15<=int(r['page_start'])<=70]
pg=[int(r['page_start']) for r in csv.DictReader(open('/mnt/project-files/atomic/clauses.csv')) if 15<=int(r['page_start'])<=70]
res['lp2_clauses']=len(L); res['lp2_median_len']=float(np.median(L))
# FPR: uniform random decrypts and English-frequency random decrypts at LP2 lengths
eng=np.bincount([x for x in seq if isinstance(x,int)],minlength=29)/sum(isinstance(x,int) for x in seq)
fp=[]
for t in range(300):
    f=eng if t%2 else np.ones(29)/29
    cand=[list(rng.choice(29,n,p=f)) for n in L]
    fp.append(oracle(cand)['p'])
fp=np.array(fp); res['FPR_at_0.01']=float((fp<0.01).mean()); res['FPR_at_0.001']=float((fp<0.001).mean()); res['FPR_trials']=len(fp)
# power, analytic: null probs from English letter frequencies at LP2 clause lengths; true clause-prime rate r
from checksum_oracle import clause_probs,poibin_tail
ps=np.array(clause_probs(L,eng)); res['lp2_null_expected_primes']=round(float(ps.sum()),2)
def thr(ps,alpha):
    k=0
    while poibin_tail(ps,k)>alpha: k+=1
    return k
kb=thr(ps,0.001); res['book_threshold_at_0.001']=kb
for r in (0.67,0.45,0.30,0.20):
    sims=rng.binomial(len(L),r,20000); res[f'power_book_rate{r}_at_0.001']=float((sims>=kb).mean())
    hits=[]
    for P in sorted(set(pg)):
        pp=ps[np.array(pg)==P]; k=thr(pp,0.01)
        if k>len(pp): hits.append(0.0); continue
        hits.append(float((rng.binomial(len(pp),r,5000)>=k).mean()))
    res[f'power_page_rate{r}_at_0.01']=round(float(np.mean(hits)),3)
json.dump(res,open('../results/oracle_calibration.json','w'),indent=1); print(json.dumps(res,indent=1))
