import csv,json,collections
A='/mnt/project-files/atomic/'
C=[x for x in csv.DictReader(open(A+'chars.csv')) if 17<=int(x['img'])<=72]
L=json.load(open('layer.json')); G=json.load(open('grids.json'))
M=[x for x in csv.DictReader(open(A+'marks.csv')) if 17<=int(x['img'])<=72 and x['kind']=='grid']
Q=json.load(open(A+'derived/quotes.json'))['ticks']; CG={x['gid']:x for x in C}
P=collections.defaultdict(lambda: collections.defaultdict(int))
for r in L['runs']: P[r['img']]['runs']+=1; P[r['img']]['drop']+=int(r['dropcap'])
for m in M:
    i=int(m['img']); n=int(m['n'])
    if float(m['red'])<.3: P[i]['gblk']+=1
    elif n==10: P[i]['g10']+=1
    else: P[i]['g13']+=1
for x in C:
    if x['kind']=='paragraph_end': P[int(x['img'])]['para']+=1
for t in Q:
    c=CG.get(str(t['char_gid']))
    if c: P[int(c['img'])]['q' if t['kind']=='quote' else 'a']+=1
for i in (22,28,37,55,63): P[i]['comma']+=1
R=[x for x in csv.DictReader(open(A+'runes.csv')) if 17<=int(x['img'])<=72]
first={};last={}
for x in R: first.setdefault(int(x['img']),x); last[int(x['img'])]=x
sec={17:(1,'P'),20:(2,'M'),25:(3,'M'),32:(4,'M'),40:(5,'P'),44:(6,'P'),50:(7,'M'),57:(8,'M'),71:(9,'P')}
num={27:'7',32:'4x4 ●3299',53:'list ●1',54:'list ●2-4',55:'list ●5',66:'base-60',67:'base-60',68:'base-60'}
pic={}
for p in range(17,20): pic[p]='cross fr'
pic[19]='cross fr + CICADA'
for p in range(20,25): pic[p]='scroll fr'
pic[24]='scroll fr (variant) + 5 dots'
for p in range(25,32): pic[p]='trees fr'
pic[31]='trees fr + mayfly'
pic[32]='∞ under block'; pic[39]='corpse, fallen cross'; pic[40]='5 dots'
for p in (41,42,43): pic[p]='insect fr'
pic[44]='cicada WING'; pic[49]='blurred tree'
for p in range(50,57): pic[p]='rows fr'
for p in range(57,73): pic[p]='vine fr'
pic[70]='vine fr + CICADA'; pic[72]='vine fr + CICADA'
out=[]; cur=None
for p in range(17,73):
    if p in sec: cur=sec[p]
    d=P[p]
    out.append(dict(img=p,sec=cur[0],kind=cur[1],start=p in sec,runs=d['runs'],drop=d['drop'],
      sr=p in first and float(first[p]['red'] or 0)>.3, er=p in last and float(last[p]['red'] or 0)>.3,
      g13=d['g13'],g10=d['g10'],gblk=d['gblk'],num=num.get(p,''),comma=d['comma'],q=d['q'],a=d['a'],para=d['para'],pic=pic.get(p,'')))
json.dump(out,open('strips_data.json','w'),indent=0)
print(sum(o['runs'] for o in out),sum(o['drop'] for o in out),sum(o['g13']+o['g10']+o['gblk'] for o in out),sum(o['para'] for o in out),sum(o['q'] for o in out),sum(o['a'] for o in out))
