"""T290: LP2 red layer in reading order: red rune runs, drop caps, red grids, red digits."""
import csv,json,collections
A='/mnt/project-files/atomic/'
C=[x for x in csv.DictReader(open(A+'chars.csv')) if 17<=int(x['img'])<=72]
runs=[];cur=None
for i,x in enumerate(C):
    if x['kind']!='rune': 
        if cur and x['kind'] in('clause_sep','paragraph_end','segment_end','page_end'):
            cur['ends_with']=x['kind']; cur['words']=len(cur['words']); runs.append(cur); cur=None
        continue
    r=float(x['red'] or 0)>0.3
    if r and cur and x['dropcap']=='True':
        cur['words']=len(cur['words']);runs.append(cur);cur=None
    if r:
        if cur is None:
            prev=[y['kind'] for y in C[max(0,i-3):i] if y['kind']!='word_sep']
            cur=dict(img=int(x['img']),page=int(x['page']),line=int(x['line']),seg=int(x['segment']),par=int(x['paragraph']),start_gid=int(x['rune_gid']),runes=0,words=set(),dropcap=x['dropcap']=='True',text='',before=prev[-1] if prev else '',ends_with='')
        cur['runes']+=1;cur['words'].add(int(x['word_gid']));cur['text']+=x['latin'] or x['ch'];cur['last_line']=int(x['line']);cur['last_img']=int(x['img'])
    elif cur:
        cur['ends_with']=cur['ends_with'] or 'mid-sentence';cur['words']=len(cur['words']);runs.append(cur);cur=None
if cur: cur['words']=len(cur['words']);runs.append(cur)
for r in runs: print(r['img'],r['page'],'L%d-%d'%(r['line'],r['last_line']),'seg',r['seg'],'par',r['par'],'runes',r['runes'],'words',r['words'],'drop' if r['dropcap'] else '','before',r['before'],'end',r['ends_with'],r['text'][:40])
M=[x for x in csv.DictReader(open(A+'marks.csv')) if 17<=int(x['img'])<=72 and x['kind']=='grid']
json.dump(dict(runs=runs,grids=M),open('layer.json','w'),indent=0)
print(len(runs),'runs',sum(r['runes'] for r in runs),'red runes')
