import sys,gzip,datetime,collections,hashlib
raw=open(sys.argv[1],'rb').read(); d=gzip.decompress(raw)
# gzip header details
print('gzip header', raw[:10].hex(), 'mtime', int.from_bytes(raw[4:8],'little'), 'trailing after gzip?')
import zlib
do=zlib.decompressobj(31); out=do.decompress(raw); print('gzip unused tail bytes',len(do.unused_data), do.unused_data[:32].hex())
i=0; ents=[]
while i<len(d):
    h=d[i:i+110]
    if h[:6]!=b'070701': print('bad magic at',i, d[i:i+16]); break
    f=[int(h[6+8*k:14+8*k],16) for k in range(13)]
    ino,mode,uid,gid,nlink,mtime,fs,_,_,_,_,nsz,_=f
    name=d[i+110:i+110+nsz-1].decode('latin1')
    j=(i+110+nsz+3)&~3; data=d[j:j+fs]; i=(j+fs+3)&~3
    if name=='TRAILER!!!': print('trailer at',i,'remaining bytes after trailer',len(d)-i, 'nonzero', sum(1 for x in d[i:] if x)); break
    ents.append((name,mode,fs,mtime,uid,gid,data))
print('entries',len(ents))
mc=collections.Counter(e[3] for e in ents)
for t,c in mc.most_common(8): print('mtime',datetime.datetime.utcfromtimestamp(t),'count',c)
base=mc.most_common(1)[0][0]
print('--- entries whose mtime differs from the most common one')
for e in ents:
    if e[3]!=base: print(datetime.datetime.utcfromtimestamp(e[3]), oct(e[1]), e[2], e[4],e[5], e[0], hashlib.sha256(e[6]).hexdigest()[:12] if e[2] else '')
import os
od=sys.argv[2]
for e in ents:
    if e[0].startswith(('usr/local','tmp','home','root','opt','etc/sysconfig','etc/init.d/tc','etc/inittab','etc/profile','opt/bootlocal','etc/skel')) and e[2] and (e[1]&0o170000)==0o100000:
        p=os.path.join(od,e[0]); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(e[6])
