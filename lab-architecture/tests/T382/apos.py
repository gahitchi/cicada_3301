# T359 part 1: build units in the word stream: quote spans (paired double ticks), comma pieces, list items, red titles, sentences, paragraphs, sections
import csv, collections, json
A='/mnt/project-files/atomic/'
C=[c for c in csv.DictReader(open(A+'chars.csv')) if c['img'].isdigit() and 17<=int(c['img'])<=72]
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
M=[m for m in csv.DictReader(open(A+'marks.csv')) if m['img'].isdigit() and 17<=int(m['img'])<=72 and m['kind'] in ('tick','cluster3')]
W=list(collections.OrderedDict((r['word_gid'],None) for r in R))
widx={g:i for i,g in enumerate(W)}
# char position -> word index of the next rune after (img,line,col)
pos={}
for k,c in enumerate(C): pos[(c['img'],c['line'],c['col'])]=k
rune_at={}
for r in R: rune_at[(r['img'],r['line'],r['col'])]=r['word_gid']
def next_word(img,line,col):
    k=pos.get((img,line,col))
    if k is None: return None
    for c in C[k+1:]:
        if c['kind']=='rune': return widx[rune_at[(c['img'],c['line'],c['col'])]]
grp=collections.Counter((m['img'],m['line'],m['after_col'],m['kind']) for m in M)
quotes=[]; commas=[]; apos=[]
for (img,line,col,kind),c in sorted(grp.items(),key=lambda t:(int(t[0][0]),int(t[0][1]),int(t[0][2]))):
    w=next_word(img,line,col)
    if kind=='cluster3': commas.append(w)
    elif c>=2: quotes.append((img,line,col,w,C[pos[(img,line,col)]]['ch']))
    else: apos.append((img,line,col,w))
import numpy as np
print('single ticks (img,line,col,next word index):',apos)
Q=[q[3] for q in quotes]; spans=[(Q[i],Q[i+1]) for i in range(0,len(Q)-1,2)]
print('quote spans (word index):',spans)
def dist(w):
    return min(0 if a<=w<=b else min(abs(w-a),abs(w-b)) for a,b in spans)
sec=lambda img:(1 if img<=19 else 2 if img<=24 else 3 if img<=31 else 4 if img<=39 else 5 if img<=43 else 6 if img<=49 else 7 if img<=56 else 8 if img<=70 else 9)
wimg=[None]*len(W)
for r in R:
    i=widx[r['word_gid']]
    if wimg[i] is None: wimg[i]=int(r['img'])
rng=np.random.default_rng(11)
for img,line,col,w in apos:
    if w is None: print('tick',img,line,col,'not placed'); continue
    s=sec(int(img)); pool=[i for i in range(len(W)) if sec(wimg[i])==s]
    d=[dist(int(x)) for x in rng.choice(pool,200)]
    print(f"tick img {img} line {line} (s{s}): word {w}, distance to nearest quote span {dist(w)}; random words in s{s}: median {np.median(d)}, within 11: {sum(x<=11 for x in d)}/200")
