import json,numpy as np
D=json.load(open('linedata.json'))
syms=sorted(set(''.join(d['s'] for d in D)))
ix={c:i for i,c in enumerate(syms)}
X=np.zeros((len(D),len(syms)+1)); y=np.zeros(len(D))
for k,d in enumerate(D):
    for c in d['s']: X[k,ix[c]]+=1
    X[k,-1]=1; y[k]=d['r']-d['l']
a,res,rk,sv=np.linalg.lstsq(X,y,rcond=None)
pred=X@a; e=y-pred
print('lines',len(D),'syms',len(syms),'rms resid px %.2f'%np.sqrt((e**2).mean()),'max %.1f'%abs(e).max())
adv={c:a[ix[c]] for c in syms}
for c in sorted(syms,key=lambda c:-adv[c]): print(repr(c),'%.1f'%adv[c],end='  ')
print('\nconst %.1f'%a[-1])
json.dump({'adv':adv,'c':a[-1]},open('adv.json','w'),ensure_ascii=False)
keep=np.abs(e)<25
for it in range(3):
    a=np.linalg.lstsq(X[keep],y[keep],rcond=None)[0]; e=y-X@a; keep=np.abs(e)<4*max(1,np.sqrt((e[keep]**2).mean()))
print('refit kept',keep.sum(),'rms %.2f'%np.sqrt((e[keep]**2).mean()))
print('outliers:',[(D[k]['img'],D[k]['s'][:12],round(e[k])) for k in np.where(~keep)[0]])
print(np.percentile(np.abs(e[keep]),[50,90,99]))
adv={c:float(a[ix[c]]) for c in syms}
json.dump({'adv':adv,'c':float(a[-1])},open('adv.json','w'),ensure_ascii=False)
for c in sorted(syms,key=lambda c:-adv[c]): print(c,'%.1f'%adv[c],end=' ')
