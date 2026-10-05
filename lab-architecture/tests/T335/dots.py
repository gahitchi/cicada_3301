# T335: word-dot size and height in LP2 (pixels as information): do any dots differ in size or vertical place, and where?
import csv, collections, statistics as st
M=[m for m in csv.DictReader(open('/mnt/project-files/atomic/marks.csv')) if m['kind']=='word_dot' and m['img'].isdigit() and 17<=int(m['img'])<=72]
L={}
for l in csv.DictReader(open('/mnt/project-files/atomic/lines.csv')):
    if l['y'] and l['img'].isdigit(): L[(int(l['img']),l['line'])]=float(l['y'])
print('LP2 word dots',len(M))
w=collections.Counter(int(m['x1'])-int(m['x0']) for m in M); h=collections.Counter(int(m['y1'])-int(m['y0']) for m in M)
print('width px',sorted(w.items())); print('height px',sorted(h.items()))
dy=[]
for m in M:
    k=(int(m['img']),m['line'])
    if k in L: dy.append(((int(m['y0'])+int(m['y1']))/2-L[k],m))
c=collections.Counter(round(d) for d,m in dy); print('dot centre minus line y:',sorted(c.items()))
med=st.median(d for d,m in dy)
out=[(round(d-med),m['img'],m['line'],m['x0']) for d,m in dy if abs(d-med)>8]
print('dots >8 px off the median height:',len(out),out[:30])
sz=[(int(m['x1'])-int(m['x0']))*(int(m['y1'])-int(m['y0'])) for m in M]; ms=st.median(sz)
big=[(m['img'],m['line'],m['x0'],s) for s,m in zip(sz,M) if s>2*ms or s<ms/2]; print('median box',ms,'boxes >2x or <0.5x median:',len(big),big[:30])
A=[d for d,m in dy if int(m['img'])<=44]; B=[d for d,m in dy if int(m['img'])>44]; print('median height A',st.median(A),'B',st.median(B))
