import struct,collections
def load(p):
    b=open(p,'rb').read(); i=14; tracks=[]
    while i<len(b):
        L=struct.unpack('>I',b[i+4:i+8])[0]; d=b[i+8:i+8+L]; i+=8+L
        j=0; t=0; rs=None; on={}; notes=[]
        def vlq():
            nonlocal j
            v=0
            while True:
                v=(v<<7)|(d[j]&0x7f); j+=1
                if not d[j-1]&0x80: return v
        while j<len(d):
            t+=vlq(); st=d[j]
            if st==0xFF: j+=2; l=vlq(); j+=l; continue
            if st&0x80: rs=st; j+=1
            n=1 if (rs>>4) in(0xC,0xD) else 2; a=d[j:j+n]; j+=n
            if rs>>4==9 and a[1]>0: on[a[0]]=t
            elif rs>>4 in(8,9): notes.append((on.pop(a[0]),a[0],t-on.get(a[0],0) if False else None, t))
        notes=[(s,p,e-s) for s,p,_,e in notes]
        tracks.append(sorted(notes))
    return tracks
