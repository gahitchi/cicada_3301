import json,hashlib,struct,sys
P=json.load(open(sys.argv[1]))
out={}
for n in sorted(P,key=int):
    d=open(sys.argv[2]+'/'+P[n],'rb').read()
    i=2;segs=[];info={'bytes':len(d)}
    dqt=[];dht=[];app=[]
    while i<len(d):
        if d[i]!=0xFF: break
        mk=d[i+1]
        if mk==0xD9: break
        L=struct.unpack('>H',d[i+2:i+4])[0]; body=d[i+4:i+2+L]
        segs.append('%02X:%d'%(mk,L))
        if mk==0xDB:
            k=0
            while k<len(body):
                pq,tq=body[k]>>4,body[k]&15; sz=64*(2 if pq else 1)
                t=body[k+1:k+1+sz]; dqt.append((tq,t[0],sum(t),hashlib.md5(t).hexdigest()[:8])); k+=1+sz
        elif mk==0xC4:
            k=0
            while k<len(body):
                tc,th=body[k]>>4,body[k]&15; cnt=body[k+1:k+17]; ns=sum(cnt)
                dht.append(('%s%d'%('DA'[tc],th),ns,hashlib.md5(body[k:k+17+ns]).hexdigest()[:8])); k+=17+ns
        elif 0xE0<=mk<=0xEF:
            app.append((mk-0xE0,L,body[:12].split(b'\0')[0].decode('latin1'),hashlib.md5(body).hexdigest()[:8]))
            if mk==0xE0 and body[:4]==b'JFIF': info['density']=(body[7],struct.unpack('>HH',body[8:12]))
        elif mk in (0xC0,0xC1,0xC2):
            info['sof']=mk-0xC0; info['h'],info['w']=struct.unpack('>HH',body[1:5]); nc=body[5]
            info['comp']=[(body[6+3*c],body[7+3*c]>>4,body[7+3*c]&15,body[8+3*c]) for c in range(nc)]
        elif mk==0xDD: info['dri']=struct.unpack('>H',body[:2])[0]
        elif mk==0xFE: info['com']=body[:60].decode('latin1')
        elif mk==0xDA:
            # scan: find EOI
            j=i+2+L
            e=d.find(b'\xff\xd9',j)
            # handle progressive multiple scans: just find next marker FFxx not 00/D0-D7
            k=j
            while True:
                k=d.find(b'\xff',k)
                if d[k+1] in (0,)+tuple(range(0xD0,0xD8)): k+=2; continue
                break
            info.setdefault('scanlens',[]).append(k-j); i=k; continue
        i+=2+L
    eoi=d.find(b'\xff\xd9',i)
    info['trailer']=len(d)-(eoi+2) if eoi>=0 else None
    info['segs']=segs; info['dqt']=dqt; info['dht']=dht; info['app']=app
    out[n]=info
json.dump(out,open(sys.argv[3],'w'),indent=0)
