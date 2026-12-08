import csv,json,collections
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
leak=set(); [leak.update((d['i'],d['i']+1)) for d in json.load(open('/mnt/project-files/lab-architecture/tests/T356/doublets.json'))]
sec_first={17,20,25,32,40,44,50,57,71}
def build(key):
    U=collections.OrderedDict()
    for k,r in enumerate(R): U.setdefault(key(r),[]).append(k)
    return list(U.values())
units={'rune':[[k] for k in range(len(R))],'word':build(lambda r:r['word_gid']),'line':build(lambda r:(r['img'],r['line'])),
 'clause':build(lambda r:r['clause_gid']),'page':build(lambda r:r['img'])}
lineof=[(r['img'],r['line']) for r in R]
def F(U,j,name):
    idx=U[j]; f=set(); im=int(R[idx[0]]['img'])
    if any(R[k]['red'] not in ('','0','0.0','False') for k in idx): f.add('red')
    if any(k in leak for k in idx): f.add('leak')
    if j==0 or int(R[U[j-1][-1]]['img'])!=im: f.add('page first')
    if j==len(U)-1 or int(R[U[j+1][0]]['img'])!=int(R[idx[-1]]['img']): f.add('page last')
    if 'page first' in f and im in sec_first: f.add('section first')
    if j==0 or R[U[j-1][-1]]['clause_gid']!=R[idx[0]]['clause_gid']: f.add('clause first')
    if name not in ('line','page'):
        if j==0 or lineof[U[j-1][-1]]!=lineof[idx[0]]: f.add('line first')
        if j==len(U)-1 or lineof[U[j+1][0]]!=lineof[idx[-1]]: f.add('line last')
    return f
out=[]
for name,U in units.items():
    FS=[F(U,j,name) for j in range(len(U))]
    halfB=next(j for j,idx in enumerate(U) if int(R[idx[0]]['img'])>=45)
    origins={'start_fwd':(0,1,len(U)),'end_bwd':(len(U)-1,-1,len(U)),'halfB_fwd':(halfB,1,len(U)-halfB),'halfA_end_bwd':(halfB-1,-1,halfB)}
    for on,(o,d,lim) in origins.items():
        for p in (19,541):
            if p+20>lim: continue
            j=o+d*(p-1); s=len(FS[j])
            nb=[len(FS[o+d*(p-1+k)]) for k in range(-20,21) if k and 0<=p-1+k<lim]
            r=R[U[j][0]]
            out.append(dict(unit=name,origin=on,p=p,img=r['img'],line=r['line'],feats=sorted(FS[j]),score=s,neigh_at_least=sum(x>=s for x in nb),neigh=len(nb),marked=all(x<s for x in nb)))
for o in out: print(o)
print('marked:',sum(o['marked'] for o in out),'of',len(out))
json.dump(out,open('/mnt/project-files/brainstorm-five/T407_output.json','w'),indent=1)
