import csv,collections,numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
v=np.array([int(r['value']) for r in R]); n=len(v); img=np.array([int(r['img']) for r in R])
lid=[];prev=None;c=-1
for r in R:
    k=(r['img'],r['line']); 
    if k!=prev: c+=1; prev=k
    lid.append(c)
lid=np.array(lid); lnum=np.array([int(r['line']) for r in R])
W=collections.OrderedDict()
for k,r in enumerate(R): W.setdefault(r['word_gid'],[]).append(k)
words=[w for w in W.values() if len(w)>=6]
def pairs(L):
    """all in-word distance-5 pairs; return eq/total for crossing and same-line, given line-id array L"""
    c=collections.Counter()
    for w in words:
        for j in w[:-5]:
            x='x' if L[j]!=L[j+5] else 's'; c[x+'n']+=1; c[x+'e']+=int(v[j]==v[j+5])
    return c
real=pairs(lid)
print('real: cross eq/all',real['xe'],real['xn'],' same',real['se'],real['sn'])
for h,m in (('A',img<=44),('B',img>44)):
    c=collections.Counter()
    for w in words:
        if not m[w[0]]: continue
        for j in w[:-5]:
            x='x' if lid[j]!=lid[j+5] else 's'; c[x+'n']+=1; c[x+'e']+=int(v[j]==v[j+5])
    print(h,'cross',c['xe'],'/',c['xn'],' same',c['se'],'/',c['sn'])
# control: move line breaks by s runes (line ids shifted along the stream)
print('line-break shift control (cross eq / cross pairs):')
res=[]
for s in [d for d in range(-12,13) if d]:
    L=np.roll(lid,s); c=pairs(L); res.append(c['xe']); print(s,c['xe'],c['xn'],end='; ')
print('\nshifted median',np.median(res),'>= real',sum(x>=real['xe'] for x in res),'of',len(res))
# where the break falls: t = break after rune j+t (t=0..4); position of pair in word; line number; page
E=[];B=collections.Counter()
for w in words:
    for j in w[:-5]:
        if lid[j]!=lid[j+5]:
            t=[u for u in range(5) if lid[j+u]!=lid[j+u+1]][0]
            B[t]+=1
            if v[j]==v[j+5]: E.append((int(img[j]),int(lnum[j]),t,j-w[0],len(w)))
print('break offset t, all crossing pairs',[B[t] for t in range(5)],' echo',[sum(e[2]==t for e in E) for t in range(5)])
print('echo line numbers',sorted(collections.Counter(e[1] for e in E).items()))
print('echo pages',sorted(collections.Counter(e[0] for e in E).items()))
print('echo words crossing (distinct)',len(set((e[0],e[1],e[3]-0) for e in E)))
