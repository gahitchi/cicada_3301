import json, numpy as np
J = [json.loads(l) for l in open('jobs.jsonl')]; WS = list(range(2, 61))
nul = np.array([j['scores'] for j in J if j['kind'] == 'null']); mu = nul.mean(0); sd = nul.std(0) + 1e-9
def zmax(s): z = (np.array(s) - mu) / sd; i = int(z.argmax()); return float(z[i]), WS[i]
nullmax = np.array([zmax(s)[0] for s in nul]); thr = float(np.quantile(nullmax, 0.99))
real = [j for j in J if j['kind'] == 'real'][0]; rz, rW = zmax(real['scores'])
plants = [dict(trueW=j['W'], zmax=round(zmax(j['scores'])[0], 2), foundW=zmax(j['scores'])[1], ztrue=round(float((j['scores'][WS.index(j['W'])] - mu[WS.index(j['W'])]) / sd[WS.index(j['W'])]), 2)) for j in J if j['kind'] == 'plant']
for p in plants: p['recovered'] = bool(p['zmax'] > thr and abs(p['foundW'] - p['trueW']) <= 0) 
out = dict(real_zmax=round(rz, 2), real_W=rW, P=float((nullmax >= rz).mean()), null_zmax_q99=round(thr, 2), n_null=len(nul), plants=plants,
           plants_recovered=sum(p['recovered'] for p in plants))
print(json.dumps(out, indent=1)); json.dump(out, open('result.json', 'w'), indent=1)
