# T381: LP1 plaintext step 12 up close: pairs, residues, every-12th rows, page layout. Texts = segments 0 WARNING, 1 WELCOME, 3 KOAN, 4 LOSS.
import csv,collections,numpy as np
A='/mnt/project-files/atomic/'
L=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune' and (int(r['img'])<=16 or int(r['img'])>=73) and r['plain_value']!='']
V=collections.OrderedDict()
for r in L:
    k=(r['segment'],r['word_gid'])
    if k not in V: V[k]=dict(seg=r['segment'],img=int(r['img']),line=r['line'],w='',n=0,gp=0,first=r['plain_latin'],red=r['red'])
    V[k]['w']+=r['plain_latin']; V[k]['n']+=1; V[k]['gp']+=int(r['prime'] or 0) if False else 0
G=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
for r in L: pass
# gematria sums from plain_value
gs=collections.Counter()
for r in L: gs[(r['segment'],r['word_gid'])]+=G[int(r['plain_value'])]
for k in V: V[k]['gp']=gs[k]
allw=list(V.values()); x=np.array([w['n'] for w in allw],float); mu,sd=x.mean(),x.std()
isp=lambda n:n>1 and all(n%d for d in range(2,int(n**.5)+1))
TITLE={'0':2,'1':1,'3':2,'4':4}
for s in ('0','1','3','4'):
    T=[w for w in allw if w['seg']==s]; n=len(T); z=(np.array([w['n'] for w in T])-mu)/sd
    pr=sorted(((z[i]*z[i+12],i) for i in range(n-12)),reverse=True)[:6]
    print(f"\n== seg {s}: {n} words, imgs {sorted(set(w['img'] for w in T))}, lag12 within text {np.mean(z[:-12]*z[12:]):.3f}")
    print(' (a) top pairs:',[(T[i]['w'],T[i+12]['w'],i) for v,i in pr])
    for off,lab in ((0,'from text start'),(TITLE[s],'after title')):
        c=collections.Counter((i-off)%12 for i in range(off,n) if T[i]['n']>=8)
        print(f" (b) 8+ rune words by residue {lab}:",[c[k] for k in range(12)])
    rows=[[T[i] for i in range(k,n,12)] for k in range(12)]
    ml=[np.mean([w['n'] for w in r]) for r in rows]; pp=[sum(isp(w['gp']) for w in r) for r in rows]; sz=[len(r) for r in rows]
    print(' (c) row mean length',np.round(ml,2).tolist(),' prime-sum words per row',pp,' row sizes',sz)
    best=int(np.argmax(ml)); print('     longest row',best,':',' '.join(w['w'] for w in rows[best]))
# (d) layout
Ls=[r for r in csv.DictReader(open(A+'lines.csv')) if int(r['img'])<=16]
wpl=collections.defaultdict(list)
for r in Ls: wpl[int(r['img'])].append(r['text'].count('-')+r['text'].count('.')+1)
print('\n(d) LP1 runes per line median by page',{i:int(np.median([int(r['n_runes']) for r in Ls if int(r['img'])==i])) for i in sorted(wpl)})
print('    lines per page',{i:len(v) for i,v in wpl.items()})
print('    mean word length LP1 plaintext %.2f runes -> 12 words ~ %.0f runes'%(mu,12*mu))
