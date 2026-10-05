import sys, hashlib, struct
def segs(b):
    """Return list of (marker, offset, length, payload) and scan/trailer info."""
    out=[]; i=0
    assert b[0:2]==b'\xff\xd8', 'not jpeg'
    out.append(('SOI',0,2,b'')); i=2
    while i < len(b):
        if b[i]!=0xFF: raise ValueError(f'bad marker at {i}')
        while b[i]==0xFF: i+=1
        m=b[i]; i+=1
        name='%02X'%m
        if m==0xD9: out.append(('EOI',i-2,2,b'')); return out, i
        if 0xD0<=m<=0xD7 or m==0x01: out.append((name,i-2,2,b'')); continue
        L=struct.unpack('>H',b[i:i+2])[0]; p=b[i+2:i+L]
        out.append((name,i-2,L+2,p)); i+=L
        if m==0xDA:
            # entropy-coded data until a marker that is not RST/stuffing
            j=i
            while True:
                j=b.index(b'\xff',j)
                n=b[j+1]
                if n==0 or 0xD0<=n<=0xD7 or n==0xFF: j+=1 if n==0xFF else 2; continue
                break
            out.append(('ECS',i,j-i,b[i:j])); i=j
    return out, i
NAMES={'E0':'APP0','E1':'APP1','E2':'APP2','EB':'APP11','EE':'APP14','ED':'APP13','DB':'DQT','C4':'DHT','C0':'SOF0','C2':'SOF2','DA':'SOS','FE':'COM','DD':'DRI'}
def summary(path):
    b=open(path,'rb').read(); s,end=segs(b)
    return b,s,end
if __name__=='__main__':
    for p in sys.argv[1:]:
        b,s,end=summary(p)
        print('==',p,len(b),'trailer',len(b)-end)
        for n,o,L,pl in s:
            extra=''
            if n in('E0','E1','E2','FE','EB','ED','EE'): extra=repr(pl[:40])
            print(f'  {NAMES.get(n,n):6} @{o:8} len {L:8} {hashlib.md5(pl).hexdigest()[:8]} {extra}')
