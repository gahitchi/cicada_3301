# R5 power: synthetic near/far histograms at LP2 sizes, near = mix of uniform and stand-in plaintext differences
import numpy as np, sys
rng=np.random.default_rng(5)
prof=np.array([-0.5,-3.3,-4.9,-14.2,1.7,5.9,2.2,10.9,-1.3,-7.4,-10.9,0.3,-3.0,24.4,24.4,-3.0,0.3,-10.9,-7.4,-1.3,10.9,2.2,5.9,1.7,-14.2,-4.9,-3.3,-0.5])/1000
p_eng=np.concatenate([[0.065],prof+ (1-0.065)/28]); p_eng/=p_eng.sum()
u=np.ones(29)/29
def r(f):
    near=rng.multinomial(11306,(1-f)*u+f*p_eng)/11306; far=rng.multinomial(33264,u)/33264
    return np.corrcoef((near-far)[1:],prof)[0,1]
null=[r(0) for _ in range(2000)]; th=np.percentile(null,97.5)
for f in (0.1,0.23,0.4):
    v=[r(f) for _ in range(1000)]; print('share %.2f: median r %.3f, detected %d/1000 (th %.3f)' % (f,np.median(v),sum(x>=th for x in v),th))
