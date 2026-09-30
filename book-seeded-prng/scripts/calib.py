import sys, random, numpy as np, json; sys.path.insert(0,'/mnt/project-files/book-seeded-prng/scripts'); import bsplib as B
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
B.setup(); null=[]
for fam in ('py3','php7','java','perl','glibc','msvc'):
  for t in range(60):
    W=B.raw(fam,B.init_words(fam,rng.randrange(1<<31)))
    for prog in B.programs(fam):
      st=rng.choice(B.STARTS); d=B.decode(prog,rng.randrange(3),W,st,B.window_len(st))
      null.append((d['score'],d['uni'],d['orc'],d['norc']))
a=np.array(null)
print('NULL n',len(a),'score mean %.3f sd %.3f max %.3f | uni mean %.3f sd %.3f max %.3f | orc/crib mean %.3f'%(a[:,0].mean(),a[:,0].std(),a[:,0].max(),a[:,1].mean(),a[:,1].std(),a[:,1].max(),(a[:,2]/np.maximum(1,a[:,3])).mean()))
ctl=[]
for fam in B.FAM:
  for prog in B.programs(fam):
    st=rng.choice(B.STARTS); mode=rng.randrange(3); seed=rng.randrange(1<<31)
    ct,pl=B.plant_aligned(fam,seed,prog,mode,st,rng=rng,digraph=rng.random()<0.5); B.setup(ct)
    n=B.window_len(st); d=B.decode(prog,mode,B.raw(fam,B.init_words(fam,seed)),st,n)
    acc=float((d['plain'][:n]==pl[:n]).mean()); ctl.append((d['score'],d['uni'],d['orc']/max(1,d['norc']),acc,n))
B.setup(); c=np.array(ctl)
print('CONTROLS n',len(c),'score min %.3f mean %.3f | uni min %.3f | orc/crib mean %.3f | acc min %.3f mean %.3f | n min %d'%(c[:,0].min(),c[:,0].mean(),c[:,1].min(),c[:,2].mean(),c[:,3].min(),c[:,3].mean(),c[:,4].min()))
