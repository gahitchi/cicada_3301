# T356: every LP2 cipher doublet (equal neighbours in reading order) by place, vs boundary-shift control and even avoidance; overlap with lag-5 echo words
import csv, collections, json, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
v=np.array([int(r['value']) for r in R]); n=len(v)
sec=lambda i:(1 if i<=19 else 2 if i<=24 else 3 if i<=31 else 4 if i<=39 else 5 if i<=43 else 6 if i<=49 else 7 if i<=56 else 8 if i<=70 else 9)
def place(i):
    a,b=R[i],R[i+1]
    if a['img']!=b['img']: return 'page break'
    if a['line']!=b['line']: return 'line break'+(' (in word)' if a['word_gid']==b['word_gid'] else '')
    if a['word_gid']==b['word_gid']: return 'in word'
    if a['clause_gid']!=b['clause_gid']: return 'sentence mark'
    return 'word dot'
slots=collections.Counter(); hits=collections.Counter(); H=collections.Counter(); HS=collections.Counter(); D=[]
for i in range(n-1):
    p=place(i); h='A' if int(R[i]['img'])<=44 else 'B'; slots[p]+=1; HS[(h,p)]+=1
    if v[i]==v[i+1]:
        hits[p]+=1; H[(h,p)]+=1
        w=[r for r in R if r['word_gid']==R[i]['word_gid']] if p=='in word' else None
        D.append(dict(i=i,img=int(R[i]['img']),line=R[i]['line'],sec=sec(int(R[i]['img'])),half=h,place=p,rune=R[i]['ch'],pos=int(R[i]['pos_in_word']) if R[i]['pos_in_word'] else None,wlen=int(R[i]['word_len']) if R[i]['word_len'] else None,word_gid=R[i]['word_gid'],next_word=R[i+1]['word_gid']))
tot=sum(hits.values()); tsl=sum(slots.values())
print('doublets',tot,'of',tsl,'neighbour slots; even avoidance would give each place its slot share')
for p in slots: print(f'  {p}: {hits[p]} / {slots[p]} slots (even share {tot*slots[p]/tsl:.1f}); A {H[("A",p)]}/{HS[("A",p)]}, B {H[("B",p)]}/{HS[("B",p)]}')
iw=[d for d in D if d['place'] in ('in word','line break (in word)')]
print('in-word doublets: position in word (0 = first pair)',sorted(collections.Counter(d['pos'] for d in iw).items()),'; word lengths',sorted(collections.Counter(d['wlen'] for d in iw).items()))
print('by section',sorted(collections.Counter(d['sec'] for d in D).items()))
# boundary shift control (in-word lag 1)
W=collections.OrderedDict()
for k,r in enumerate(R): W.setdefault(r['word_gid'],[]).append(k)
st=np.array([w[0] for w in W.values()]); ln=np.array([len(w) for w in W.values()]); hf=np.array([int(R[w[0]]['img'])<=44 for w in W.values()])
def cnt(d,m=None):
    c=0
    for s,L,h in zip(st,ln,hf):
        if m is not None and h!=m: continue
        a=s+d
        if a<0 or a+L>n: continue
        w=v[a:a+L]; c+=int((w[:-1]==w[1:]).sum())
    return c
for nm,m in (('all',None),('A',True),('B',False)):
    real=cnt(0,m); xs=np.array([cnt(d,m) for d in list(range(-40,0))+list(range(1,41))])
    print(f'in-word doublets {nm}: real {real}, shifted median {int(np.median(xs))} range {xs.min()}-{xs.max()}, shifts <= real {(xs<=real).sum()}')
P=json.load(open('/mnt/project-files/lab-architecture/tests/T327/pairs.json'))
echo_words=set(); 
wid={}
for g,ks in W.items():
    for k in ks: wid[k]=g
for p in P: echo_words.add(wid[p['s']])
ov=[d for d in D if d['word_gid'] in echo_words or d['next_word'] in echo_words]
print('lag-5 echo words',len(echo_words),'holding',sum(len(W[g]) for g in echo_words),'runes; doublets touching them',len(ov),[(d['img'],d['place'],d['rune']) for d in ov])
print('expected if doublets fell evenly over runes:',round(len(D)*sum(len(W[g]) for g in echo_words)/n,1))
json.dump(D,open('/mnt/project-files/lab-architecture/tests/T356/doublets.json','w'),ensure_ascii=False,indent=0)
