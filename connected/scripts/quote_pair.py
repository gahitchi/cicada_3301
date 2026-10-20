"""Compare the two 14-word quotes (img 57 l8-l10, img 70 l2-l5) word by word; scan all spans and sentences for shared 4+-word length openings."""
import sys; sys.path.insert(0,'.')
exec(open('quotes.py').read().split("print('=== pairing")[0].split('for o in out: print')[0])
def word_list(a,b):
    ws=[];cur=[];inw=False
    for j in range(a+1,b+1):
        r=C[j]
        if r['kind']=='rune': cur.append(r['ch'])
        elif r['kind']!='line_end':
            if cur: ws.append(''.join(cur)); cur=[]
    if cur: ws.append(''.join(cur))
    return ws
from itertools import groupby
spans=[]
for s,grp in groupby(out,key=lambda o:o['sec']):
    g=list(grp)
    for k in range(0,len(g)-1,2): spans.append((s,g[k],g[k+1],word_list(g[k]['pos'],g[k+1]['pos'])))
for s,a,b,w in spans: print(s,'img',a['img'],'l'+a['line'],'->',b['img'],'l'+b['line'],[len(x) for x in w], w)
A=[x for x in spans if x[1]['img']==57 and x[1]['line']=='8'][0]; B=[x for x in spans if x[1]['img']==70][0]
print('\nside by side:'); 
for i,(x,y) in enumerate(zip(A[3],B[3])): print(i+1,len(x),len(y),x,y,'same length' if len(x)==len(y) else '', 'SAME WORD' if x==y else '')
# sentence openings (frame word-length sequences) across LP2: shared first 4 lengths
sys.path.insert(0,'.')
from sentences import sentences
S=[s for s in sentences() if 17<=s['img0']<=72]
op={}
for s in S:
    L=tuple(len(w) for w in s['txt'].split())[:5]  # txt for unsolved = latin; need rune lengths instead
# sentences as word-length lists (rune counts), LP2 unsolved
sents=[];cur=[];w=0;img0=None;line0=None
for r in C:
    if int(r['img'])<17 or int(r['img'])>72: continue
    k=r['kind']
    if k=='rune':
        if img0 is None: img0,line0=int(r['img']),r['line']
        w+=1
    elif k!='line_end':
        if w: cur.append(w); w=0
        if k in('clause_sep','paragraph_end','segment_end') and cur:
            sents.append((img0,line0,cur)); cur=[]; img0=None
from collections import defaultdict
print('\nsentence pairs sharing their first k word lengths (k>=4):')
for k in (4,5,6):
    d=defaultdict(list)
    for s in sents:
        if len(s[2])>=k: d[tuple(s[2][:k])].append((s[0],s[1]))
    print(' k=%d:'%k,{key:v for key,v in d.items() if len(v)>1})
qs=[(sp[1]['img'],sp[1]['line'],[len(x) for x in sp[3]]) for sp in spans if sp[0].startswith('s')]
print('quote-span pairs sharing first 4+ lengths:',[(a[:2],b[:2]) for i,a in enumerate(qs) for b in qs[i+1:] if len(a[2])>=4 and len(b[2])>=4 and a[2][:4]==b[2][:4]])
# the 5-length run 5,7,2,3,4 anywhere in LP2's word stream (any position)
seq=[x for s in sents for x in s[2]]
hits=[i for i in range(len(seq)-4) if seq[i:i+5]==[5,7,2,3,4]]
print('5,7,2,3,4 anywhere in LP2 word stream: at word indices',hits,'of',len(seq))
from collections import Counter
c5=Counter(tuple(seq[i:i+5]) for i in range(len(seq)-4))
print('distinct 5-word length runs occurring 2+ times in LP2:',sum(1 for v in c5.values() if v>1),'| max repeats',max(c5.values()))
# before/after each quote: the words just outside
for sp in spans:
    if sp[1]['img'] in(57,70) and sp[1]['line'] in('8','2'):
        a,b=sp[1]['pos'],sp[2]['pos']
        pre=''.join(x['ch'] for x in C[a-15:a+1]); post=''.join(x['ch'] for x in C[b+1:b+16])
        print('img',sp[1]['img'],'before:',pre,'| after:',post)
