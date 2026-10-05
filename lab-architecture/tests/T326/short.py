# T326: where LP2's short words sit (raw), and the line-end word-break convention checked on LP1's solved text
import csv, collections
A='/mnt/project-files/atomic/'
C=list(csv.DictReader(open(A+'chars.csv')))
W={int(w['word_gid']):w for w in csv.DictReader(open(A+'words.csv'))}
sec=lambda i:(1 if i<=19 else 2 if i<=24 else 3 if i<=31 else 4 if i<=39 else 5 if i<=43 else 6 if i<=49 else 7 if i<=56 else 8 if i<=70 else 9)
kind={1:'P',2:'M',3:'M',4:'M',5:'P',6:'P',7:'M',8:'M',9:'P'}
# sequence of tokens per LP2 in reading order: words with left/right neighbour mark
seq=[]; prev=None
toks=[c for c in C if 17<=int(c['img'])<=72]
words=[]; cur=None
for c in toks:
    k=c['kind']
    if k=='rune':
        g=int(c['word_gid'])
        if cur is None or cur['g']!=g:
            cur=dict(g=g,img=int(c['img']),n=0,before=prev,after=None,lines=set()); words.append(cur)
        cur['n']+=1; cur['lines'].add((c['img'],c['line'])); prev=None
    else:
        if cur is not None and cur['after'] is None: cur['after']=k if k!='line_end' else (cur['after'] or None)
        if k!='line_end': prev=k if prev is None else prev
        if k=='line_end': 
            if cur is not None: cur.setdefault('le',True)
        if k in ('word_sep','clause_sep','paragraph_end','segment_end','page_end','digit','latin'):
            cur=None if k!='line_end' else cur
# simpler marks: what precedes each word (word_sep / clause_sep / para / start)
L=collections.Counter(w['n'] for w in words)
print('LP2 words',len(words),'by length 1..12:',[L[k] for k in range(1,13)])
for h,(lo,hi) in (('A',(17,44)),('B',(45,72))):
    ws=[w for w in words if lo<=w['img']<=hi]; c=collections.Counter(w['n'] for w in ws)
    print(f' half {h}: n {len(ws)}; 1..8: {[c[k] for k in range(1,9)]}')
for s in range(1,10):
    ws=[w for w in words if sec(w['img'])==s]; c=collections.Counter(w['n'] for w in ws)
    print(f' s{s} {kind[s]}: n {len(ws)}; 1,2,3-rune: {c[1]},{c[2]},{c[3]}; 8+: {sum(v for k,v in c.items() if k>=8)}')
for k in ('P','M'):
    ws=[w for w in words if kind[sec(w['img'])]==k]; c=collections.Counter(w['n'] for w in ws)
    print(f' {k}: n {len(ws)}; 1..8: {[c[x] for x in range(1,9)]}')
# split over line: lengths
sp=[w for w in words if len(w['lines'])>1]; c=collections.Counter(w['n'] for w in sp)
print('split over a line break:',len(sp),'by length 2..16:',[c[k] for k in range(2,17)])
# what precedes: first word after a clause mark vs after a word dot
