import sys,re,random,collections
import os; sys.path.insert(0,os.path.abspath("../t24")); _c=os.getcwd(); os.chdir("../t24")
import st2
os.chdir(_c)
G="F U TH O R C G W H N I J EO P X S T B E M L NG OE D A AE Y IA EA".split(); V={g:i for i,g in enumerate(G)}
V.update(K=5,V=1,Z=15,Q=5)
DG=['TH','EO','NG','OE','AE','IA','IO','EA']
def runes(t,digraph):
    t=t.upper().replace('Þ','TH').replace('Ð','TH').replace('Æ','AE').replace('Ƿ','W')
    out=[];i=0
    t=re.sub('[^A-Z]','',t)
    while i<len(t):
        if digraph:
            m=[d for d in DG if t.startswith(d,i)]
            if m: out.append(V['IA' if m[0]=='IO' else m[0]]); i+=2; continue
        out.append(V[t[i]]); i+=1
    return out
def score(r): d=[];s=0
def sc(r):
    s=0;d=[]
    for x in r: s+=st2.lm(d,x); d.append(x)
    return s/len(r)
if __name__=='__main__':
    secs={};cur=None
    for l in open('langs.txt'):
        l=l.strip()
        if l.startswith('#'): cur=l[1:]; secs[cur]=''; continue
        secs[cur]+=' '+l
    eng=' '.join(re.findall('[a-z]+',open('../corp/gutenberg/chesterton-thursday.txt').read().lower())[3000:9000])
    secs['english_letter_level']=eng; secs['english_digraph']=eng
    rnd=random.Random(1)
    for k,t in secs.items():
        for dg in ((True,False) if k in('latin','oldenglish') else ((k=='english_digraph'),)):
            r=runes(t,dg); w=[sc(r[a:a+150]) for a in range(0,len(r)-150,50)]; w26=[sc(r[a:a+26]) for a in range(0,len(r)-26,13)]
            print(k,'digraph' if dg else 'letters',len(r),'150-rune mean %.2f min %.2f max %.2f'%(sum(w)/len(w),min(w),max(w)),' 26-rune below -3.45: %d/%d'%(sum(x< -3.45 for x in w26),len(w26)))
    r=[rnd.randrange(29) for _ in range(3000)]; print('random 150 %.2f'%sc(r[:150]))
