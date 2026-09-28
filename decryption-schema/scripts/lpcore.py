"""Shared helpers: rune table and page access for the LP master transcription (rtkd/iddqd)."""
import os
RUNES="ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ"
LAT=["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]
PR=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
IDX={r:i for i,r in enumerate(RUNES)}
MASTER=os.environ.get('LP_MASTER','/mnt/project-files/external/primary/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt')
def pages():
    t=open(MASTER,encoding='utf-8').read()
    return t.split('\n',8)[8].split('%')[:73]
def img_of(p): return p+1 if p==0 else p+2
def primes(n):
    out=[];k=2
    while len(out)<n:
        if all(k%q for q in out if q*q<=k): out.append(k)
        k+=1
    return out
def render(text, plainvals):
    """Replace each rune in text (in order) by the Latin of plainvals; '-' -> space, '.' -> ' . ', drop line marks."""
    it=iter(plainvals); out=[]
    for ch in text:
        if ch in IDX: out.append(LAT[next(it)])
        elif ch=='-': out.append(' ')
        elif ch=='.': out.append('. ')
        elif ch in '/\n': continue
        elif ch in '&$§': out.append(' ')
        else: out.append(ch)
    return ' '.join(''.join(out).split())
