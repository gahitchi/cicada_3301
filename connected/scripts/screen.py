"""Hypothesis-free screen of LP2's visible features (13 Oct, user: 'analyse, don't predict').
Discovery half = images 17-44, confirmation half = images 45-72. Word-level binary features, every pair:
2x2 table, z of log odds ratio. Rune-level: rune-value distribution in each context vs the rest (chi2 -> z).
A standout must pass |z|>=4 in the discovery half, then same sign and |z|>=2 in the confirmation half."""
import csv, numpy as np, itertools, json, math
C=[r for r in csv.DictReader(open('/mnt/project-files/atomic/chars.csv')) if 17<=int(r['img'])<=72]
marks=[r for r in csv.DictReader(open('/mnt/project-files/atomic/marks.csv')) if r['img'] and 17<=int(r['img'])<=72]
# build words with context
W=[];cur=None;prev_kind='page_end';line_key=None;sent_pos=0
runes=[]
for i,r in enumerate(C):
    k=r['kind']
    if k=='rune':
        lk=(r['img'],r['line'])
        if cur is None:
            cur=dict(img=int(r['img']),vals=[],red=0,dc=0,after=prev_kind,line_first=lk!=line_key,split=False,first_line=lk)
            W.append(cur)
        elif lk!=cur['first_line']: cur['split']=True
        runes.append(dict(v=int(r['value']),img=int(r['img']),pos=len(cur['vals']),word=len(W)-1,line_first=lk!=line_key,
                          dbl=bool(cur['vals']) and cur['vals'][-1]==int(r['value'])))
        line_key=lk
        cur['vals'].append(int(r['value'])); cur['red']+=float(r['red'] or 0)>0.5; cur['dc']+=r['dropcap']=='True'
    else:
        if k=='line_end': continue
        if cur is not None: cur['before']=k
        cur=None
        if k in('clause_sep','paragraph_end','segment_end','page_end','word_sep','line_end'):
            prev_kind = k if k not in('word_sep',) or prev_kind not in('clause_sep','paragraph_end','segment_end','page_end') else prev_kind
            if k=='word_sep': prev_kind='word_sep'
# sentence index / position
s=0;pos=0;sents=[[]]
for w in W:
    if w['after'] in('clause_sep','paragraph_end','segment_end') and sents[-1]: sents.append([])
    sents[-1].append(w)
for si,ss in enumerate(sents):
    for j,w in enumerate(ss): w['sfirst']=j==0; w['slast']=j==len(ss)-1; w['slen']=len(ss)
# previous-word link
for a,b in zip(W,W[1:]): b['prev_len']=len(a['vals']); b['prev_last']=a['vals'][-1]; b['cross_dbl']=a['vals'][-1]==b['vals'][0]
W[0]['prev_len']=0; W[0]['prev_last']=-1; W[0]['cross_dbl']=False
pages={}
for w in W: pages.setdefault(w['img'],[]).append(w)
for p,ws in pages.items():
    ws[0]['pfirst']=True; ws[-1]['plast']=True
