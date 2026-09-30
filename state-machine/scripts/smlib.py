"""Shared helpers: canonical corpus (atomic/words.csv), GP handler, PDD-style operator, English dictionary in rune spellings."""
import csv, math, itertools
from functools import lru_cache
from sympy import isprime, primepi, totient
RUNES='ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ'
TOK='F U TH O R C G W H N I J EO P X S T B E M L NG OE D A AE Y IA EA'.split()
GP=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
IDX={r:i for i,r in enumerate(RUNES)}
W=list(csv.DictReader(open('/mnt/project-files/atomic/words.csv')))
def words(a,b): return [[IDX[c] for c in W[i]['runes']] for i in range(a,b)]
PDD=words(875,1028); IACS_BODY=words(2827,2855)
assert len(PDD)==153 and sum(map(len,PDD))==690 and len(IACS_BODY)==28
@lru_cache(None)
def h(n):
    r=(int(primepi(n))-1) if isprime(n) else int(totient(n))
    return r%153 or 153
def pidx0(n): return int(primepi(n))-1
def op(key,word):  # reverse word, key minus cipher mod 29, key restarts per word
    return tuple((key[j%len(key)]-c)%29 for j,c in enumerate(word[::-1]))
def gp(t): return sum(GP[i] for i in t)
def lat(t): return ''.join(TOK[i] for i in t)
def mirror(i):
    r=math.isqrt(2*i)
    while r*(r+1)//2<i: r+=1
    s=r*(r-1)//2; return s+r+1-(i-s)
# English -> all rune spellings
L1={'F':0,'U':1,'V':1,'O':3,'R':4,'C':5,'K':5,'G':6,'W':7,'H':8,'N':9,'I':10,'J':11,'P':13,'X':14,'S':15,'Z':15,'T':16,'B':17,'E':18,'M':19,'L':20,'D':23,'A':24,'Y':26}
L2={'TH':2,'EO':12,'NG':21,'OE':22,'AE':25,'IA':27,'IO':27,'EA':28}
def spell(w):
    w=w.upper(); out=set()
    def rec(i,acc):
        if i==len(w): out.add(tuple(acc)); return
        if w[i:i+3]=='ING': rec(i+3,acc+[21])
        if w[i:i+2] in L2: rec(i+2,acc+[L2[w[i:i+2]]])
        if w[i:i+2]=='QU': rec(i+2,acc+[5,7])
        if w[i] in L1: rec(i+1,acc+[L1[w[i]]])
    rec(0,[]); return out
def dictionary(n=20000,minrunes=3):
    from wordfreq import top_n_list
    D={}
    for w in top_n_list('en',n):
        if not w.isalpha(): continue
        for s in spell(w):
            if len(s)>=minrunes: D.setdefault(s,w)
    return D
