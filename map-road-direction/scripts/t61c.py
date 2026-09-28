# T61c (post hoc): per-section descriptive lead, LOSS first-rune stream P 0.002; how often does ordinary English of LOSS's shape reach it?
import sys,json,numpy as np
sys.path.insert(0,'.')
src=open('t61.py').read(); exec(src.split('SECTIONS=[secs[s]')[0])
shape=[len(c) for c in secs['LOSS']]; NW=sum(shape); rng=np.random.default_rng(6162); Ps=[]
for t in range(200):
    k=int(rng.integers(0,len(WP)-NW-1)); cl=[]
    for n in shape: cl.append(WP[k:k+n]); k+=n
    o=ll([[wd[0] for c in cl for wd in c]]); nl=np.array([ll([[wd[0] for c in shuffle([cl],rng)[0] for wd in c]]) for _ in range(500)])
    Ps.append(float((1+(nl>=o).sum())/501))
Ps=np.array(Ps); r=dict(n=200,frac_P_le_0p002=float((Ps<=0.002).mean()),frac_P_le_0p01=float((Ps<=0.01).mean()),median_P=float(np.median(Ps)))
print(r); json.dump(r,open('../results/t61c_loss_first_calibration.json','w'),indent=1)
