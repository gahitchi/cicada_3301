import json,sys
sys.path.insert(0,'/tmp/claude-0')
from tl import tlines,pages
adv=json.load(open('/tmp/claude-0/adv.json'))['adv']
W=lambda s: sum(adv.get(c,40) for c in s)
tot=ok=0; near=[]; far=0; over=[]
for img in range(17,75):
    T=tlines(pages[img-2])
    for i in range(len(T)):
        w=W(T[i][0])
        if w>1203: over.append((img,i,round(w),T[i][0]))
        if i==len(T)-1 or T[i][1]: continue
        nx=w+adv.get(T[i+1][0][0],40); tot+=1
        if nx>1203: ok+=1
        elif nx>1100: near.append((img,i+1,round(w),round(nx),T[i][0][-6:],T[i+1][0][:6]))
        else: far+=1
print('breaks',tot,'greedy-consistent',ok,'near-miss',len(near),'short lines',far)
for x in near: print('near',x)
for x in over: print('over',x)
