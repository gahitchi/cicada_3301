import json,re,glob,random,sys,collections
sys.argv=['x']
from t37 import spell
q=json.load(open('/mnt/project-files/atomic/derived/quotes.json'))
Q=[(s['open_page'],[len(w) for w in re.split('[-.]',s['text'].replace('/','')) if w]) for s in q['quote_spans'] if s['part']=='LP2']
files=sorted(glob.glob('../corp/gutenberg/*.txt')+glob.glob('../corp/git/*.txt')+glob.glob('../corp/webtext/*.txt'))
cache={}
def lens(w):
    if w not in cache: cache[w]=frozenset(len(s) for s in spell(w,cap=200))
    return cache[w]
corp=[]
for f in files:
    ws=re.findall(r"[a-z]+",open(f,errors='ignore').read().lower())
    corp.append((f.split('/')[-1],[lens(w) for w in ws],ws))
print('words',sum(len(c[1]) for c in corp),file=sys.stderr)
def best(sk):
    # longest run of consecutive quote words matched in consecutive corpus words; also full matches
    bl=0; full=[]; K=len(sk)
    for name,L,ws in corp:
        n=len(L)
        for a in range(n-K+1):
            j=0
            while j<K and sk[j] in L[a+j]: j+=1
            if j==K: full.append((name,' '.join(ws[a:a+K])))
    return full
def longest(sk):
    # longest common run anywhere (quote offset i, corpus offset a)
    bl=(0,None)
    for name,L,ws in corp:
        n=len(L)
        for i in range(len(sk)):
            t=sk[i]
            for a in range(n):
                if t in L[a]:
                    j=1
                    while i+j<len(sk) and a+j<n and sk[i+j] in L[a+j]: j+=1
                    if j>bl[0]: bl=(j,(name,i,' '.join(ws[a:a+j])))
    return bl
if __name__=='__main__':
    r=random.Random(3)
    for pg,sk in Q:
        f=best(sk); print('p',pg,len(sk),'full matches',len(f),f[:3])
