import csv,json,collections
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
leak=set(); [leak.update((d['i'],d['i']+1)) for d in json.load(open('T356/doublets.json'))]
sec_first={17,20,25,32,40,44,50,57,71}
def feats(idx):
    f=set(); rs=[R[k] for k in idx]
    if any(r['red'] not in ('','0','0.0','False') for r in rs): f.add('red')
    if any(k in leak for k in idx): f.add('leak')
    return f
def build(key):
    U=collections.OrderedDict()
    for k,r in enumerate(R): U.setdefault(key(r),[]).append(k)
    return list(U.values())
units={'rune':[[k] for k in range(len(R))],'word':build(lambda r:r['word_gid']),'line':build(lambda r:(r['img'],r['line'])),'clause':build(lambda r:r['clause_gid'])}
for name,U in units.items():
    F=[]
    for j,idx in enumerate(U):
        f=feats(idx); im=int(R[idx[0]]['img'])
        if j==0 or int(R[U[j-1][-1]]['img'])!=im: f.add('page first'); 
        if j==len(U)-1 or int(R[U[j+1][0]]['img'])!=int(R[idx[-1]]['img']): f.add('page last')
        if f & {'page first'} and im in sec_first: f.add('section first')
        if j==0 or R[U[j-1][-1]]['clause_gid']!=R[idx[0]]['clause_gid']: f.add('clause first')
        F.append(f)
    base=sum(1 for f in F if f)
    out=[f"{name}: {len(U)} units, {base} carry a feature"]
    for p in (19,541):
        if p<=len(U):
            idx=U[p-1]; r=R[idx[0]]
            out.append(f"#{p}: img {r['img']} line {r['line']} runes {''.join(R[k]['ch'] for k in idx)[:30]} -> {sorted(F[p-1]) or 'none'}")
    print(' | '.join(out))
