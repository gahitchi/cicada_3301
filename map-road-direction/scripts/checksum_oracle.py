"""Prime-clause checksum oracle for candidate LP plaintexts ("their numbers are the direction").

Solved aphoristic LP text has 37 of 55 clause GP sums prime against 8.1 expected (T50a, P<0.001).
The habit is tuned to the printed rune spelling (respelled letter by letter it vanishes, T50c),
so score a candidate exactly as decrypted, in runes 0..28.

Use: oracle(clauses) where clauses = list of lists of rune values (one list per clause, delimiters
from the page's clause marks). Returns observed prime count, expected count under a null that keeps
the candidate's own rune frequencies and every clause length, and the exact one-sided p-value.
The null is conditioned on the candidate's own letters, so a decrypt cannot pass by letter bias alone.
"""
import numpy as np
PR=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
_N=40000
_sv=np.ones(_N,bool);_sv[:2]=False
for i in range(2,int(_N**.5)+1):
    if _sv[i]: _sv[i*i::i]=False

def _sumdists(freq,nmax):
    step=np.zeros(110);  # distribution of one rune's GP value
    for v,p in zip(PR,freq): step[v]+=p
    d=np.zeros(1);d[0]=1;out={0:d}
    for n in range(1,nmax+1):
        d=np.convolve(d,step); out[n]=d
    return out

def clause_probs(lengths,freq):
    """P(clause sum is prime) for each clause length, runes iid from freq."""
    ds=_sumdists(freq,max(lengths))
    return [float(ds[n][:_N][_sv[:len(ds[n])]].sum()) if n else 0.0 for n in lengths]

def poibin_tail(ps,k):
    d=np.zeros(len(ps)+1);d[0]=1
    for p in ps: d[1:]=d[1:]*(1-p)+d[:-1]*p; d[0]*=(1-p)
    return float(d[k:].sum())

def oracle(clauses,freq=None):
    runes=[x for c in clauses for x in c]
    if freq is None:
        freq=np.bincount(runes,minlength=29)/len(runes)
    lengths=[len(c) for c in clauses]
    ps=clause_probs(lengths,freq)
    obs=sum(bool(_sv[sum(PR[x] for x in c)]) for c in clauses)
    return dict(obs=int(obs),n=len(clauses),expected=round(sum(ps),2),p=poibin_tail(ps,obs))
