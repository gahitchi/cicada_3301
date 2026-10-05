import json,sys
from PIL import Image
import numpy as np
P=json.load(open('lp_exact_paths.json')); o=json.load(open('s14/jpeg.json'))
sec={}
for s,(a,b) in {'s1':(17,19),'s2':(20,24),'s3':(25,31),'s4':(32,39),'s5':(40,43),'s6':(44,49),'s7':(50,56),'s8':(57,70),'s9':(71,72),'s10':(73,73),'s11':(74,74)}.items():
    for k in range(a,b+1): sec[k]=s
M={'s2','s3','s4','s7','s8','s10'}
base=None; rows=[]
for n in range(0,75):
    i=o[str(n)]
    col='C' if len(i['comp'])==3 else 'G'
    key=(tuple(map(tuple,i['dqt'])),tuple(map(tuple,i['app'])),tuple(i['density']) if 'density' in i else None,i['sof'],i['h'],i['w'],i['trailer'])
    red=nonneutral=greypx=None
    if n>=17:
        im=np.asarray(Image.open(P[str(n)]).convert('RGB')).astype(int)
        r,g,b=im[...,0],im[...,1],im[...,2]
        chroma=np.maximum(np.abs(r-g),np.maximum(np.abs(g-b),np.abs(r-b)))
        nonneutral=int((chroma>40).sum()); red=int(((r>120)&(g<80)&(b<80)).sum())
        y=(r+g+b)//3; greypx=int(((y>60)&(y<200)&(chroma<=40)).sum())
    rows.append(dict(n=n,sec=sec.get(n,'LP1'),kind=('M' if sec.get(n) in M else 'P') if n>=17 else '-',half=('A' if 17<=n<=44 else 'B' if 45<=n<=72 else 'end' if n>=73 else '-'),col=col,bytes=i['bytes'],scan=i['scanlens'][0] if 'scanlens' in i else None,nscan=len(i.get('scanlens',[])),dht=[x[1] for x in i['dht']],key=str(key),red=red,nonneutral=nonneutral,greypx=greypx,segs=' '.join(i['segs'])))
json.dump(rows,open('s14/rows.json','w'))
import collections
print(collections.Counter((r['key'][:60],r['col']) for r in rows if r['n']>=17))
print(collections.Counter(r['segs'] for r in rows if r['n']>=17))
for r in rows:
    if r['n']>=17: print(r['n'],r['sec'],r['kind'],r['half'],r['col'],r['bytes'],r['dht'],r['red'],r['nonneutral'],r['greypx'])
