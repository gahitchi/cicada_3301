"""15 Oct: checks for leads 2-4 (connected/LEADS_from_above_2026-10-15.md)."""
import itertools, numpy as np, csv, collections, sys
sys.path.insert(0,'.'); from sentences import sentences
# ---- lead 2: section features fixed from the LP2-from-Above map BEFORE counting
F={ # sections 1..9
 'marked':        [0,1,1,1,0,0,1,1,0],
 'red_page_end':  [0,1,0,0,0,0,0,1,0],
 'cicada_last':   [1,0,0,0,0,0,0,1,1],
 'unframed':      [0,0,0,1,0,1,0,0,0],
 'number_set':    [0,0,1,1,0,0,1,1,0],
 'red_number':    [0,0,0,1,0,0,1,0,0],
 'quotes':        [0,1,0,1,0,0,0,1,0],
 'apostrophe':    [0,1,0,1,0,0,1,1,0],
 'comma':         [0,1,1,1,0,0,1,1,0],
 'second_title':  [0,1,0,1,0,0,1,0,0],
 'five_dots':     [0,1,0,0,1,0,0,0,0],
 'red_into_short':[0,0,1,0,0,0,0,1,0],
}
def agree(pairs): return sum(F[f][a]==F[f][b] for f in F for a,b in pairs)
mirror=[(0,8),(1,7),(2,6),(3,5)]
repeat=[(0,4),(1,5),(2,6),(3,7),(4,8)]   # shift by 4 (number pairs 3+4 -> 7+8)
null=[]
for perm in itertools.permutations(range(9)):
    null.append(agree([(perm[0],perm[8]),(perm[1],perm[7]),(perm[2],perm[6]),(perm[3],perm[5])]))
null=np.array(null); m=agree(mirror)
print('mirror agreements',m,'of',4*len(F),'| random orderings mean %.1f, share >= real %.4f'%(null.mean(),np.mean(null>=m)))
print('repeat(shift 4) agreements',agree(repeat),'of',5*len(F),'(per pair %.2f vs mirror %.2f)'%(agree(repeat)/5,m/4))
two=[f for f in F if sum(F[f])==2]
print('features held by exactly two sections:',{f:[i+1 for i,v in enumerate(F[f]) if v] for f in two})
# ---- lead 3: LP1 sections by the same marks
C=list(csv.DictReader(open('/mnt/project-files/atomic/chars.csv')))
Mk=list(csv.DictReader(open('/mnt/project-files/atomic/marks.csv')))
lp1={'A WARNING':[1],'WELCOME':[3,4,5],'KOAN 1':[6,7,8,9],'LOSS OF DIVINITY':[10,11,12,13],'KOAN 2':[14,15],'AN INSTRUCTION':[16]}
for name,imgs in lp1.items():
    I=set(map(str,imgs))
    ticks=sum(1 for r in Mk if r['img'] in I and r['kind']=='tick' and r['in_text_band']=='True')
    commas=sum(1 for r in Mk if r['img'] in I and r['kind']=='cluster3' and r['in_text_band']=='True')
    digits=sum(1 for r in C if r['img'] in I and r['kind']=='digit')
    paras=sum(1 for r in C if r['img'] in I and r['kind']=='paragraph_end')
    print('LP1',name,'imgs',imgs,'ticks(quotes/apostrophes)',ticks,'commas',commas,'digits',digits,'paragraph ends',paras)
# ---- lead 4: sentence right after each red title vs the rest of its section
S=sentences()
def opening_vs_rest(lo,hi,secstarts):
    out=[]
    for a,b in zip(secstarts,secstarts[1:]):
        ss=[s for s in S if a<=s['img0']<b]
        for i,s in enumerate(ss[:-1]):
            if s['red']>0 and ss[i+1]['red']==0:
                rest=[x['n_words'] for j,x in enumerate(ss) if x['red']==0 and j!=i+1]
                out.append((a,ss[i+1]['n_words'],float(np.median(rest)) if rest else None))
                break
    return out
print('LP1 opening sentence vs section median:',opening_vs_rest(1,16,[1,3,6,10,14,16,17]))
o=opening_vs_rest(17,72,[17,20,25,32,40,44,50,57,71,73])
print('LP2 opening sentence vs section median:',o)
for h,(lo,hi) in (('A',(17,44)),('B',(45,72))):
    print(' half',h,'longer than own section median:',sum(1 for a,n,m in o if lo<=a<=hi and n>m),'of',sum(1 for a,n,m in o if lo<=a<=hi))
