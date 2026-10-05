import json, socket, subprocess, sys, time, os, hashlib
ISO, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT+'/vga', exist_ok=True); os.makedirs(OUT+'/frames', exist_ok=True)
sock = OUT+'/qmp.sock'
if os.path.exists(sock): os.remove(sock)
cmd = ['qemu-system-i386','-m','256','-accel','tcg','-cdrom',ISO,'-boot','d','-no-reboot',
       '-display','none','-vga','std','-qmp','unix:'+sock+',server,nowait',
       '-serial','file:'+OUT+'/serial.log',
       '-netdev','user,id=n0','-device','e1000,netdev=n0','-object','filter-dump,id=f0,netdev=n0,file='+OUT+'/net.pcap',
       '-D',OUT+'/cdtrace.log',
       '-trace','enable=ide_atapi_cmd_read','-trace','enable=cd_read_sector']
p = subprocess.Popen(cmd, stdout=open(OUT+'/qemu.out','w'), stderr=open(OUT+'/cdtrace.log','w'))
time.sleep(1.5)
s = socket.socket(socket.AF_UNIX); s.connect(sock); f = s.makefile('rw')
def rd():
    while True:
        m = json.loads(f.readline())
        if 'event' in m:
            ev.write(json.dumps(m)+'\n'); ev.flush(); continue
        return m
def q(c, **a):
    f.write(json.dumps({'execute':c,'arguments':a} if a else {'execute':c})+'\n'); f.flush(); return rd()
ev = open(OUT+'/qmp_events.log','w')
f.readline(); q('qmp_capabilities')
t0 = time.time(); last = None; nframe = 0; seen_msg = False; dumped = False; lastshot = 0
log = open(OUT+'/vga_timeline.log','w')
while p.poll() is None and time.time()-t0 < 25*60:
    t = time.time()-t0
    try:
        q('pmemsave', val=0xB8000, size=32768, filename=OUT+'/vga_tmp.bin')
    except Exception as e:
        break
    try: b = open(OUT+'/vga_tmp.bin','rb').read()
    except: b = b''
    h = hashlib.md5(b).hexdigest()
    if h != last:
        open(f'{OUT}/vga/{nframe:05d}_{t:08.2f}.bin','wb').write(b)
        txt = ''.join(chr(b[i]) if 32 <= b[i] < 127 else ' ' for i in range(0, len(b), 2))
        lines = [txt[i:i+80].rstrip() for i in range(0,len(txt),80)]
        log.write(f'=== t={t:.2f}s frame {nframe}\n' + '\n'.join(l for l in lines if l) + '\n'); log.flush()
        nframe += 1; last = h
        if 'Good luck' in txt and not seen_msg:
            seen_msg = True
            q('stop'); q('screendump', filename=OUT+'/frames/message.ppm')
            st = q('query-blockstats'); open(OUT+'/blockstats_at_message.json','w').write(json.dumps(st,indent=1))
            q('dump-guest-memory', paging=False, protocol='file:'+OUT+'/ram_at_message.elf')
            q('cont')
    if t - lastshot >= 1.0:
        q('screendump', filename=f'{OUT}/frames/{int(t):05d}.ppm'); lastshot = t
    time.sleep(0.1)
try:
    st = q('query-blockstats'); open(OUT+'/blockstats_end.json','w').write(json.dumps(st,indent=1))
except Exception: pass
p.wait(timeout=30) if p.poll() is None else None
print('elapsed', round(time.time()-t0,1), 'vga frames', nframe, 'message seen', seen_msg, 'qemu rc', p.poll())
