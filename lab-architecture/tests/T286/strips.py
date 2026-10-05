import csv, json, collections
starts=[17,20,25,32,40,44,50,57,71]; sec=lambda im: max(i for i,s in enumerate(starts) if im>=s)+1
C=[r for r in csv.DictReader(open('atomic/chars.csv'))]
iv=lambda x: int(x) if x not in ('',None) else -9
rows=[r for r in csv.DictReader(open('atomic/words.csv')) if int(r['page_start'])>=15 and r['solved']=='False']
rows.sort(key=lambda r:int(r['word_gid'])); idx={int(r['word_gid']):i for i,r in enumerate(rows)}
wimg={}; wred=collections.Counter(); wlen={int(r['word_gid']):int(r['length']) for r in rows}
for r in C:
    if r['kind']=='rune' and r['word_gid'] and int(r['word_gid']) in idx:
        g=int(r['word_gid']); wimg.setdefault(g,int(r['img'])); wred[g]+=float(r['red'] or 0)>0.5
secstart={}
for g,i in sorted(idx.items(), key=lambda x:x[1]): secstart.setdefault(sec(wimg[g]),i)
size={k:(secstart.get(k+1,len(rows))-secstart[k]) for k in range(1,10)}
def wpos(ci):
    j=ci
    while C[j]['kind']!='rune' or not C[j]['word_gid'] or int(C[j]['word_gid']) not in idx: j-=1
    g=int(C[j]['word_gid']); s=sec(wimg[g]); return s, idx[g]-secstart[s]+1
gpos={int(r['gid']):i for i,r in enumerate(C)}
marks=collections.defaultdict(list)
for t in json.load(open('atomic/derived/quotes.json'))['ticks']:
    g=int(t['char_gid']); i=gpos.get(g)
    if i is not None and 17<=iv(C[i]['img'])<=72: s,p=wpos(i); marks[s].append((p,t['kind']))
for i,r in enumerate(C):
    if not 17<=iv(r['img'])<=72: continue
    if r['kind'] in ('paragraph_end','segment_end'): s,p=wpos(i); marks[s].append((p,'para-end'))
    if r['kind']=='digit' and iv(r['img']) not in (32,66,67,68): s,p=wpos(i); marks[s].append((p,'digit '+r['ch']))
marks[4].append((0,'number block img32')); marks[8].append((0,'base-60 block img66-68'))
for p,l,c in ((20,4,25),(26,10,25),(35,6,None),(53,1,4),(61,4,10)):
    ii=[k for k,r in enumerate(C) if iv(r['page'])==p and iv(r['line'])==l and (c is None or iv(r['col'])==c)]
    i=(ii[0]-1) if c is None else ii[0]; s,pp=wpos(i); marks[s].append((pp,'COMMA'))
for g in sorted(idx, key=idx.get):
    if wred[g]>0: s=sec(wimg[g]); marks[s].append((idx[g]-secstart[s]+1, f'red{wlen[g]}'))
for s in range(1,10):
    out=[]
    for p,k in sorted(marks[s]):
        if out and k.startswith('red') and out[-1][1].startswith('red') and p==out[-1][2]+1: out[-1]=(out[-1][0], out[-1][1]+','+k[3:], p)
        else: out.append((p,k,p))
    print(f"S{s} ({size[s]} words):", '; '.join(f"{p}:{k}" for p,k,_ in out))
S=json.load(open('lab-architecture/tests/T283/sentences.json'))['lp2']
for s in (3,8):
    ss=[x for x in S if sec(x['img0'])==s]; print(f"S{s} first sentence sizes {ss[0]['words']}; last sentences (words, end img):", [(x['n'],x['img1']) for x in ss[-3:]])