F={
 'len1':lambda w:len(w['vals'])==1,'len2':lambda w:len(w['vals'])==2,'len<=3':lambda w:len(w['vals'])<=3,'len>=8':lambda w:len(w['vals'])>=8,
 'odd_len':lambda w:len(w['vals'])%2==1,'prime_len':lambda w:len(w['vals']) in(2,3,5,7,11,13),
 'red':lambda w:w['red']>0,'sent_first':lambda w:w['sfirst'],'sent_last':lambda w:w['slast'],'long_sent':lambda w:w['slen']>=20,
 'line_first':lambda w:w['line_first'],'split_line':lambda w:w['split'],'page_first':lambda w:w.get('pfirst',False),'page_last':lambda w:w.get('plast',False),
 'has_dbl':lambda w:any(a==b for a,b in zip(w['vals'],w['vals'][1:])),'cross_dbl':lambda w:w['cross_dbl'],
 'has_F':lambda w:0 in w['vals'],'starts_F':lambda w:w['vals'][0]==0,'ends_F':lambda w:w['vals'][-1]==0,
 'prev_len1':lambda w:w['prev_len']==1,'same_len_prev':lambda w:w['prev_len']==len(w['vals']),
 'gp_prime':lambda w:isprime(gpsum(w['vals'])),'valsum0mod29':lambda w:sum(w['vals'])%29==0,
 'first_eq_last':lambda w:len(w['vals'])>1 and w['vals'][0]==w['vals'][-1],
 'all_distinct':lambda w:len(set(w['vals']))==len(w['vals']),
}
GP=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
def gpsum(v): return sum(GP[x] for x in v)
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
def z2x2(a,b,c,d):
    a,b,c,d=[x+0.5 for x in(a,b,c,d)]; lor=math.log(a*d/(b*c)); return lor/math.sqrt(1/a+1/b+1/c+1/d), lor
halves={'H1':lambda w:w['img']<=44,'H2':lambda w:w['img']>=45}
res=[]
names=list(F)
vals={h:{n:np.array([F[n](w) for w in W if halves[h](w)]) for n in names} for h in halves}
for x,y in itertools.combinations(names,2):
    row={}
    for h in halves:
        X,Y=vals[h][x],vals[h][y]
        a=int((X&Y).sum());b=int((X&~Y).sum());c=int((~X&Y).sum());d=int((~X&~Y).sum())
        row[h]=z2x2(a,b,c,d)+(a,)
    res.append((x,y,row))
# rune-level: value distribution by context
def chi_z(mask_ctx, mask_half):
    import numpy as np
    v=np.array([r['v'] for r in runes]); m=mask_half
    A=np.bincount(v[m&mask_ctx],minlength=29); B=np.bincount(v[m&~mask_ctx],minlength=29)
    tot=A+B; E=np.outer([A.sum(),B.sum()],tot)/tot.sum(); O=np.vstack([A,B])
    chi=((O-E)**2/np.maximum(E,1e-9)).sum(); df=28
    return (chi-df)/math.sqrt(2*df), (A/A.sum()-B/B.sum())
ctx={'word_first':np.array([r['pos']==0 for r in runes]),'line_first':np.array([r['line_first'] for r in runes]),
     'word_last':np.array([r['pos']==len(W[r['word']]['vals'])-1 for r in runes]),'in_len1_word':np.array([len(W[r['word']]['vals'])==1 for r in runes]),
     'red':np.array([W[r['word']]['red']>0 for r in runes]),'sent_first_word':np.array([W[r['word']]['sfirst'] for r in runes]),
     'after_dbl':np.array([False]+[runes[i]['dbl'] for i in range(len(runes)-1)])}
H={'H1':np.array([r['img']<=44 for r in runes]),'H2':np.array([r['img']>=45 for r in runes])}
rres={k:{h:chi_z(m,H[h])[0] for h in H} for k,m in ctx.items()}
out=[]
for x,y,row in res:
    z1=row['H1'][0];z2=row['H2'][0]
    if abs(z1)>=4: out.append(dict(pair=f'{x} x {y}',z_H1=round(z1,1),z_H2=round(z2,1),lor_H1=round(row['H1'][1],2),lor_H2=round(row['H2'][1],2),
                                    held=bool(abs(z2)>=2 and np.sign(z1)==np.sign(z2))))
out.sort(key=lambda d:-abs(d['z_H1']))
for o in out: print(o)
print('rune contexts (chi2 z):',{k:{h:round(v,1) for h,v in d.items()} for k,d in rres.items()})
print('words',len(W),'sentences',len(sents),'pairs screened',len(res))
json.dump(dict(pairs=out,rune_contexts=rres),open('/mnt/project-files/connected/results_screen.json','w'),indent=1,default=float)
