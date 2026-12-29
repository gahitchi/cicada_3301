# Review check R3: T417 key sharing by rank among even words (1 = next even word) and by global gap.
# A "reuse the previous repeat-key word's key" model predicts rank 1 strongest.
import csv, collections, numpy as np
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['solved']=='False' and r['kind']=='rune']
byw=collections.OrderedDict()
for r in R: byw.setdefault(int(r['word_gid']),[]).append(int(r['value']))
ws=list(byw.values()); ev=[i for i,w in enumerate(ws) if sum(w)%2==0]
def rate(pairs):
    h=t=0
    for a,b in pairs:
        w1,w2=ws[a],ws[b]
        for j in range(min(5,len(w1),len(w2))): t+=1; h+=w1[j]==w2[j]
    return h,t
far=[(ev[i],ev[k]) for i in range(len(ev)) for k in range(i+1,min(len(ev),i+30)) if 6<=ev[k]-ev[i]<=20]
hf,tf=rate(far); base=hf/tf
print('far base %d/%d = %.4f' % (hf,tf,base))
for r in range(1,5):
    h,t=rate([(ev[i],ev[i+r]) for i in range(len(ev)-r) if ev[i+r]-ev[i]<=5])
    print('rank %d (gap<=5): %d/%d excess %+.1f permille, expected %.1f' % (r,h,t,1000*(h/t-base),t*base))
for g in range(1,6):
    for r in (1,2):
        h,t=rate([(ev[i],ev[i+r]) for i in range(len(ev)-r) if ev[i+r]-ev[i]==g])
        if t: print('gap %d rank %d: %d/%d (exp %.1f)' % (g,r,h,t,t*base))
# by stream distance between word starts (even-even, word gap 1-5)
st=np.cumsum([0]+[len(w) for w in ws])[:-1]
bins=collections.defaultdict(lambda:[0,0])
for i in range(len(ev)):
    for k in range(i+1,len(ev)):
        a,b=ev[i],ev[k]
        if b-a>5: break
        D=st[b]-st[a]; key=min(D//5,6)
        w1,w2=ws[a],ws[b]
        for j in range(min(5,len(w1),len(w2))): bins[key][1]+=1; bins[key][0]+=w1[j]==w2[j]
for k in sorted(bins): h,t=bins[k]; print('start distance %s: %d/%d (exp %.1f)' % ('%d-%d'%(5*k,5*k+4) if k<6 else '30+',h,t,t*base))
