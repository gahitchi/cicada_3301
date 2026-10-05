import numpy as np,re,sys
exec(open('/mnt/project-files/lab-architecture/tests/T403/drift.py').read().split("mode=sys.argv")[0])
w=[]
for line in open('/mnt/project-files/assumption-audit/corpus/en_ewt-ud-test.conllu'):
    p=line.split('\t')
    if len(p)>3 and p[0].isdigit() and re.fullmatch(r"[A-Za-z]+",p[1]): w.append(len(p[1]))
w=np.array(w,float); print('EWT words',len(w))
hit=0;hitf=0;T=15
for t in range(T):
    a=int(rng.integers(len(w)-1783)); x=w[a:a+1783]; s=np.zeros(len(x),int)
    o=test(x,s,300,(48,)); hit+=o[48][2]<15
    o=test(fixed12(x,s,rng.permutation(12)),s,300,(48,)); hitf+=o[48][2]<15
print(f'EWT 1,783-word stretches: as is detected {hit}/{T}, fixed-12 detected {hitf}/{T}')
