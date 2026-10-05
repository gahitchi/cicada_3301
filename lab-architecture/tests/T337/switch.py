# T337: where along the word stream does the word-length lag-12 pattern switch off? cumulative sum of z_i*z_{i+12}, change point vs rune midpoint and section starts
import csv, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
for k,r in enumerate(R): r['s']=k
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
ws=list(W.values()); L=np.array([len(w) for w in ws],float); z=(L-L.mean())/L.std()
img=np.array([int(w[0]['img']) for w in ws]); start=np.array([w[0]['s'] for w in ws])
for lag in (12,5,6,24):
    p=z[:-lag]*z[lag:]; c=np.cumsum(p-p.mean())
    k=int(np.argmax(c)); print(f'lag {lag}: total mean product {p.mean():.4f}; change point (max of centred cumsum) at word {k} img {img[k]} rune {start[k]}')
mid=int(np.searchsorted(start,6478)); print('midpoint rune 6478 is in word',mid,'img',img[mid])
p=z[:-12]*z[12:]
for a,b,name in ((0,mid,'before midpoint'),(mid,len(p),'after midpoint')): print(name,'lag12 mean product',round(p[a:b].mean(),4),'words',b-a)
# section-start words
secstart={1:17,2:20,3:25,4:32,5:40,6:44,7:50,8:57,9:71}
for s,i in secstart.items():
    w=int(np.argmax(img>=i)); print('s%d starts word %d'%(s,w), end='; ')
print()
# 200-word windows
print('lag12 mean product in 300-word windows:',[(int(img[a]),round(p[a:a+300].mean(),3)) for a in range(0,len(p)-150,150)])
