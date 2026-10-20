"""Observe the in-word lag-5 repeats: which words, where, what they look like."""
import sys,numpy as np,collections,json
sys.path.insert(0,'/mnt/project-files/lab-architecture')
from bench.data import lp2
L=lp2(); c=L.c; img=L.page_no+17
rows=[];hits=[]
for w in range(len(L.word_lens)):
    s=L.word_start[w]; n=L.word_lens[w]
    if n<6: continue
    v=c[s:s+n]
    pairs=[(i,int(v[i])) for i in range(n-5) if v[i]==v[i+5]]
    rows.append((n,len(pairs)))
    if pairs: hits.append(dict(w=w,img=int(img[s]),n=int(n),runes=''.join(L.rows[s+k]['ch'] for k in range(n)),vals=v.tolist(),pos=[p for p,_ in pairs],val=[x for _,x in pairs],
        red=bool(L.red[s:s+n].any()),dbl=bool((v[1:]==v[:-1]).any()),line_split=len(set(L.line[s:s+n]))>1))
print('words >=6 runes',len(rows),'with a lag-5 repeat',len(hits))
# expected per length
exp=sum((n-5)/29 for n,_ in rows); obs=sum(k for _,k in rows); print('repeat pairs obs',obs,'exp %.1f'%exp)
byn=collections.defaultdict(lambda:[0,0.0]); 
for n,k in rows: byn[min(n,12)][0]+=k; byn[min(n,12)][1]+=(n-5)/29
print('by length obs/exp',{n:(o,round(e,1)) for n,(o,e) in sorted(byn.items())})
print('position of first rune',collections.Counter(p for h in hits for p in h['pos']))
print('repeated value',sorted(collections.Counter(x for h in hits for x in h['val']).items(),key=lambda t:-t[1])[:8])
print('red',sum(h['red'] for h in hits),'with doublet',sum(h['dbl'] for h in hits),'split over lines',sum(h['line_split'] for h in hits))
print('identical words among hits',[k for k,v in collections.Counter(h['runes'] for h in hits).items() if v>1])
allw=collections.Counter(''.join(L.rows[L.word_start[w]+k]['ch'] for k in range(L.word_lens[w])) for w in range(len(L.word_lens)) if L.word_lens[w]>=6)
print('repeated >=6-rune words in all LP2',[(k,v) for k,v in allw.items() if v>1])
sec=[0,729,1874,3603,5506,6527,7960,9640,12648]
print('by section',collections.Counter(int(np.searchsorted(sec,L.word_start[h['w']],side='right')) for h in hits))
# 5-gram pattern around: the rune between? print all hits
for h in hits: print(h['img'],h['n'],h['runes'],'pos',h['pos'],'val',h['val'])
json.dump(hits,open('/mnt/project-files/connected/results_lag5_words.json','w'),indent=0)
# --- follow-ups
pos_obs=collections.Counter(p for h in hits for p in h['pos'])
pos_exp=collections.Counter()
dbl_obs=0; dbl_exp=0.0; split_all=0; dh={'H1':[0,0.0],'H2':[0,0.0]}
lag_other={k:[0,0.0] for k in (4,6)}
for w in range(len(L.word_lens)):
    s=L.word_start[w]; n=L.word_lens[w]
    if n<6: continue
    v=c[s:s+n]; split_all+=len(set(L.line[s:s+n]))>1
    for i in range(n-5): pos_exp[i]+=1/29
    m=[v[i]==v[i+5] for i in range(n-5)]
    d=sum(m[i] and m[i+1] for i in range(len(m)-1)); dbl_obs+=d; e=max(n-6,0)/29**2; dbl_exp+=e
    hh='H1' if img[s]<=44 else 'H2'; dh[hh][0]+=d; dh[hh][1]+=e
    for k in (4,6):
        if n>k:
            lag_other[k][0]+=sum(v[i]==v[i+k] for i in range(n-k)); lag_other[k][1]+=(n-k)/29
print('obs/exp by start position',{p:(pos_obs[p],round(pos_exp[p],1)) for p in sorted(pos_exp) if p<8})
print('two neighbouring runes both repeating 5 later: obs',dbl_obs,'exp %.2f'%dbl_exp,'per half',{k:(v[0],round(v[1],2)) for k,v in dh.items()})
print('in-word lag 4 and 6 obs/exp',{k:(v[0],round(v[1],1)) for k,v in lag_other.items()})
print('split over lines: hits',sum(h['line_split'] for h in hits),'/',len(hits),' all >=6-rune words',split_all,'/',len(rows))
