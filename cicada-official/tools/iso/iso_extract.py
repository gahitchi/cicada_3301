import os, struct, sys
iso, out = sys.argv[1], sys.argv[2]
f = open(iso, 'rb')
def rd(lba, n): f.seek(lba*2048); return f.read(n)
pvd = rd(16, 2048); assert pvd[1:6] == b'CD001'
def walk(lba, size, path):
    data = rd(lba, size); i = 0
    while i < len(data):
        l = data[i]
        if l == 0: i = (i//2048 + 1)*2048; continue
        rec = data[i:i+l]; i += l
        ext, sz = struct.unpack('<I', rec[2:6])[0], struct.unpack('<I', rec[10:14])[0]
        fl, nl = rec[25], rec[32]; name = rec[33:33+nl]
        if name in (b'\x00', b'\x01'): continue
        name = name.decode('ascii', 'replace').split(';')[0]
        p = os.path.join(path, name)
        if fl & 2: walk(ext, sz, p)
        else:
            os.makedirs(os.path.join(out, path), exist_ok=True)
            open(os.path.join(out, p), 'wb').write(rd(ext, sz)); print(sz, p)
root = pvd[156:190]
walk(struct.unpack('<I', root[2:6])[0], struct.unpack('<I', root[10:14])[0], '')
