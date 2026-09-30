"""T74: R5 checkpoint claims (39->40->56->39 loop, 40<->56, 39|40 seam, p40 triangular identity) against page-relabeling nulls.
Menu = exactly the carriers and chains R5 itself used, applied to every LP2 page (0..57, page 50 runeless skipped).
Carriers: rune count, word count, F count, line count, page GP, GP of the H(F)-selected line (1-based).
Chains: H, H.P, H.P.H, H.M.P  (R5 edges: 55->H; F->H.P; line->H.P.H; 85->H.M.P; 11857->H.P).
Edge p->q when a chain value q is a page number 0..57, q != p. Null: shuffle which page label carries which page's numbers."""
import csv, collections, itertools, json, random
from smlib import *
K=(13,23,2); PDDP={i+1:h(gp(op(K,w))) for i,w in enumerate(PDD)}
MIR=lambda x: mirror(x) if mirror(x)<=153 else x
def H(n): return h(n) if n>=2 else None
def P(s): return PDDP.get(s)
chains={'H':lambda n:H(n),'HP':lambda n:P(H(n)) if H(n) else None,
        'HPH':lambda n:H(P(H(n))) if H(n) and P(H(n)) and P(H(n))>=2 else None,
        'HMP':lambda n:P(MIR(H(n))) if H(n) else None}
A='/mnt/project-files/atomic/'
pages=[p for p in csv.DictReader(open(A+'pages.csv')) if p['lp2_page']!='']
R=list(csv.DictReader(open(A+'runes.csv'))); L=list(csv.DictReader(open(A+'lines.csv')))
F=collections.Counter(r['page'] for r in R if r['value']=='0')
lines=collections.defaultdict(list)
for l in L:
    if int(l['n_runes'])>0: lines[l['page']].append(int(l['gp_sum']))
data={}
for p in pages:
    lp=int(p['lp2_page']); pg=p['page']
    if int(p['n_runes'])==0: continue
    f=F[pg]; hf=H(f) if f>=2 else None
    sel=lines[pg][hf-1] if hf and hf<=len(lines[pg]) else None
    data[lp]=dict(runes=int(p['n_runes']),words=int(p['n_words']),F=f,lines=len(lines[pg]),gp=int(p['gp_sum']),selline=sel)
def targets(d):
    out=set()
    for c,v in d.items():
        if v is None or v<2: continue
        for cn,ch in chains.items():
            q=ch(v)
            if q is not None and 0<=q<=57: out.add((q,c,cn))
    return out
def graph(assign):  # assign: label -> data
    E=collections.defaultdict(set)
    for lab,d in assign.items():
        for q,c,cn in targets(d):
            if q!=lab and q in assign: E[lab].add(q)
    return E
def stats(E):
    nodes=list(E)
    c3=set()
    for a in nodes:
        for b in E[a]:
            for c in E.get(b,()):
                if c!=a and a in E.get(c,()): c3.add(frozenset((a,b,c)))
    c2={frozenset((a,b)) for a in nodes for b in E[a] if a in E.get(b,())}
    ne=sum(len(v) for v in E.values())
    return dict(edges=ne,cycles3=len(c3),cycles2=len(c2),has_39_40_56=frozenset((39,40,56)) in c3)
labels=sorted(data)
real=stats(graph(data)); E=graph(data)
print('real',real,'| 39->',sorted(E[39]),'40->',sorted(E[40]),'56->',sorted(E[56]))
rnd=random.Random(3301); null=[]
for _ in range(2000):
    perm=labels[:]; rnd.shuffle(perm)
    null.append(stats(graph({perm[i]:data[labels[i]] for i in range(len(labels))})))
res=dict(real=real)
for k in ('edges','cycles3','cycles2'):
    v=[n[k] for n in null]; res[k+'_null_mean']=sum(v)/len(v); res['P_'+k]=sum(x>=real[k] for x in v)/len(v)
# seam: adjacent pages with h(sum)==h(|diff|) on rune counts
def seam(order):
    n=0
    for a,b in zip(order,order[1:]):
        s=data[a]['runes']+data[b]['runes']; d=abs(data[a]['runes']-data[b]['runes'])
        if d>=2 and H(s)==H(d): n+=1
    return n
res['seam_real']=seam(labels); sn=[]
for _ in range(2000):
    o=labels[:]; rnd.shuffle(o); sn.append(seam(o))
res['seam_null_mean']=sum(sn)/len(sn); res['P_seam']=sum(x>=res['seam_real'] for x in sn)/len(sn)
# triangular identities X = T(Y) or X = T(Y+Z) over counts F,L,W,R (any ordered choice), pages with >=1 and total
T=lambda n:n*(n+1)//2
def tri(dd):
    hits=0
    for d in dd:
        c={'F':d['F'],'L':d['lines'],'W':d['words'],'R':d['runes']}
        for x in c:
            for y in c:
                if y!=x and c[y]>=2 and c[x]==T(c[y]): hits+=1
            for y,z in itertools.combinations([k for k in c if k!=x],2):
                if c[y]+c[z]>=2 and c[x]==T(c[y]+c[z]): hits+=1
    return hits
rows=[data[l] for l in labels]; res['tri_real']=tri(rows); tn=[]
for _ in range(2000):
    Fs=[r['F'] for r in rows]; Ls=[r['lines'] for r in rows]; rnd.shuffle(Fs); rnd.shuffle(Ls)
    tn.append(tri([dict(r,F=f,lines=l) for r,f,l in zip(rows,Fs,Ls)]))
res['tri_null_mean']=sum(tn)/len(tn); res['P_tri']=sum(x>=res['tri_real'] for x in tn)/len(tn)
print(json.dumps(res,indent=1))
json.dump(dict(res,edges_39=sorted(E[39]),edges_40=sorted(E[40]),edges_56=sorted(E[56]),data=data),open('../results/t74_r5_loop.json','w'),indent=1)
