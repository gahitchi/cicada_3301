import sys, math, collections
X,T=sys.argv[1],sys.argv[2]
b=open(X+'/DATA/560.13','rb').read(); m=open(X+'/AUDIO/761.MP3','rb').read()
tw=open(T+'/twitter.bin','rb').read(); b64=open(T+'/b64.txt','rb').read()
x=bytes(p^q^r for p,q,r in zip(b,m,tw))
print('560.13^761^twitter == b64.txt over',len(tw),'bytes:', x==b64[:len(x)])
y=bytes(p^q for p,q in zip(b,m))
def ent(s):
    c=collections.Counter(s); l=len(s); return -sum(v/l*math.log2(v/l) for v in c.values())
for a,z in ((0,64167),(64167,1<<20),(1<<20,len(m))):
    print('560.13^761.mp3 bytes %d-%d entropy %.4f'%(a,z,ent(y[a:z])))
print('560.13 bytes %d-%d entropy %.4f'%(64167,len(m),ent(b[64167:len(m)])), ' after 761 length: %.4f'%ent(b[len(m):len(m)+(1<<22)]))
