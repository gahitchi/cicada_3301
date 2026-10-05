# Structural sweep: for every exact file, find where the format says the file ends, trailing bytes,
# metadata/comment segments, and unusual chunks.
import os, sys, glob, struct, json, zlib, re
sys.path.insert(0,os.path.dirname(__file__)); import jseg
ROOT=sys.argv[1]
def jpeg(b):
    s,end=jseg.segs(b); meta=[]
    for n,o,L,p in s:
        if n.startswith('E') or n=='FE':
            tag=p[:12].split(b'\x00')[0]
            meta.append((n,L,tag.decode('latin1')[:20]))
    sof=[ (n,p[:8].hex()) for n,o,L,p in s if n in('C0','C1','C2')]
    return {'end':end,'meta':meta,'sof':sof,'nscan':sum(1 for x in s if x[0]=='DA')}
def png(b):
    i=8; ch=[]
    while i<len(b):
        L=struct.unpack('>I',b[i:i+4])[0]; t=b[i+4:i+8].decode('latin1')
        ok= zlib.crc32(b[i+4:i+8+L])&0xffffffff==struct.unpack('>I',b[i+8+L:i+12+L])[0] if i+12+L<=len(b) else False
        ch.append((t,L,ok)); i+=12+L
        if t=='IEND': break
    return {'end':i,'meta':[c for c in ch if c[0] not in('IDAT',)],'nidat':sum(1 for c in ch if c[0]=='IDAT')}
def gif(b):
    # walk blocks
    i=13; flags=b[10]
    if flags&0x80: i+=3*(2<<(flags&7))
    ext=[]
    while i<len(b):
        c=b[i]
        if c==0x3B: return {'end':i+1,'meta':ext}
        if c==0x21:
            lab=b[i+1]; i+=2; data=b''
            while b[i]: data+=b[i+1:i+1+b[i]]; i+=1+b[i]
            i+=1; ext.append((hex(lab),len(data),data[:30].decode('latin1') if lab in(0xfe,0xff,0x01) else ''))
        elif c==0x2C:
            fl=b[i+9]; i+=10
            if fl&0x80: i+=3*(2<<(fl&7))
            i+=1
            while b[i]: i+=1+b[i]
            i+=1
        else: return {'end':i,'meta':ext,'err':'bad block'}
    return {'end':len(b),'meta':ext,'err':'no trailer'}
def mp3(b):
    meta=[]; i=0
    if b[:3]==b'ID3':
        sz=(b[6]<<21)|(b[7]<<14)|(b[8]<<7)|b[9]; meta.append(('ID3v2',sz)); i=10+sz
    # walk frames
    br={1:[0,32,40,48,56,64,80,96,112,128,160,192,224,256,320,0]}
    sr=[44100,48000,32000]; nfr=0; start=i; gaps=0
    while i+4<=len(b):
        h=struct.unpack('>I',b[i:i+4])[0]
        if (h>>21)&0x7ff==0x7ff and (h>>19)&3==3 and (h>>17)&3==1:
            bi=(h>>12)&15; si=(h>>10)&3; pad=(h>>9)&1
            if bi in(0,15) or si==3: break
            L=144000*br[1][bi]//sr[si]+pad; i+=L; nfr+=1
        else:
            if b[i:i+3]==b'TAG': meta.append(('ID3v1',128)); i+=128; continue
            break
    return {'end':i,'meta':meta,'frames':nfr,'first_frame':start}
def ogg(b):
    i=0; pages=0; com=[]
    while b[i:i+4]==b'OggS':
        ns=b[i+26]; segs=b[i+27:i+27+ns]; L=27+ns+sum(segs)
        body=b[i+27+ns:i+L]
        if b'\x03vorbis' in body[:7]: com.append(body[:200])
        i+=L; pages+=1
    return {'end':i,'meta':[c.decode('latin1') for c in com],'pages':pages}
def mid(b):
    i=0; tr=[]; ev=[]
    while i<len(b):
        t=b[i:i+4]; L=struct.unpack('>I',b[i+4:i+8])[0]; tr.append((t.decode('latin1'),L)); 
        if t==b'MTrk':
            d=b[i+8:i+8+L]; j=0; rs=None
            while j<len(d):
                while d[j]&0x80: j+=1
                j+=1
                st=d[j]
                if st==0xFF:
                    ty=d[j+1]; j+=2; l=0
                    while True:
                        l=(l<<7)|(d[j]&0x7f); j+=1
                        if not d[j-1]&0x80: break
                    ev.append(('meta',hex(ty),d[j:j+l][:60].decode('latin1'))); j+=l
                elif st in(0xF0,0xF7):
                    j+=1; l=0
                    while True:
                        l=(l<<7)|(d[j]&0x7f); j+=1
                        if not d[j-1]&0x80: break
                    ev.append(('sysex',l,d[j:j+l].hex()[:40])); j+=l
                else:
                    if st&0x80: rs=st; j+=1
                    j+= 1 if (rs>>4) in (0xC,0xD) else 2
        i+=8+L
        if i>=len(b): break
    return {'end':i,'meta':[e for e in ev if e[0]!='meta' or e[1] not in('0x51','0x58','0x59','0x2f')], 'chunks':tr}
fmt=[(b'\xff\xd8','jpeg',jpeg),(b'\x89PNG','png',png),(b'GIF8','gif',gif),(b'OggS','ogg',ogg),(b'MThd','mid',mid),(b'ID3','mp3',mp3),(b'\xff\xfb','mp3',mp3),(b'\xff\xfa','mp3',mp3)]
out=[]
for p in sorted(glob.glob(ROOT+'/**/*',recursive=True)):
    if not os.path.isfile(p) or '/crawl/' in p: continue
    b=open(p,'rb').read(); r={'path':os.path.relpath(p,ROOT),'size':len(b)}
    for mg,name,fn in fmt:
        if b.startswith(mg):
            r['fmt']=name
            try: r.update(fn(b))
            except Exception as e: r['err']=repr(e)[:80]
            if 'end' in r: r['trailing']=len(b)-r['end']
            break
    else:
        # look for embedded signatures inside non-media files
        r['fmt']='other'
    out.append(r)
json.dump(out,open('structure.json','w'),indent=0)
for r in out:
    if r['fmt']!='other': print(r['fmt'],r['size'],'trail',r.get('trailing'),r.get('err',''),r['path'][-70:], str(r.get('meta'))[:200])
