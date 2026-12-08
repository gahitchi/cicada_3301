import csv, json, numpy as np
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['kind']=='rune'][:12956]
v=np.array([int(r['value']) for r in R]); img=np.array([int(r['img']) for r in R])
ws=[];cur=None
for k,r in enumerate(R):
    if r['word_gid']!=cur: ws.append(k); cur=r['word_gid']
ws=np.array(ws+[len(R)]); nW=len(ws)-1; wl=np.diff(ws); wimg=img[ws[:-1]]
dbl=np.zeros(len(R),bool); dbl[1:]=v[1:]==v[:-1]
def traits(a,b):  # words a..b-1
    L=wl[a:b]; s,e=ws[a],ws[b]
    e5=s5=e6=s6=0
    for i in range(a,b):
        w=v[ws[i]:ws[i+1]]; n=len(w)
        if n>5: s5+=n-5; e5+=(w[:-5]==w[5:]).sum()
        if n>6: s6+=n-6; e6+=(w[:-6]==w[6:]).sum()
    return np.array([L.mean(),(L<=2).mean(),(L>=8).mean(),dbl[s+1:e].mean(),e5/max(s5,1),e6/max(s6,1)])
sec_of=lambda i: 1 if i<=19 else 2 if i<=24 else 3 if i<=31 else 4 if i<=39 else 5 if i<=43 else 6 if i<=49 else 7 if i<=56 else 8 if i<=70 else 9
wsec=np.array([sec_of(i) for i in wimg])
bounds={k:(int(np.argmax(wsec==k)),int(nW-np.argmax(wsec[::-1]==k))) for k in range(1,10)}
print('section word ranges',bounds)
W=66
allw=[a for a in range(0,bounds[8][1]-W+1,11)]
sd=np.array([traits(a,a+W) for a in allw]).std(0)
d=lambda x,y: (((x-y)/sd)**2).sum()
s8a,s8b=bounds[8]
def rest8(a): 
    idx=np.r_[s8a:a, a+W:s8b]; # trait over rest: approximate by concatenating word ranges
    parts=[(s8a,a),(a+W,s8b)]; T=[];n=[]
    for p,q in parts:
        if q-p>0: T.append(traits(p,q)*(q-p)); n.append(q-p)
    return sum(T)/sum(n)
T8=traits(s8a,s8b)
IN=np.array([d(traits(a,a+W),rest8(a)) for a in range(s8a,s8b-W+1,11)])
for tag,lo in [('all s1-s7',0),('half B only',int(np.argmax(wimg>=45)))]:
    OUT=np.array([d(traits(a,a+W),T8) for a in range(lo,s8a-W+1,11)])
    sep=(OUT>np.median(IN)).mean()
    ds9=d(traits(*bounds[9]),T8)
    print(f"{tag}: IN n={len(IN)} median {np.median(IN):.2f} p75 {np.percentile(IN,75):.2f}; OUT n={len(OUT)} median {np.median(OUT):.2f} p75 {np.percentile(OUT,75):.2f}; separation {sep:.2f}; d(s9,s8) {ds9:.2f}")
print('neighbour pairs d(sk, sk+1):',{f's{k}/s{k+1}':round(float(d(traits(*bounds[k]),traits(*bounds[k+1]))),2) for k in range(1,9)})
print('s9 traits',traits(*bounds[9]).round(4),' s8',T8.round(4))
