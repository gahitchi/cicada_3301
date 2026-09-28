import sys,struct
from PIL import Image
def segs(d):
    i=2;out=[]
    while d[i]==0xFF:
        m=d[i+1]; L=struct.unpack('>H',d[i+2:i+4])[0]
        out.append((m,d[i+4:i+2+L]))
        if m==0xDA: break
        i+=2+L
    return out
def qual(q):
    std=[16,11,10,16,24,40,51,61,12,12,14,19,26,58,60,55,14,13,16,24,40,57,69,56,14,17,22,29,51,87,80,62,18,22,37,56,68,109,103,77,24,35,55,64,81,104,113,92,49,64,78,87,103,121,120,101,72,92,95,98,112,100,103,99]
    for Q in range(1,101):
        s=5000//Q if Q<50 else 200-2*Q
        if sorted(max(1,min(255,(v*s+50)//100)) for v in std)==sorted(q): return Q
    return '?'
for f in sys.argv[1:]:
    d=open(f,'rb').read(); S=segs(d); im=Image.open(f)
    names={0xE0:'APP0',0xE2:'APP2',0xEE:'APP14',0xDB:'DQT',0xC0:'SOF0',0xC4:'DHT',0xDA:'SOS',0xFE:'COM'}
    dht=[len(b) for m,b in S if m==0xC4]
    icc=[b for m,b in S if m==0xE2]
    desc=''
    if icc:
        p=icc[0][14:]; n=struct.unpack('>I',p[128:132])[0]
        for k in range(n):
            sig,off,ln=struct.unpack('>4sII',p[132+12*k:144+12*k])
            if sig==b'desc': desc=p[off+12:off+12+struct.unpack('>I',p[off+8:off+12])[0]].rstrip(b'\0').decode(errors='replace')
        desc+=f' len={len(icc[0])} md5=' + __import__('hashlib').md5(p).hexdigest()[:8]
    app0=[b for m,b in S if m==0xE0][0]
    print(f, im.mode, im.size, [names.get(m,hex(m)) for m,_ in S], 'DHTlen',dht, 'Q',qual(list(im.quantization[0])), 'units',app0[7],struct.unpack('>HH',app0[8:12]), desc)
