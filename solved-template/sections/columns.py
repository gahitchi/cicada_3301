# binary section features s1..s9, from tonight's files (sources in SECTION_TABLE_2026-10-20.md)
import itertools, random
F = {
 'marked kind':            '011100110',
 'group G1 (s1-s5)':       '111110000',
 'group G3 (s7-s9)':       '000000111',
 'side or row frames':     '111010111',
 'grey ink (T346)':        '001111001',
 'closing picture':        '111101011',
 'opening picture above':  '000111000',
 'LP1 drawing copied':     '100100011',
 'digits':                 '001100110',
 'quote/apostrophe ticks': '010100110',
 'layout exception page':  '101010101',
 'two+ drop caps':         '010000100',
 'second red title p1':    '010100100',
 'red closing line':       '010000010',
 'step-12 carrier (T341)': '011101000',
 'prime rune count':       '000011000',
 'lowered first line':     '000011001',
 'unframed':               '000101000',
 'tree drawing':           '001001001',
 'insect drawing':         '101011011',
}
names=list(F)
def pairs(cols):
    same=[];comp=[]
    for a,b in itertools.combinations(names,2):
        x,y=cols[a],cols[b]
        if x==y: same.append((a,b))
        elif all(p!=q for p,q in zip(x,y)): comp.append((a,b))
    return same,comp
s,c=pairs(F)
print('identical:',s); print('complement:',c)
# near-identical (differ in exactly one section)
for a,b in itertools.combinations(names,2):
    d=[i+1 for i,(p,q) in enumerate(zip(F[a],F[b])) if p!=q]
    if len(d)==1: print('1-off',a,'|',b,'differ at s%d'%d[0])
random.seed(0); tot=[]
for _ in range(2000):
    G={k:''.join(random.sample(v,len(v))) for k,v in F.items()}
    a,b=pairs(G); tot.append(len(a)+len(b))
tot.sort(); real=len(s)+len(c)
print('real identical+complement',real,'; own-shuffle median',tot[1000],'; shuffles >= real',sum(t>=real for t in tot),'/2000')
