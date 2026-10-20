"""Road R7: the three-dot mark is a real comma. Forward prediction: sentences holding one are longer than the book's other sentences
(commas live in long sentences). Calibrated on LP1, where the plaintext is known. Key-free (word counts per sentence)."""
import csv, numpy as np, json, sys
sys.path.insert(0,'.')
import sentences as SM
C=SM.C
# sentence id per char
sid=[];k=0;cur_has=False
for r in C:
    sid.append(k)
    if r['kind'] in('clause_sep','paragraph_end','segment_end'): k+=1
# sentences() drops empty ones; rebuild word counts per sid directly
from collections import defaultdict
words=defaultdict(int);img=defaultdict(int);red=defaultdict(int);inw=False
for r,s in zip(C,sid):
    if r['kind']=='rune':
        if not inw: words[s]+=1; inw=True
        img[s]=img[s] or int(r['img']); red[s]+=float(r['red'] or 0)>0.5
    else: inw=False
pos={(r['page'],r['line'],r['col']):i for i,r in enumerate(C)}
M=[r for r in csv.DictReader(open('/mnt/project-files/atomic/marks.csv')) if r['kind']=='cluster3' and r['in_text_band']=='True']
out={}
rng=np.random.default_rng(29)
for part,lo,hi in (('LP1',1,16),('LP2',17,72)):
    S=[s for s in words if lo<=img[s]<=hi and red[s]==0 and words[s]>0]
    hit=set()
    for m in M:
        if not(lo<=int(m['img'])<=hi): continue
        col=int(m['after_col']); key=(m['page'],m['line'],str(max(col,0)))
        i=pos.get(key)
        if i is not None: hit.add(sid[i])
    hit=[s for s in hit if s in S]
    L=np.array([words[s] for s in S]); obs=np.mean([words[s] for s in hit])
    null=np.array([L[rng.choice(len(L),len(hit),replace=False)].mean() for _ in range(20000)])
    pw=L/L.sum(); nullw=np.array([L[rng.choice(len(L),len(hit),replace=False,p=pw)].mean() for _ in range(20000)]); pW=(np.sum(nullw>=obs)+1)/(len(nullw)+1)
    p=(np.sum(null>=obs)+1)/(len(null)+1)
    print(part,'comma sentences',len(hit),'words',[words[s] for s in hit],'mean %.1f vs all %.1f  P=%.4f; size-biased null mean %.1f P=%.4f'%(obs,L.mean(),p,nullw.mean(),pW))
    out[part]=dict(n=len(hit),words=[words[s] for s in hit],mean=float(obs),all_mean=float(L.mean()),P=float(p),P_sizebiased=float(pW),null_sizebiased_mean=float(nullw.mean()))
json.dump(out,open('/mnt/project-files/connected/results_r7.json','w'),indent=1)
