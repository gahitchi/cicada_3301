"""15 Oct: LP2 quote marks (doubled ticks) read as spans; LP1 koans as template. Observation only."""
import csv
C=list(csv.DictReader(open('/mnt/project-files/atomic/chars.csv')))
M=[r for r in csv.DictReader(open('/mnt/project-files/atomic/marks.csv')) if r['kind']=='tick' and r['img'] and r['in_text_band']=='True']
idx={(r['page'],r['line'],r['col']):i for i,r in enumerate(C)}
G=[r for r in csv.DictReader(open('/mnt/project-files/atomic/marks.csv')) if r['kind']=='grid' and r['line']]
gpos=set(idx.get((r['page'],r['line'],str(max(int(r['after_col']),0)))) for r in G)
# doubled ticks = one quote mark; keep one per (page,line,after_col)
seen={};Q=[]
for r in M:
    k=(r['page'],r['line'],r['after_col'])
    seen.setdefault(k,[]).append(r)
for k,v in seen.items():
    if len(v)==2:
        i=idx.get((k[0],k[1],str(max(int(k[2]),0))))
        if int(k[2])<0: i=i-1 if i is not None else None   # before first char of line
        Q.append((i,int(C[i]['img'])))
Q.sort()
secs=[(6,9,'KOAN1'),(14,15,'KOAN2'),(1,1,'WARN'),(17,19,'s1'),(20,24,'s2'),(25,31,'s3'),(32,39,'s4'),(40,43,'s5'),(44,49,'s6'),(50,56,'s7'),(57,70,'s8'),(71,72,'s9')]
def sec(img): return next(n for a,b,n in secs if a<=img<=b)
def words_between(a,b):
    w=0;inw=False;sent=0;red=False;para=False;orn=False
    for j in range(a+1,b+1):
        k=C[j]['kind']
        if k=='rune':
            if not inw: w+=1; inw=True
            red|=float(C[j]['red'] or 0)>.5
        else:
            if k!='line_end': inw=False
            if k=='clause_sep': sent+=1
            if k in('paragraph_end','segment_end'): para=True
        if j in gpos: orn=True
    return w,sent,red,para,orn
def nxt(i):  # first non-line_end char after the mark
    j=i+1
    while C[j]['kind']=='line_end': j+=1
    return C[j]['kind']
def prv(i):
    j=i
    while C[j]['kind']=='line_end': j-=1
    return C[j]['kind']
out=[]
for n,(i,img) in enumerate(Q):
    role='open' if n%2==0 else 'close'
    out.append(dict(n=n,img=img,line=C[i]['line'],sec=sec(img),role=role,before=prv(i),after=nxt(i),pos=i))
for o in out: print(o['sec'],o['img'],'line',o['line'],o['role'],'after a',o['before'],'| then',o['after'])
print('--- spans (open->close) and gaps to next span')
for a,b,c in zip(out[0::2],out[1::2],out[2::2]+[None]):
    w,s,_,_,_=words_between(a['pos'],b['pos'])
    span=f"{a['sec']} img {a['img']}-{b['img']}: {w} words, {s} sentence marks inside; opens after {a['before']}, closes then {b['after']}"
    if c and c['sec']==a['sec']:
        gw,gs,gr,gp,go=words_between(b['pos'],c['pos']); span+=f" | gap to next: {gw} words, {gs} sentence marks, red {gr}, paragraph {gp}, ornament {go}"
    print(span)
print('=== pairing inside each section (marks alternate open/close within a section)')
from itertools import groupby
for s,grp in groupby(out,key=lambda o:o['sec']):
    g=list(grp)
    print(s,len(g),'marks')
    for k in range(0,len(g)-1,2):
        a,b=g[k],g[k+1]; w,st,_,_,_=words_between(a['pos'],b['pos'])
        line=f"  span img {a['img']} l{a['line']} -> img {b['img']} l{b['line']}: {w} words, {st} sentence marks inside; open sits after {a['before']}, close is followed by {b['after']}"
        if k+2<len(g):
            gw,gs,gr,gp,go=words_between(b['pos'],g[k+2]['pos']); line+=f" | gap: {gw} words, {gs} sentence marks, red={gr}, paragraph={gp}, ornament={go}"
        print(line)
