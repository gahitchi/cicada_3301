import sys,os,math,array,re,glob,subprocess,random
sys.path.insert(0,'.')
from lang import runes
import importlib
T24='../t24'
# digraph-English trigram LM (same smoothing as prep.py), trained on Gutenberg minus chesterton-thursday (held out)
tr=[]
for f in glob.glob('../corp/gutenberg/*.txt'):
    if 'thursday' in f: continue
    tr+=runes(open(f,errors='ignore').read()[:600000],True)
T=[0.1]*(29**3); B=[0.1]*(29**2)
for a,b,c in zip(tr,tr[1:],tr[2:]): T[a*841+b*29+c]+=1
for a,b in zip(tr,tr[1:]): B[a*29+b]+=1
L3=array.array('d');L2=array.array('d')
for a in range(29):
    for b in range(29):
        s=sum(T[a*841+b*29:a*841+b*29+29]); L3.extend(math.log(x/s) for x in T[a*841+b*29:a*841+b*29+29])
    s=sum(B[a*29:a*29+29]); L2.extend(math.log(x/s) for x in B[a*29:a*29+29])
os.chdir(T24); import st2; st2.LT3=L3; st2.LT2=L2
ct=list(open('stream.bin','rb').read())
def sc(r):
    s=0;d=[]
    for x in r: s+=st2.lm(d,x); d.append(x)
    return s/len(r)
eng=runes(' '.join(re.findall('[a-z]+',open('../corp/gutenberg/chesterton-thursday.txt').read().lower())[3000:6000]),True)
print('digraph LM: held-out digraph English %.2f, letter English %.2f, random %.2f'%(sc(eng[:3000]),sc(runes(' '.join(re.findall('[a-z]+',open('../corp/gutenberg/chesterton-thursday.txt').read().lower())[3000:6000]),False)[:3000]),sc([random.randrange(29) for _ in range(3000)])))
# planted control: digraph English under a random key with soft doublet redraw, decode3 with the true key list
r=random.Random(9); ks=[];c=[];i=0;prev=None
while len(c)<150:
    k=r.randrange(29); x=(eng[i]+k)%29
    if prev is not None and x==prev and r.random()<0.81: ks.append(k); continue
    ks.append(k); c.append(x); prev=x; i+=1
ks+= [r.randrange(29) for _ in range(20)]
print('control decode3 (sub):',round(st2.decode3(c,ks,0)[0],3))
def keysfor(g,s):
    exe=['./keys',str(g),str(s),'400'] if g<10 else ['t31/gens2','p',str(g),str(s),'400']
    return [int(x) for x in subprocess.run(exe,capture_output=True,text=True).stdout.split()]
if len(sys.argv)>2: sys.exit()
rows=[]
for f in glob.glob('res/*.txt')+glob.glob('t31/res/*.txt')+glob.glob('o*.txt'):
    R=[l.split() for l in open(f) if l[0].isdigit()]
    R=[(int(a),int(b),int(s),float(v)) for a,b,s,v in (x[:4] for x in R if len(x)>=4)]
    R.sort(key=lambda x:-x[3]); rows+=R[:int(sys.argv[1])]
rows=list(set(rows)); print('candidates',len(rows))
out=[]
for g,m,s,v in rows:
    d,dec=st2.decode3(ct[:150],keysfor(g,s),m); out.append((round(d,3),g,m,s,v,st2.lat(dec[:30])))
out.sort(reverse=True)
for o in out[:10]: print(o)
