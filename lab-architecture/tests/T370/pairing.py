# T370: column agreement of the s5/s6 mirror pairing (s4-s7, s3-s8, s2-s9, s5-s6) vs all other pairings. Coding fixed below before scoring.
import json,itertools
T=json.load(open('T370/section_table.json'))[1:10]
def code(r):
    s,kind,runes,frame,flip,orn,num,grey,exc,st12,mid,fig,y=r
    fr='half' if 'half' in frame else 'mirror' if 'mirror' in frame else 'copy' if 'cop' in frame else 'unframed'
    nb='none' if num=='-' else 'red' if 'red' in num else 'black'
    ex='none' if exc=='-' else 'both' if 'and' in exc else 'open' if exc.startswith('opening') else 'last'
    return (kind,'prime' in runes,fr,flip.startswith('yes'),orn,nb,grey.startswith('yes'),ex,st12=='yes',mid.startswith('yes'),fig!='-',y)
C={i+1:code(r) for i,r in enumerate(T)}
for k,v in C.items(): print('s%d'%k,v)
agree=lambda a,b:sum(x==y for x,y in zip(C[a],C[b]))
def matchings(xs):
    if not xs: yield []; return
    a=xs[0]
    for i in range(1,len(xs)):
        for m in matchings(xs[1:i]+xs[i+1:]): yield [(a,xs[i])]+m
mirror=[(4,7),(3,8),(2,9),(5,6)]; ms=sum(agree(*p) for p in mirror)
print('pair agreements',[(p,agree(*p)) for p in mirror],'total',ms,'of 48')
for nm,pool in (('8 sections s2-s9 (105 pairings)',[[2,3,4,5,6,7,8,9]]),('9 sections, one left out (945 pairings)',[[x for x in range(1,10) if x!=o] for o in range(1,10)])):
    sc=[sum(agree(*p) for p in m) for xs in pool for m in matchings(xs)]
    print(nm,': n',len(sc),'higher',sum(x>ms for x in sc),'equal',sum(x==ms for x in sc),'(incl. itself) lower',sum(x<ms for x in sc),'max',max(sc),'median',sorted(sc)[len(sc)//2])
    best=[m for xs in pool for m in matchings(xs) if sum(agree(*p) for p in m)==max(sc)]; print('  best pairings',best[:5])
print('--- check: s5-centred mirror (1-9, 2-8, 3-7, 4-6, s5 left out), with and without the layout-exception column (circular after T368)')
for drop in (None,7):
    ag=lambda a,b:sum(x==y for i,(x,y) in enumerate(zip(C[a],C[b])) if i!=drop)
    allm=[m for xs in [[x for x in range(1,10) if x!=o] for o in range(1,10)] for m in matchings(xs)]
    sc=[sum(ag(*p) for p in m) for m in allm]
    for nm,mm in (('s5-centred',[(1,9),(2,8),(3,7),(4,6)]),('s5/s6 line',mirror)):
        v=sum(ag(*p) for p in mm); print(' drop col',drop,nm,v,'higher',sum(x>v for x in sc),'equal',sum(x==v for x in sc),'of',len(sc))
