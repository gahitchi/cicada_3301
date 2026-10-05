import csv,json
A='/mnt/project-files/atomic/'
C=[x for x in csv.DictReader(open(A+'chars.csv')) if 17<=int(x['img'])<=72]
M=[x for x in csv.DictReader(open(A+'marks.csv')) if 17<=int(x['img'])<=72 and x['kind']!='word_dot']
# all clause/paragraph ends: which mark sits there
pos={(x['page'],x['line'],x['col']):i for i,x in enumerate(C)}
at={}
for m in M:
    i=pos.get((m['page'],m['line'],m['after_col']))
    if i is not None: at.setdefault(i,[]).append(m)
ends=[i for i,x in enumerate(C) if x['kind'] in('paragraph_end','segment_end')]
for i in ends:
    j=i-1
    while C[j]['kind'] in('line_end','paragraph_end','segment_end','page_end','clause_sep'): j-=1
    ms=[(m['kind'],m['pattern'][-12:],'red' if float(m['red'] or 0)>.3 else 'blk') for m in at.get(j,[])]
    print('END',C[i]['kind'],C[i]['img'],C[i]['line'],ms)
print('img70 marks:',[(m['kind'],m['x0'],m['y0'],m['n'],m['red']) for m in M if m['img']=='70' and 1550<int(m['y0'])<1800])
print('img24 L9 marks:',[(m['kind'],m['x0'],m['n'],m['red']) for m in M if m['img']=='24' and 2440<int(m['y0'])<2600])
print('img32 L0 marks:',[(m['kind'],m['x0'],m['n'],m['red']) for m in M if m['img']=='32' and 650<int(m['y0'])<800])
