import sys, math, hashlib, collections, gzip, lzma, re, os
X = sys.argv[1]
b = open(X+'/DATA/560.13','rb').read(); n=len(b)
def fac(m):
    f=[];p=2
    while p*p<=m:
        while m%p==0: f.append(p); m//=p
        p+=1
    if m>1: f.append(m)
    return f
print('size',n,'factors',fac(n))
def ent(s):
    c=collections.Counter(s); l=len(s); return -sum(v/l*math.log2(v/l) for v in c.values())
B=1<<20; es=[ent(b[i:i+B]) for i in range(0,n,B)]
print('1MB blocks',len(es),'entropy min %.5f max %.5f'%(min(es),max(es)))
c=collections.Counter(b); cnt=sorted(c.values()); exp=n/256
chi=sum((v-exp)**2/exp for v in c.values()); print('byte counts min',cnt[0],'max',cnt[-1],'chi2(255df) %.1f'%chi)
for bs in (16,512,2048,4096):
    h=collections.Counter(hashlib.md5(b[i:i+bs]).digest() for i in range(0,n-bs+1,bs))
    print('aligned',bs,'B blocks repeated:',sum(v-1 for v in h.values() if v>1))
# structure at boundaries: entropy of byte at offset mod k
for k in (16,512,2048):
    pos0=b[0::k]; print('bytes at offset%%%d==0 entropy %.4f (n=%d)'%(k,ent(pos0),len(pos0)))
for w,lab in ((b[:4096],'first 4KB'),(b[-4096:],'last 4KB'),(b[:256],'first 256B'),(b[-256:],'last 256B')):
    print(lab,'entropy %.3f'%ent(w),'printable %.2f'%(sum(32<=x<127 for x in w)/len(w)))
print('first 32',b[:32].hex(' ')); print('last 32',b[-32:].hex(' '))
z=sum(1 for i in range(n-1) if b[i]==0 and b[i+1]==0) if False else b.count(b'\x00'*8)
print('runs of 8 zero bytes',z)
for nm in ('560.17','_560.00'):
    o=open(X+'/DATA/'+nm,'rb').read()
    print(nm,len(o),fac(len(o)),'first16',o[:16].hex(' '),'last16',o[-16:].hex(' '),'entropy %.4f'%ent(o))
    pre=0
    while pre<len(o) and o[pre]==b[pre]: pre+=1
    print('  common prefix with 560.13',pre,'bytes; 560.13 contains its first 16B:', b.find(o[:16]), ' last16:', b.find(o[-16:]))
    for L in (8,):
        idx={}; hits=0
        for i in range(0,len(o)-L,4096):
            if b.find(o[i:i+L])>=0: hits+=1
        print('  sampled 8-byte chunks of',nm,'found in 560.13:',hits,'of',len(range(0,len(o)-L,4096)))
