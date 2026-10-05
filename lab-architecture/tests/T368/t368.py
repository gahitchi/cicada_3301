import csv,collections
A='/mnt/project-files/atomic/'
P={int(r['img']):r for r in csv.DictReader(open(A+'pages.csv'))}
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
first={1:17,2:20,3:25,4:32,5:40,6:44,7:50,8:57,9:71}; last={1:19,2:24,3:31,4:39,5:43,6:49,7:56,8:70,9:72}
secrunes=collections.Counter(); 
S=lambda i:max(s for s,f in first.items() if f<=i)
for r in R: secrunes[S(int(r['img']))]+=1
isprime=lambda n:n>1 and all(n%d for d in range(2,int(n**.5)+1))
def row(i,kind):
    p=P[i]; s=S(i); pg=i-first[s]+1; npg=last[s]-first[s]+1
    return dict(img=i,kind=kind,sec=s,odd=s%2,PM='P' if s in (1,5,6,9) else 'M',half='A' if i<=44 else 'B',lines=p['n_lines'],runes=p['n_runes'],prime_runes=isprime(int(p['n_runes'])),words=p['n_words'],red=p['n_red_runes'],sec_pages=npg,sec_runes=secrunes[s],sec_prime=isprime(secrunes[s]),ink=p['ink_frac'],gp=p['gp_sum'],gp_prime=isprime(int(p['gp_sum'])))
T=[row(first[s],'open') for s in first]+[row(last[s],'last') for s in last]
keys=list(T[0])
print(' '.join(f"{k:>9s}" for k in keys))
for t in T: print(' '.join(f"{str(t[k]):>9s}" for k in keys), '<-EXC' if t['img'] in (17,31,40,71) else '')
