# Overnight 19-20 Oct: do LP2's text rules hold on LP1's solved pages? (comma = three-dot mark; red starts; paragraphs)
import csv,collections,sys
sys.path.insert(0,'/mnt/project-files/connected/scripts')
A='/mnt/project-files/atomic/'
C=list(csv.DictReader(open(A+'chars.csv')))
M=[r for r in csv.DictReader(open(A+'marks.csv')) if r['kind']=='cluster3' and r['in_text_band']=='True']
SEC={**{i:'L0' for i in [1]},**{i:'L1' for i in [3,4]},5:'L2',**{i:'L3' for i in [6,7,8,9]},**{i:'L4' for i in [10,11,12,13]},14:'L5',15:'L5',16:'L6'}
for s,(a,b) in {1:(17,19),2:(20,24),3:(25,31),4:(32,39),5:(40,43),6:(44,49),7:(50,56),8:(57,70),9:(71,72),10:(73,73),11:(74,74)}.items():
    for i in range(a,b+1): SEC[i]='s%d'%s
runes=[r for r in C if r['kind']=='rune']
# red starts: a red rune whose previous rune is not red
red=[]
for i,r in enumerate(runes):
    isr=r['red'] not in ('','0','0.0','False')
    prev=i>0 and runes[i-1]['red'] not in ('','0','0.0','False')
    if isr and not prev: red.append(i)
# group red starts per section
bysec=collections.defaultdict(list)
for i in red: bysec[SEC.get(int(runes[i]['img']),'?')].append(i)
# commas -> rune index (first rune on that img/line with that char, last occurrence before line end is ambiguous; take all matches)
def comma_idx(m):
    x0=float(m['x0'])
    cands=[i for i,r in enumerate(runes) if r['img']==m['img'] and r['line']==m['line'] and r['x'] and float(r['x'])<x0]
    return [max(cands,key=lambda i:float(runes[i]['x']))] if cands else []
out=[]
for m in M:
    c=comma_idx(m)
    if not c: out.append((m['img'],m['line'],'unmatched')); continue
    i=c[0]; sec=SEC[int(m['img'])]
    rs=[x for x in bysec[sec] if x<=i]
    out.append((m['img'],m['line'],sec,'rune',i,'para',runes[i]['paragraph'],'after red start no.',len(rs),'of',len(bysec[sec]),'word',runes[i]['word_gid'],runes[i]['plain_latin']))
for o in out: print(*o)
print()
for sec in ['L0','L1','L2','L3','L4','L5','L6']+['s%d'%k for k in range(1,12)]:
    rs=bysec[sec]
    print(sec,'red starts',[(runes[i]['img'],runes[i]['line'],runes[i]['paragraph']) for i in rs])
