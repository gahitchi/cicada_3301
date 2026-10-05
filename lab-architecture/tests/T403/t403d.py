import numpy as np
exec(open('/mnt/project-files/lab-architecture/tests/T403/drift.py').read().split("mode=sys.argv")[0])
def prof(x):
    z=(x-x.mean())/x.std(); return np.array([np.mean(z[:-L]*z[L:]) for L in range(1,25)])
for nm,c,pl in [('s7-s9',lambda g:50<=g<=72,False),('s1-s6',lambda g:17<=g<=49,False),('LP1 plain',lambda g:g<=16 or g>=73,True)]:
    x,s=words(c,pl); p=prof(x); nl=np.array([prof(rng.permutation(x)) for _ in range(2000)])
    lo=(nl<=p).sum(0)
    print(nm,'lags1-12 r',p[:12].round(3),'\n   shuffles <= r',lo[:12],' sum lags1-24 r',p.sum().round(3),'shuffles<=',int((nl.sum(1)<=p.sum()).sum()))
