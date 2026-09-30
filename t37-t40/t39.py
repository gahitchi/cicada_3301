import csv,random,re,sys
sys.argv=['x']
from lang import runes
R=sorted([r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['solved']!='True' and r['part']=='LP2'],key=lambda r:int(r['rune_gid']))
S=[int(r['value']) for r in R]; red=[float(r['red'] or 0)>0.5 for r in R]
st=[i for i in range(len(R)) if red[i] and (i==0 or not red[i-1])]+[len(S)]
U=[S[a:b] for a,b in zip(st,st[1:])]
def stat(U,T):
    c=0;n=0
    for i in range(len(U)):
        for j in range(i+1,len(U)):
            m=min(T,len(U[i]),len(U[j])); c+=sum(U[i][t]==U[j][t] for t in range(m)); n+=m
    return c/n*29
def rot(U,r): 
    out=[]
    for u in U: k=r.randrange(len(u)); out.append(u[k:]+u[:k])
    return out
eng=runes(' '.join(re.findall('[a-z]+',open('../corp/gutenberg/chesterton-thursday.txt').read().lower())[2000:20000]),True)
def plant(r):
    K=[r.randrange(29) for _ in range(5000)]; out=[];pos=r.randrange(20000)
    for u in U:
        c=[];j=0;i=pos;pos+=len(u)+37
        while len(c)<len(u):
            x=(eng[i]+K[j])%29; j+=1
            if c and x==c[-1] and r.random()<0.81: continue
            c.append(x); i+=1
        out.append(c)
    return out
r=random.Random(39); N=2000
for name,units in (('real',U),('control',plant(r))):
    for T in (20,40):
        v=stat(units,T); nul=[stat(rot(units,r),T) for _ in range(N if name=='real' else 300)]
        print(name,'T',T,'ratio %.3f'%v,'null mean %.3f'%(sum(nul)/len(nul)),'P %.4f'%((1+sum(x>=v for x in nul))/(len(nul)+1)))
