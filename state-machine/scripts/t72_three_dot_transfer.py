"""T72: frozen transfer of the IACS three-dot rule to the other three-dot figure (img 50). See ../PREREG_T70-T72.md."""
import json, itertools
from smlib import *
D=dictionary(); DS=set(D)
# reference: img 56 / IACS
ref=[op((27,5,15),w) for w in IACS_BODY]
offs=list(itertools.accumulate([0]+[len(w) for w in IACS_BODY]))
ref_hit=[(offs[i],lat(t),D.get(t)) for i,t in enumerate(ref) if t in DS]
# target: img 50, paragraph 23 (words 2500-...), red span = words 2500, 2501
end=next(i for i in range(2502,len(W)) if W[i]['paragraph']!='23')
body=[[IDX[c] for c in W[i]['runes']] for i in range(2502,end)]
offs=list(itertools.accumulate([0]+[len(w) for w in body]))
starts=offs[:-1]
prim=[op((21,2,12),w) for w in body]
sec=[op((21,2,12,10,0,5,22,12),w) for w in body]
res=dict(reference_IACS_hits=ref_hit, target_body_words=len(body), word_starts_first10=starts[:10],
  word_start_at_15=15 in starts, verdict='FAIL: no body word starts at rune offset 15' if 15 not in starts else None,
  primary_all_outputs=[lat(t) for t in prim], primary_dictionary_hits=[(starts[i],lat(t),D.get(t)) for i,t in enumerate(prim) if t in DS],
  secondary_dictionary_hits=[(starts[i],lat(t),D.get(t)) for i,t in enumerate(sec) if t in DS])
if 15 in starts:
    k=starts.index(15); res['verdict']='PASS' if prim[k] in DS else 'FAIL: '+lat(prim[k])
# chance: expected dictionary hits per body under random keys
tot=0
for key in itertools.product(range(29),repeat=3): tot+=sum(op(key,w) in DS for w in body)
res['mean_hits_random_key']=tot/29**3
print(json.dumps(res,indent=1,ensure_ascii=False)[:2500])
json.dump(res,open('../results/t72_three_dot_transfer.json','w'),ensure_ascii=False,indent=1)
