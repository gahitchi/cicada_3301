import csv,json,collections,numpy as np
A='/mnt/project-files/atomic/'
allr=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune']
def cats(rs,col):
    """classify each adjacent pair: across word / in-word first / last / middle; return slot counts and equal counts"""
    slots=collections.Counter(); eq=collections.Counter()
    for a,b in zip(rs,rs[1:]):
        if a['segment']!=b['segment']: continue
        if a[col]=='' or b[col]=='': continue
        if a['word_gid']!=b['word_gid']: c='across'
        else:
            p=int(a['pos_in_word']); L=int(a['word_len'])
            p0=p if min(int(x['pos_in_word']) for x in [a])>=0 else p
            c='first' if p==pmin[a['word_gid']] else 'last' if p+1==pmax[a['word_gid']] else 'middle'
        slots[c]+=1; eq[c]+= int(a[col])==int(b[col])
    return slots,eq
pmin={};pmax={}
for r in allr:
    g=r['word_gid'];p=int(r['pos_in_word']); pmin[g]=min(pmin.get(g,p),p); pmax[g]=max(pmax.get(g,p),p)
lp1=[r for r in allr if int(r['img'])<=16 or int(r['img'])>=73]
lp2=[r for r in allr if 17<=int(r['img'])<=72]
s1,e1=cats(lp1,'plain_value'); s2,e2=cats(lp2,'value')
K=['first','middle','last','across']
print('LP1 plaintext slots',[s1[k] for k in K],'doubles',[e1[k] for k in K],'total',sum(e1.values()))
print('LP2 slots',[s2[k] for k in K],'leaks',[e2[k] for k in K],'total',sum(e2.values()))
for h,f in (('A',lambda r:int(r['img'])<=44),('B',lambda r:int(r['img'])>44)):
    s,e=cats([r for r in lp2 if f(r)],'value'); print('LP2',h,[s[k] for k in K],[e[k] for k in K])
# expected leaks per class if leaks followed LP1 plaintext doubling pattern (scaled by LP2 slots x LP1 rate) vs if even over slots
tot=sum(e2.values())
w1={k:e1[k]/s1[k]*s2[k] for k in K}; z=sum(w1.values())
print('if plaintext-shaped:',[round(tot*w1[k]/z,1) for k in K])
print('if even over slots:',[round(tot*s2[k]/sum(s2.values()),1) for k in K])
# which plaintext letters double in LP1
G='F U TH O R C G W H N I J EO P X S T B E M L NG OE D A AE Y IA EA'.split()
c=collections.Counter()
for a,b in zip(lp1,lp1[1:]):
    if a['segment']==b['segment'] and a['plain_value'] and b['plain_value'] and a['plain_value']==b['plain_value']: c[G[int(a['plain_value'])]]+=1
print('LP1 plaintext doubled letters',c.most_common())
c2=collections.Counter(G[d['rune'] and 0] for d in [])
L=json.load(open('T356/doublets.json')); vv=[int(r['value']) for r in lp2]
print('LP2 leak runes',collections.Counter(G[vv[d['i']]] for d in L).most_common())
