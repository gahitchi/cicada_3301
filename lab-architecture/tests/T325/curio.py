# T325: lag-5 echo words and half-A word-length lag 12 against layout units (raw counts)
import csv, json, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72]
L=[l for l in csv.DictReader(open(A+'lines.csv')) if l['y'] and 17<=int(l['img'])<=72]
ly={(int(l['img']),int(l['line'])):int(l['y']) for l in L}
gapbefore={}; 
by=collections.defaultdict(list)
for (i,ln),y in ly.items(): by[i].append((y,ln))
for i,v in by.items():
    v.sort()
    for (ya,la),(yb,lb) in zip(v,v[1:]): gapbefore[(i,lb)]=yb-ya
exc={17,31,40,43,56,71}; first={17,20,25,32,40,44,50,57,71}; last={19,24,31,39,43,49,56,70,72}
words=collections.OrderedDict()
for r in R:
    w=int(r['word_gid']); words.setdefault(w,[]).append(r)
def cats(rs):
    i=int(rs[0]['img']); lines=sorted(set(int(r['line']) for r in rs))
    lineset=[(i,l) for l in lines]
    linerunes={}
    return dict(img=i,split=len(lines)>1 or len(set(r['img'] for r in rs))>1,
        page_split=len(set(r['img'] for r in rs))>1,
        exc=i in exc, edge=i in first or i in last,
        after244=any(230<=gapbefore.get(k,0)<=250 or 480<=gapbefore.get(k,0)<=495 for k in lineset),
        after224=any(220<=gapbefore.get(k,0)<=226 for k in lineset),
        half='A' if i<=44 else 'B')
# line start / end: is the word first or last on its line
first_on_line=set(); last_on_line=set()
cur=collections.defaultdict(list)
for r in R: cur[(r['img'],r['line'])].append(int(r['word_gid']))
for k,v in cur.items(): first_on_line.add(v[0]); last_on_line.add(v[-1])
hits=json.load(open('/mnt/project-files/connected/results_lag5_words.json'))
key={(int(rs[0]['img']),''.join(r['ch'] for r in rs)):w for w,rs in words.items()}
hw=set(key.get((h['img'],h['runes'])) for h in hits)-{None}
print('matched hits',len(hw),'of',len(hits))
long=[w for w,rs in words.items() if len(rs)>=6]
def tally(ws):
    t=collections.Counter()
    for w in ws:
        c=cats(words[w]); t['n']+=1
        for k in ('split','page_split','exc','edge','after244','after224'): t[k]+=c[k]
        t['half'+c['half']]+=1; t['line_first']+=w in first_on_line; t['line_last']+=w in last_on_line
    return dict(t)
print('lag-5 hit words (93):',tally([w for w in long if w in hw]))
print('all 6+ rune words (815):',tally(long))
bi=[h['w'] for h in hits if h.get('bigram') ] 
# bigram-echo words: recompute directly (two neighbours repeat 5 later)
be=[]
for w in long:
    v=[int(r['value']) for r in words[w]]
    if any(v[k]==v[k+5] and v[k+1]==v[k+6] for k in range(len(v)-6)): be.append(w)
print('bigram-echo words:',len(be),[(int(words[w][0]['img']),int(words[w][0]['line'])) for w in be])
print('   ',tally(be))
# word-length lag 12 on half A: contributions
wl=[(w,len(rs),int(rs[0]['img']),int(rs[0]['line'])) for w,rs in words.items()]
for half,(lo,hi) in (('A',(17,44)),('B',(45,72))):
    s=[x for x in wl if lo<=x[2]<=hi]; x=np.array([t[1] for t in s],float); z=(x-x.mean())/x.std()
    c=z[:-12]*z[12:]; print(f'half {half}: lag-12 word-length autocorr {c.mean():.4f}, n {len(c)}')
    # contributions by whether the 12-word span crosses a page / starts at a line start / touches an exception page
    cross=np.array([s[k][2]!=s[k+12][2] for k in range(len(c))]); exc_t=np.array([s[k][2] in exc or s[k+12][2] in exc for k in range(len(c))])
    ls=np.array([s[k][0] in first_on_line for k in range(len(c))])
    for nm,m in (('span crosses page',cross),('touches exception page',exc_t),('starts at line start',ls)):
        print(f'   {nm}: n {m.sum()} mean {c[m].mean():.4f} | others n {(~m).sum()} mean {c[~m].mean():.4f}')
    # by page: which pages carry most
    pc=collections.defaultdict(float)
    for k in range(len(c)): pc[s[k][2]]+=c[k]
    top=sorted(pc.items(),key=lambda t:-t[1])[:6]; print('   pages with largest positive sum',[(p,round(v,1)) for p,v in top])
    # words per line on this half
    wpl=[len(set(v)) for k,v in cur.items() if lo<=int(k[0])<=hi]; print(f'   words per line mean {np.mean(wpl):.2f}; 12 words = {12/np.mean(wpl):.2f} lines')
