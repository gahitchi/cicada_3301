import struct, sys, collections, math
iso=sys.argv[1]; f=open(iso,'rb'); data=f.read(); N=len(data)
def sec(l,n=2048): return data[l*2048:l*2048+n]
def fac(m):
    if m<2: return [m]
    r=[];p=2
    while p*p<=m:
        while m%p==0: r.append(p); m//=p
        p+=1
    if m>1: r.append(m)
    return r
print('ISO bytes',N,'sectors',N/2048, fac(N//2048))
# system area
sa=data[:16*2048]; print('system area nonzero bytes',sum(1 for x in sa if x))
l=16
while True:
    d=sec(l); t=d[0]
    print('VD at sector',l,'type',t,d[1:6])
    if t==1:
        g=lambda a,b: d[a:b].decode('ascii','replace').rstrip()
        print(' system id',repr(g(8,40)),'volume id',repr(g(40,72)))
        print(' volume space size',struct.unpack('<I',d[80:84])[0],'set size',struct.unpack('<H',d[120:122])[0],'seq',struct.unpack('<H',d[124:126])[0],'block',struct.unpack('<H',d[128:130])[0])
        print(' path table size',struct.unpack('<I',d[132:136])[0],'L-path lba',struct.unpack('<I',d[140:144])[0],'M-path lba',struct.unpack('>I',d[148:152])[0])
        for nm,a,b in (('volset',190,318),('publisher',318,446),('preparer',446,574),('application',574,702),('copyright',702,739),('abstract',739,776),('biblio',776,813)):
            print(' ',nm,repr(g(a,b)))
        for nm,a in (('created',813),('modified',830),('expires',847),('effective',864)):
            print(' ',nm,d[a:a+16],'tz',d[a+16])
        print(' app use nonzero',sum(1 for x in d[883:1395] if x not in (0,32)), repr(d[883:1395].rstrip(b'\x00 ')[:200]))
        pvd=d
    if t==0: print(' boot record', d[7:39], 'catalog lba', struct.unpack('<I',d[71:75])[0])
    if t==255: break
    l+=1
ext=[]
def walk(lba,size,path):
    dd=data[lba*2048:lba*2048+size]; i=0
    while i<len(dd):
        L=dd[i]
        if L==0: i=(i//2048+1)*2048; continue
        r=dd[i:i+L]; i+=L
        e=struct.unpack('<I',r[2:6])[0]; s=struct.unpack('<I',r[10:14])[0]
        dt=r[18:25]; fl=r[25]; nl=r[32]; nm=r[33:33+nl]
        su=r[33+nl+((nl+1)%2):]
        if nm in (b'\x00',b'\x01'):
            if nm==b'\x00': ext.append((e,s,path or '/','DIR',tuple(dt),fl,su[:60]))
            continue
        nm=nm.decode(); p=path+'/'+nm
        if fl&2: walk(e,s,p)
        else: ext.append((e,s,p,'FILE',tuple(dt),fl,su[:60]))
root=pvd[156:190]; walk(struct.unpack('<I',root[2:6])[0],struct.unpack('<I',root[10:14])[0],'')
ext.sort()
print('\nlba  size  end_lba  slack_nonzero name datetime(y+1900,m,d,h,mi,s,tz15m) flags')
prev_end=0
for e,s,p,k,dt,fl,su in ext:
    nsec=(s+2047)//2048; end=e+nsec
    slack=data[e*2048+s:end*2048]
    print(e,s,end,sum(1 for x in slack if x),p,k,(dt[0]+1900,)+dt[1:],fl, 'SUSP' if su.strip(b'\x00') else '')
    if e>prev_end: print('   gap sectors',prev_end,'-',e,'nonzero bytes',sum(1 for x in data[prev_end*2048:e*2048] if x) if prev_end>=18 else 'n/a')
    prev_end=max(prev_end,end)
print('after last file: sectors',prev_end,'-',N//2048,'nonzero',sum(1 for x in data[prev_end*2048:] if x))
# path table
pts=struct.unpack('<I',pvd[132:136])[0]; pl=struct.unpack('<I',pvd[140:144])[0]
print('L path table',sec(pl,pts).hex())
