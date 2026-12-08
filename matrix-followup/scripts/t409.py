import json,sys,sympy as sp
D=json.load(open(sys.argv[1])); M={k:sp.Matrix(v) for k,v in D['matrices'].items()}
M['I32']=sp.Matrix([[3258,3222,3152,3038],[3278,3299,3298,2838],[3288,3294,3296,2472],[4516,1206,708,1820]])
x=sp.symbols('x')
def roots(m,p): 
    cp=sp.Poly(m.charpoly(x).as_expr(),x,modulus=p); return sorted(r%p for r in range(p) if cp.eval(r)%p==0)
for k,m in M.items(): print(k,'eig mod29',roots(m,29),'rowsum mod29',[int(sum(m.row(i)))%29 for i in range(m.rows)][:1])
res={k:sp.cancel(M[k].charpoly(x).as_expr()/(x-int(sum(M[k].row(0))))) for k in 'ABC'}
fB=sp.lambdify(x,res['B'],'sympy'); fC=sp.lambdify(x,res['C'],'sympy'); fA=sp.lambdify(x,res['A'],'sympy')
P=list(sp.primerange(5,110))
def score(t,f,g):
    a,b=int(f(t)),int(g(t)); gg=sp.gcd(a,b); return [p for p in P if gg%p==0]
print('3301 common-root primes B,C:',score(3301,fB,fC),' 1033:',score(1033,fB,fC))
print('1033 root of A mod p:',[p for p in P if int(fA(1033))%p==0],' 3301 root of A residual:',[p for p in P if int(fA(3301))%p==0])
T=range(2,10001); S={t:len(score(t,fB,fC)) for t in T}
s0=S[3301]; print('t in 2..10000: score(3301)=',s0,'; t with >= that:',sum(v>=s0 for v in S.values()),'of',len(S))
# mod-29 only: how many t mod 29 are common eigenvalues of B,C
print('common eig B,C mod29:',sorted(set(roots(M['B'],29))&set(roots(M['C'],29))),' 3301%29=',3301%29,' 1033%29=',1033%29)
# per prime: shared roots of residuals count
cnt=0
for p in P:
    rb=set(roots(M['B'],p)); rc=set(roots(M['C'],p))
    if 3301%p in rb and 3301%p in rc: cnt+=1
print('primes 5..109 where 3301 shared eig of B and C:',cnt,'of',len(P))
