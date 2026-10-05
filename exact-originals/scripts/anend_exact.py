# AN END hash vs exact (store-unaltered) bytes of every official file in cicada-official archives.
import hashlib, os, sys, glob, json, time, random
sys.path.insert(0,os.path.dirname(__file__)); import jseg, gostcrypto
H='36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4'
ROOT=sys.argv[1]
fast={'sha512':hashlib.sha512,'sha3_512':hashlib.sha3_512,'blake2b':hashlib.blake2b,'whirlpool':lambda b:hashlib.new('whirlpool',b)}
def strb(b): return gostcrypto.gosthash.new('streebog512',data=b).hexdigest()
def variants(p,b):
    yield 'whole',b; yield 'rev',b[::-1]
    if b[:2]==b'\xff\xd8':
        try:
            s,end=jseg.segs(b)
            yield 'ecs',b''.join(pl for n,o,L,pl in s if n=='ECS')
            yield 'noapp',b''.join(b[o:o+L] for n,o,L,pl in s if not n.startswith('E'))
            yield 'tojeoi',b[:end]
            if end<len(b): yield 'trailer',b[end:]
        except Exception as e: pass
    # text files: strip trailing whitespace / CRLF forms
    if all(c<128 for c in b[:4000]) and len(b)<2_000_000:
        yield 'strip',b.strip(); yield 'crlf',b.replace(b'\r\n',b'\n').replace(b'\n',b'\r\n'); yield 'lf',b.replace(b'\r\n',b'\n')
files=sorted(p for p in glob.glob(ROOT+'/**/*',recursive=True) if os.path.isfile(p))
random.seed(3301); ctrlfiles=random.sample(files,4)
targets={H:'ANEND'}
for i,cf in enumerate(ctrlfiles):
    vs=list(variants(cf,open(cf,'rb').read())); lab,vb=vs[-1]
    an=list(fast)[i]; targets[fast[an](vb).hexdigest()]=f'CTRL:{an}:{os.path.relpath(cf,ROOT)}:{lab}'
targets[strb(open(ctrlfiles[0],'rb').read())]='CTRL:streebog:'+os.path.relpath(ctrlfiles[0],ROOT)+':whole'
hits=[];n=0;nb=0;t0=time.time()
for p in files:
    b=open(p,'rb').read()
    for lab,vb in variants(p,b):
        nb+=1
        for an,f in fast.items():
            n+=1
            if (d:=f(vb).hexdigest()) in targets: hits.append((targets[d],an,os.path.relpath(p,ROOT),lab))
        if len(vb)<4_000_000:
            n+=1
            if (d:=strb(vb)) in targets: hits.append((targets[d],'streebog',os.path.relpath(p,ROOT),lab))
res={'files':len(files),'byte_strings':nb,'hashes':n,'secs':round(time.time()-t0),'hits':hits,'controls_planted':len(targets)-1}
print(json.dumps(res,indent=1))
