# T355: T354's boundary-shift test on LP1's solved sections and the end pages, ciphertext as printed (value) and plaintext (plain_value), per section/method
import csv, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune' and (int(r['img'])<=16 or int(r['img'])>=73)]
meth={'0':'WARNING atbash','1':'WELCOME vigenere DIVINITY','2':'SOME WISDOM plain','3':'KOAN atbash+3','4':'LOSS plain','5':'KOAN 2 vigenere CIRCUMFERENCE','6':'INSTRUCTION plain','16':'AN END totient','17':'PARABLE plain'}
groups={'shift/atbash (0,3)':['0','3'],'vigenere (1,5)':['1','5'],'plain (2,4,6,17)':['2','4','6','17'],'totient (16)':['16']}
def run(segs,col):
    rs=[r for r in R if r['segment'] in segs]; v=np.array([int(r[col]) if r[col]!='' else -1 for r in rs]); n=len(v)
    W=collections.OrderedDict()
    for k,r in enumerate(rs): W.setdefault((r['segment'],r['word_gid']),[]).append(k)
    st=np.array([w[0] for w in W.values()]); ln=np.array([len(w) for w in W.values()])
    def cnt(d):
        c=collections.Counter()
        for s,L in zip(st,ln):
            a=s+d
            if a<0 or a+L>n: continue
            w=v[a:a+L]
            for k in range(2,9):
                if L>k: c[k]+=int(((w[:-k]==w[k:])&(w[:-k]>=0)).sum()); c[('s',k)]+=L-k
        return c
    real=cnt(0); sh=[cnt(d) for d in list(range(-40,0))+list(range(1,41))]
    out=[]
    for k in range(2,9):
        xs=np.array([s[k] for s in sh]); out.append(f"lag{k} {real[k]}/{real[('s',k)]} med {int(np.median(xs))} >= {(xs>=real[k]).sum()} <= {(xs<=real[k]).sum()}")
    return n,len(st),out
for col in ('value','plain_value'):
    print('=== column',col)
    for g,segs in groups.items():
        n,nw,out=run(segs,col); print(f'{g}: runes {n} words {nw}'); print('   '+' | '.join(out))
