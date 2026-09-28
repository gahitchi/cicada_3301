import numpy as np
_N=2_000_000
_s=np.ones(_N,bool);_s[:2]=False
for i in range(2,int(_N**.5)+1):
    if _s[i]: _s[i*i::i]=False
def isprime(n): return bool(_s[n])
