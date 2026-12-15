import csv,numpy as np
W=[r for r in csv.DictReader(open('/mnt/project-files/atomic/words.csv')) if r['solved']=='False']
L=np.array([int(r['length']) for r in W]); cum=np.cumsum(L)
runs=[729,1145,1729,1903,1021,1433,1680,3008,308]; b=np.cumsum(runs)
sec=np.searchsorted(b,cum-1,side='right')  # word belongs to section where its last rune lies
print('total runes',cum[-1],'words',len(L))
def ac(x,k=12):
    a,c=x[:-k],x[k:]; return np.corrcoef(a,c)[0,1]
rng=np.random.default_rng(1)
def null(x,n=2000):
    return np.array([ac(rng.permutation(x)) for _ in range(n)])
groups={f's{i+1}':L[sec==i] for i in range(9)}
groups['s1-s6']=L[sec<6]; groups['s7-s9']=L[sec>=6]
for g,x in groups.items():
    nl=null(x); r=ac(x)
    print(g,len(x),'lag12 %.3f'%r,'null sd %.3f'%nl.std(),'z %.1f'%((r-nl.mean())/nl.std()))
# power: if true effect were 0.10 everywhere, how often would a section of size n read <=0 ? approx normal
for i in range(9):
    n=(sec==i).sum(); sd=1/np.sqrt(n-12); print(f's{i+1} n={n} P(read<=0 | true .10) ~ %.2f'%(0.5*(1+__import__("math").erf((0-.10)/sd/2**.5))))
