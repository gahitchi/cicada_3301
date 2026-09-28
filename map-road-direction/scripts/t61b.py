# T61b (post hoc calibration, added after T61's "last" stream came out P 0.007): does ordinary English
# with the same section/clause/word shape give the same result under the same word-shuffle null?
import sys,json,numpy as np
sys.path.insert(0,'.')
src=open('t61.py').read(); exec(src.split('SECTIONS=[secs[s]')[0])
shape=[[len(c) for c in secs[s]] for s in order]; NW=sum(map(sum,shape))
rng=np.random.default_rng(6161); out={'z':{'first':[],'last':[],'clause_first':[]},'P':{'first':[],'last':[],'clause_first':[]}}
for t in range(100):
    k=int(rng.integers(0,len(WP)-NW-1)); fake=[]
    for sh in shape:
        cl=[]
        for n in sh: cl.append(WP[k:k+n]); k+=n
        fake.append(cl)
    r=test(fake,nsh=200,seed=t)
    for st in r: out['z'][st].append(r[st]['z']); out['P'][st].append(r[st]['P'])
    if t%20==0: print(t,{st:round(r[st]['z'],2) for st in r},flush=True)
summ={}
for st in out['z']:
    z=np.array(out['z'][st]); P=np.array(out['P'][st])
    summ[st]=dict(z_mean=float(z.mean()),z_sd=float(z.std()),frac_P_le_0p01=float((P<=0.01).mean()),z_quantiles=[float(q) for q in np.quantile(z,[.1,.5,.9])])
out['summary']=summ; print(json.dumps(summ,indent=1))
json.dump(out,open('../results/t61b_english_calibration.json','w'),indent=1)
