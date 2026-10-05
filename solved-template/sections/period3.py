# period-3 test: does a column's value repeat on s1/s4/s7, s2/s5/s8, s3/s6/s9? vs all 9! section orders
import itertools
exec(open('columns.py').read().split('names=list(F)')[0])   # loads F (binary columns)
F.update({   # motif presence (drawings, section-table 1c)
 'motif cross':            '100100000',
 'motif lemniscate/loops': '100100000',
 'motif tree':             '001001001',
 'motif insect':           '101011011',
 'motif cicada':           '100000011',
 'motif mayfly':           '001010000',
 'motif dot figure':       '010110100',   # five dots s2 s4? no: s2, s5 five dots; s7 three-dot rows; s4 big dots in block?
 'motif mirrored frame':   '010000011',
 'motif copied frame':     '001010100',
 'motif LP1 drawing':      '100100011',
})
F['motif dot figure']='010010100'   # s2 five dots, s5 five dots, s7 three-dot rows
C=[(0,3,6),(1,4,7),(2,5,8)]
def score(v):  # number of homogeneous classes, only for non-constant columns
    return sum(len({v[i] for i in c})==1 for c in C)
perms=list(itertools.permutations(range(9)))
tot_real=0; rows=[]
for k,v in F.items():
    s=score(v); tot_real+=s
    dist=[score([v[p[i]] for i in range(9)]) for p in perms]
    ge=sum(d>=s for d in dist)
    rows.append((k,v,s,ge))
for r in rows: print('%-26s %s homog %d  orders>=: %d/%d'%(r[0],r[1],r[2],r[3],len(perms)))
# whole table total vs same permutation applied to all columns
import random
random.seed(2); cnt=0; N=20000
cols=list(F.values())
for _ in range(N):
    p=random.choice(perms)
    t=sum(score([v[p[i]] for i in range(9)]) for v in cols)
    cnt+= t>=tot_real
print('table total',tot_real,'; section orders with total >= real:',cnt,'/',N)
