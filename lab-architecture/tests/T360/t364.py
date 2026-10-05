import csv,collections,numpy as np
L=[r for r in csv.DictReader(open('/mnt/project-files/atomic/lines.csv')) if 17<=int(r['img'])<=72]
P=collections.defaultdict(list)
for r in L: P[int(r['img'])].append(r)
last={19,24,31,39,43,49,56,70,72}
rows=[]
for i in sorted(P):
    al=P[i]; ls=[r for r in al if r['y'] and r['x_end_img']]
    if not ls: print('no geometry',i,len(al)); continue
    ys=[int(float(r['y'])) for r in ls]; xe=[int(float(r['x_end_img'])) for r in ls]
    rows.append((i,len(al),max(ys),xe[-1],int(np.median(xe)),sum(int(r['n_runes']) for r in al),sum(int(r['n_chars']) for r in al),len(ls)))
print('img nlines last_y lastline_xend median_xend runes chars')
full=[r for r in rows if r[1]==12]
for r in rows:
    if r[0] in (43,56) or r[0] in last: print(r, 'LAST' if r[0] in last else '')
xs=np.array([r[2] for r in rows]); print('last_y dist all pages: max',xs.max(),'sorted top 8',sorted(((r[2],r[0]) for r in rows),reverse=True)[:8])
print('12-line pages',len(full),'last_y range',min(r[2] for r in full),max(r[2] for r in full))
print('lines-per-page counts',collections.Counter(r[1] for r in rows))
print('chars per page top 8',sorted(((r[6],r[0]) for r in rows),reverse=True)[:8])
print('last-line xend: pages whose last line reaches >= median line end',[(r[0],r[3]) for r in rows if r[3]>=r[4]-20][:60])
