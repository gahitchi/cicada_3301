import csv,json
A='/mnt/project-files/atomic/'
C=[x for x in csv.DictReader(open(A+'chars.csv')) if 17<=int(x['img'])<=72]
pos={(x['page'],x['line'],x['col']):i for i,x in enumerate(C)}
G=json.load(open('layer.json'))['grids']
out=[]
for g in G:
    t={'.o./.../o.o/.o./.../o.o/.o./.../o.o/.../.o./o.o/.../.o.':'A13','.o./.../o.o/.o./.../o.o/.o./.../o.o/.../ooo/.../.../.o.':'B13'}.get(g['pattern'],'C10')
    i=pos.get((g['page'],g['line'],g['after_col']))
    if i is None: print('nopos',g['img'],g['page'],g['line'],g['after_col']); continue
    prv=C[i]; nxt=[y for y in C[i+1:i+4]]
    nk=[y['kind'] for y in nxt]
    nr=next((y for y in C[i+1:] if y['kind']=='rune'),None)
    o=dict(img=int(g['img']),page=int(g['page']),line=int(g['line']),type=t,red=float(g['red'])>0.3,
      after=prv['kind'],after_red=float(prv['red'] or 0)>0.3,next_kinds=nk,next_rune_red=float(nr['red'] or 0)>0.3 if nr else None,next_dropcap=nr['dropcap']=='True' if nr else None,seg=prv['segment'],par=prv['paragraph'])
    out.append(o);print(o)
json.dump(out,open('grids.json','w'),indent=0)
