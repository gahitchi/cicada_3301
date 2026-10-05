# T338: the 11-word word-length palindrome (T332) and the book's middle
import csv, collections
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
for k,r in enumerate(R): r['s']=k
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
ws=list(W.values()); L=[len(w) for w in ws]
print('runes',len(R),'words',len(ws),'middle rune index (0-based)',(len(R)-1)/2,'middle word index',(len(ws)-1)/2)
# all maximal palindromes of length >=7 in word lengths, with centre
pals=[]
for c2 in range(1,2*len(L)-2):
    i=(c2-1)//2 if c2%2 else c2//2; j=c2-i
    if c2%2==0: i,j=c2//2,c2//2
    else: i,j=(c2-1)//2,(c2+1)//2
    while i>=0 and j<len(L) and L[i]==L[j]: i-=1; j+=1
    n=j-i-1
    if n>=7: pals.append((n,i+1,j-1))
pals.sort(reverse=True)
for n,a,b in pals[:12]:
    rc=(ws[a][0]['s']+ws[b][-1]['s'])/2
    print(f'palindrome {n} words {a}-{b} img {ws[a][0]["img"]}-{ws[b][0]["img"]} lens {L[a:b+1]} rune centre {rc} (book middle 6477.5, off {rc-6477.5:+})')
a,b=1440,1450
print('words 1440-1450:',[''.join(r['ch'] for r in w) for w in ws[a:b+1]])
print('lines',[ (w[0]['img'],w[0]['line']) for w in ws[a:b+1]])
print('clause ids',[w[0]['clause_gid'] for w in ws[a-1:b+2]],'paragraph',ws[a][0]['paragraph'])
# mirror score around every centre: mean of z[c-k]*z[c+k], k=1..K (word-length sequence), and exact-equal count
import numpy as np
Z=np.array(L,float); Z=(Z-Z.mean())/Z.std(); n=len(Z)
for K in (5,10,25,50,100):
    sc=[];eq=[]
    for c in range(K,n-K):
        sc.append(float(np.mean(Z[c-K:c][::-1]*Z[c+1:c+K+1]))); eq.append(int(sum(L[c-k]==L[c+k] for k in range(1,K+1))))
    sc=np.array(sc); eq=np.array(eq); cs=np.arange(K,n-K)
    m=1445; r=int((sc>sc[m-K]).sum())
    print(f'K={K}: centre word 1445 score {sc[m-K]:.3f}, equal pairs {eq[m-K]}/{K}; centres scoring higher: {r} of {len(sc)}; best centre {cs[sc.argmax()]} img {ws[cs[sc.argmax()]][0]["img"]} score {sc.max():.3f}; centre 1447/1448 scores {sc[1447-K]:.3f} {sc[1448-K]:.3f}')
