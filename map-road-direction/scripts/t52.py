# T52: book number blocks as a map onto LP2 cipher word/clause GP sums (see ../PREREG_T50-T53.md)
import csv,json,numpy as np
rng=np.random.default_rng(761)
W=[r for r in csv.DictReader(open('/mnt/project-files/atomic/words.csv')) if 15<=int(r['page_start'])<=70]
C=[r for r in csv.DictReader(open('/mnt/project-files/atomic/clauses.csv')) if 15<=int(r['page_start'])<=70]
ws=np.array([int(r['gp_sum']) for r in W]); cs=np.array([int(r['gp_sum']) for r in C])
S3=[272,138,341,131,151,366,199,130,320,18,226,245,91]
S14=[434,1311,312,278,966,204,812,934,280,1071,626,620,809]
S30=[3258,3222,3152,3038,3278,3299,3298,2838,3288,3294,3296,2472,4516,1206,708,1820]
def cnt(v,S): return int(np.isin(v,S).sum())
def rset(S):
    out=[]
    for x in S:
        lo,hi=int(x*0.9),int(x*1.1)
        c=rng.integers(lo,hi+1)
        if c%2!=x%2: c+=1
        out.append(int(c))
    return out
res={}
for nm,S in (('S3',S3),('S14',S14),('S30',S30)):
    for un,v in (('word',ws),('clause',cs)):
        o=cnt(v,S); nl=np.array([cnt(v,rset(S)) for _ in range(2000)])
        res[f'{nm}_{un}']=dict(obs=o,null_mean=round(float(nl.mean()),2),null_sd=round(float(nl.std()),2),P=float((1+(nl>=o).sum())/2001))
# positive control: plant 20 words with sums in S14
v=ws.copy(); idx=rng.choice(len(v),20,replace=False); v[idx]=rng.choice(S14,20)
o=cnt(v,S14); nl=np.array([cnt(v,rset(S14)) for _ in range(2000)])
res['posctl_S14_word_plant20']=dict(obs=o,null_mean=round(float(nl.mean()),2),P=float((1+(nl>=o).sum())/2001))
res['n_words']=len(ws); res['n_clauses']=len(cs)
json.dump(res,open('../results/t52.json','w'),indent=1); print(json.dumps(res,indent=1))
