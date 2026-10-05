import csv,collections,numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune' and (int(r['img'])<=16 or int(r['img'])>=73) and r['plain_value']!='']
W=collections.OrderedDict()
for r in R: W.setdefault((r['segment'],r['word_gid']),[]).append(r['plain_latin'])
words=[''.join(w) for w in W.values()]; seg=[k[0] for k in W]; n=len(words)
x=np.array([len(w) for w in W.values()],float); z=(x-x.mean())/x.std()
for L in (11,12,13,24):
    same=sum(words[i]==words[i+L] for i in range(n-L)); print('lag',L,'identical word pairs',same)
c=[(z[i]*z[i+12],i) for i in range(n-12)]; c.sort(reverse=True)
print('top 15 lag-12 contributions:',[(round(v,2),seg[i],words[i],words[i+12]) for v,i in c[:15]])
# drop exact repeated 12-word windows? find repeated phrases: word i..i+3 equal to i+12..i+15
rep=[i for i in range(n-15) if words[i:i+3]==words[i+12:i+15]]; print('3-word runs repeated 12 later:',len(rep),rep[:10])
# remove segments 3 and 4 and recompute lag 12
keep=[i for i in range(n) if seg[i] not in ('3','4')]; xx=x[keep]; zz=(xx-xx.mean())/xx.std(); print('without seg 3,4 lag12',round(np.mean(zz[:-12]*zz[12:]),3),'words',len(keep))
print('seg 3 text start:',' '.join(w for w,s in zip(words,seg) if s=='3')[:400])
