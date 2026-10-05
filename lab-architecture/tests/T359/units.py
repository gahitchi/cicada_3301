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
print('double-tick marks',len(quotes),quotes); print('single ticks',apos); print('commas before word',commas)
json.dump(dict(quotes=quotes,commas=commas),open('/mnt/project-files/lab-architecture/tests/T359/marks.json','w'))
