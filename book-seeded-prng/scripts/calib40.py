import sys, random, time, ctypes, numpy as np; sys.path.insert(0,'.'); import bsplib as B
rng=random.Random(7); ctl=[]; nul=[]
for rep in range(4):
  for fam in B.FAM:
    for prog in B.programs(fam):
      st=rng.choice(B.STARTS); mode=rng.randrange(3); seed=rng.randrange(1<<31)
      ct,pl=B.plant_aligned(fam,seed,prog,mode,st,rng=rng,digraph=rng.random()<0.5); B.setup(ct)
      d=B.decode(prog,mode,B.raw(fam,B.init_words(fam,seed)),st,40); ctl.append(d['score'])
B.setup()
for t in range(3000):
  fam=rng.choice(list(B.FAM)); prog=rng.choice(B.programs(fam)); st=rng.choice(B.STARTS)
  d=B.decode(prog,rng.randrange(3),B.raw(fam,B.init_words(fam,rng.randrange(1<<31))),st,40); nul.append(d['score'])
ctl=np.array(ctl); nul=np.array(nul)
print('40-rune controls min %.3f p1 %.3f mean %.3f | null mean %.3f sd %.3f p99 %.3f max %.3f'%(ctl.min(),np.percentile(ctl,1),ctl.mean(),nul.mean(),nul.std(),np.percentile(nul,99),nul.max()))
for a in (-0.4,-0.3,-0.2): print('abandon',a,'controls kept %.3f null kept %.3f'%((ctl>a).mean(),(nul>a).mean()))
# speed
progs={f:B.programs(f) for f in B.FAM}
st=np.array(B.STARTS,dtype=np.int32); ln=np.array([B.window_len(s) for s in B.STARTS],dtype=np.int32)
hits=np.zeros(7*1000,dtype=np.float32)
t0=time.time(); nseeds=0
for fam in B.FAM:
  P=progs[fam]; maps=np.array([p[0] for p in P],dtype=np.int32); cfs=np.array([p[1] for p in P],dtype=np.int32); cms=np.array([p[2] for p in P],dtype=np.int32)
  for s in range(20):
    W=B.raw(fam,B.init_words(fam,s+12345)); best=ctypes.c_float(-99)
    B.lib.sweep_seed(W.ctypes.data_as(ctypes.c_void_p),maps.ctypes.data_as(ctypes.c_void_p),cfs.ctypes.data_as(ctypes.c_void_p),cms.ctypes.data_as(ctypes.c_void_p),len(P),
      st.ctypes.data_as(ctypes.c_void_p),ln.ctypes.data_as(ctypes.c_void_p),len(st),ctypes.c_float(-0.3),ctypes.c_float(1.0),ctypes.c_float(-0.2),hits.ctypes.data_as(ctypes.c_void_p),1000,ctypes.byref(best))
    nseeds+=1
print('sec per seed (all programs of one family): %.4f'%((time.time()-t0)/nseeds))
