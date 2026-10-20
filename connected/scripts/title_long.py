# Overnight 19-20 Oct: red title followed by a long sentence, LP1 vs LP2 (raw word counts; words by word_gid)
import csv,collections
C=list(csv.DictReader(open('/mnt/project-files/atomic/chars.csv')))
S=[];cur=None
for r in C:
    k=r['kind']
    if k=='rune':
        if cur is None: cur=dict(img=int(r['img']),line=r['line'],w=set(),red=0,n=0,txt='')
        if r['word_gid'] not in cur['w']: cur['txt']+=' '
        cur['w'].add(r['word_gid']); cur['n']+=1; cur['red']+=float(r['red'] or 0)>0.5; cur['txt']+=(r['plain_latin'] or '')
    elif k in('clause_sep','paragraph_end','segment_end'):
        if cur: S.append(cur); cur=None
if cur: S.append(cur)
for s in S: s['nw']=len(s['w'])
def part(i): return 'LP1' if i<17 else ('LP2' if i<73 else 'END')
for P in ('LP1','LP2','END'):
    ss=[s for s in S if part(s['img'])==P]
    allw=sorted(s['nw'] for s in ss)
    print(P,'sentences',len(ss),'median words',allw[len(allw)//2],'mean %.1f'%(sum(allw)/len(allw)))
    for i,s in enumerate(ss):
        if s['red']>0 and s['red']>=s['n']*0.5:
            nxt=ss[i+1] if i+1<len(ss) else None
            print('  red sentence img %d l%s: %d words "%s" -> next %s words "%s"'%(s['img'],s['line'],s['nw'],s['txt'][:40],nxt['nw'] if nxt else '-',(nxt['txt'][:50] if nxt else '')))
