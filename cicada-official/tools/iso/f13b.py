import sys, hashlib, collections
b=open(sys.argv[1]+'/DATA/560.13','rb').read(); n=len(b)
print(repr(b[:320]))
# where printable run ends
i=0; 
pr=[32<=x<127 for x in b[:4096]]
runs=[];s=None
for k,p in enumerate(pr):
    if p and s is None: s=k
    if not p and s is not None:
        if k-s>=8: runs.append((s,k-s,b[s:k]))
        s=None
print('printable runs >=8 in first 4KB:',runs[:40])
pos=collections.defaultdict(list)
for i in range(0,n-15,16): pos[b[i:i+16]].append(i)
for k,v in pos.items():
    if len(v)>1: print('repeat16',k.hex(' '),v)
