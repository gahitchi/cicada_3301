"""Red-opening rule: cipher runs of the solved book vs red ink on a page's first line,
and the predicted partition of LP2. Run from /mnt/project-files/. Outputs to ../results/."""
import csv, collections, json, os
B='/mnt/project-files/'
R=list(csv.DictReader(open(B+'atomic/runes.csv')))
byp=collections.defaultdict(lambda: collections.defaultdict(list))
for r in R: byp[int(r['page'])][int(r['line'])].append(r)
isred=lambda x: float(x['red'] or 0)>0.3 or x['dropcap'] in ('True','1')
redlines=lambda p:[l for l in sorted(byp[p]) if any(isred(x) for x in byp[p][l])]
solved=list(range(15))+[71,72]
runstart={0,1,3,4,8,12,14,71,72}          # from decryption-schema/results/sections.json
l0=[(p,l) for p in solved for l in redlines(p) if l==min(byp[p])]
mid=[(p,l) for p in solved for l in redlines(p) if l!=min(byp[p])]
assert sorted({p for p,_ in l0})==sorted(runstart)          # 9/9 and 0/8
pred=[p for p in range(15,71) if p in byp and min(byp[p])in [l for q,l in
      [(p,min(byp[p]))] ] and any(isred(x) for x in byp[p][min(byp[p])])]
nr={p:sum(len(v) for v in byp[p].values()) for p in byp}
secs=[(s,(pred[i+1]-1) if i+1<len(pred) else 70) for i,s in enumerate(pred)]
secs=[(s,e,sum(nr.get(p,0) for p in range(s,e+1))) for s,e in secs]
out=dict(solved_line0=l0, solved_mid=mid, lp2_pred_starts=pred, lp2_sections=secs)
os.makedirs(B+'solved-template/results',exist_ok=True)
json.dump(out, open(B+'solved-template/results/red_opening_rule.json','w'), indent=1)
print(json.dumps(out, indent=1))
