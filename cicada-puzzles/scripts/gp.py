"""Gematria Primus sums of English text (greedy digraphs, K->C, Q->CW, V->U, Z->S)."""
LAT=["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]
PR=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
V={l:p for l,p in zip(LAT,PR)}; V['K']=13; V['V']=3; V['Z']=53; V['Q']=13+19; V['IO']=107
def runes(word, digraphs=True):
    w=''.join(c for c in word.upper() if c.isalpha()); out=[]; i=0
    while i<len(w):
        if digraphs:
            for dg in ('ING','NG','TH','EO','OE','AE','IA','IO','EA'):
                if w.startswith(dg,i):
                    out.append(dg); i+=len(dg); break
            else:
                out.append(w[i]); i+=1
        else:
            out.append(w[i]); i+=1
    return out
def gp(text, digraphs=True):
    s=0
    for r in runes(text,digraphs):
        s+=V['NG'] if r=='ING' else V[r]   # the rune NG/ING
    return s
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
if __name__=='__main__':
    import sys
    t=' '.join(sys.argv[1:]); n=gp(t); print(n, isprime(n))
