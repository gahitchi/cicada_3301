# T324: raw text/layout counts on the six T323 exception pages vs their sections' other pages
import csv, json, collections
A='/mnt/project-files/atomic/'
C=list(csv.DictReader(open(A+'chars.csv'))); L=[l for l in csv.DictReader(open(A+'lines.csv')) if l['y']]
S=json.load(open('/mnt/project-files/lab-architecture/tests/T290/strips_data.json'))
sec={1:range(17,20),3:range(25,32),5:range(40,44),7:range(50,57),9:range(71,73)}
exc={17:1,31:3,40:5,43:5,56:7,71:9}
def stats(i):
    cs=[c for c in C if c['img']==str(i)]; r=[c for c in cs if c['kind']=='rune']
    words=len(set(c['word_gid'] for c in r)); dbl=0
    for a,b in zip(r,r[1:]):
        if a['value']==b['value'] and a['word_gid']==b['word_gid']: dbl+=1
    red=sum(1 for c in r if c['red'] and float(c['red'])>0.5)
    ys=sorted(int(l['y']) for l in L if l['img']==str(i))
    clause=sum(c['kind']=='clause_sep' for c in cs); para=sum(c['kind']=='paragraph_end' for c in cs)
    s=next((d for d in S if d['img']==i),{})
    return dict(runes=len(r),words=words,doublets=dbl,red=red,clause_marks=clause,para_ends=para,lines=len(ys),first_y=ys[0] if ys else None,comma=s.get('comma'),quotes=s.get('q'),apos=s.get('a'),g13=s.get('g13'),g10=s.get('g10'),pic=s.get('pic'))
for i,sn in exc.items():
    print(f'img {i} (s{sn}):',stats(i))
    others=[stats(j) for j in sec[sn] if j!=i and j not in exc]
    if others:
        print('   other pages of s%d:'%sn,{k:[o[k] for o in others] for k in ('runes','words','doublets','clause_marks','lines','first_y')})
