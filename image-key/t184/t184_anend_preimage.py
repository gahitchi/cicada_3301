# T184: is the AN END "page that hashes to ..." an object we hold (page, section, book text or any file)?
# Extends T57 (SHA-512/SHA3/BLAKE2b, 3,258 renderings) with Whirlpool + Streebog-512, section texts,
# GP-index forms, rune word-separator variants, line-joined forms, reversed image bytes, and every held file.
import hashlib, os, re, sys, json, time, glob
sys.path.insert(0,'/mnt/project-files/map-road-direction/scripts')
from gp import RUNES, LAT, PR, IDX
import gostcrypto
H='36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4'
R='/mnt/project-files/external/primary/iddqd/'
txt=open(R+'liber-primus__transcription--master/liber-primus__transcription--master.txt',encoding='utf-8').read()
cands=[]
def add(lab,s):
    b=s.encode('utf-8') if isinstance(s,str) else s
    for suf in (b'',b'\n',b'\r\n'): cands.append((lab+('' if not suf else repr(suf)),b+suf))
def forms(lab,p):
    q=p.strip(); add(lab+':raw',q); add(lab+':raw_nolf',q.replace('\n','')); add(lab+':raw_crlf',q.replace('\n','\r\n'))
    lines=[l for l in p.split('\n') if any(c in IDX for c in l)]
    for L,lj in (('L','\n'),('J','')):
        wl=[[w for w in re.split('[^'+RUNES+']+',l) if w] for l in lines]
        for sn,sep in (('sp',' '),('no',''),('da','-')):
            add(f'{lab}:runes{L}{sn}',lj.join(sep.join(ws) for ws in wl))
            for case in (str.upper,str.lower):
                add(f'{lab}:lat{L}{sn}{case.__name__[0]}',case(lj.join(sep.join(''.join(LAT[IDX[c]] for c in w) for w in ws) for ws in wl)))
        r=[[IDX[c] for w in ws for c in w] for ws in wl]
        for sn,sep in (('sp',' '),('cm',','),('cs',', '),('no','')):
            add(f'{lab}:gpidx{L}{sn}',lj.join(sep.join(str(x) for x in l) for l in r))
            add(f'{lab}:gppr{L}{sn}',lj.join(sep.join(str(PR[x]) for x in l) for l in r))
pages=txt.split('%')
for i,p in enumerate(pages): forms(f'p{i}',p)
for i,s in enumerate(re.split('[§$]',txt)): forms(f's{i}',s)
for i,s in enumerate(re.split('&',txt)): forms(f'c{i}',s)
forms('book',txt); add('book:file',open(R+'liber-primus__transcription--master/liber-primus__transcription--master.txt','rb').read())
for f in glob.glob(R+'liber-primus__translation/*.txt')+glob.glob(R+'liber-primus__transcription--sentences/*'):
    if not os.path.isfile(f): continue
    t=open(f,encoding='utf-8',errors='replace').read(); n=os.path.basename(f)
    add(n,t); add(n+':strip',t.strip())
    for j,l in enumerate(t.split('\n')):
        if l.strip():
            for case in (str.upper,str.lower): add(f'{n}:l{j}{case.__name__[0]}',case(l.strip())); add(f'{n}:l{j}{case.__name__[0]}ns',case(re.sub(r'\s+','',l.strip())))
# solved plaintexts per page from atomic words
import csv
pl={}
for w in csv.DictReader(open('/mnt/project-files/atomic/words.csv',encoding='utf-8')):
    if w['solved']=='True' and w['plain_latin']: pl.setdefault(int(w['page_start']),[]).append(w['plain_latin'])
allw=[]
for pg,ws in sorted(pl.items()):
    allw+=ws
    for case in (str.upper,str.lower):
        add(f'plain{pg}{case.__name__[0]}sp',case(' '.join(ws))); add(f'plain{pg}{case.__name__[0]}no',case(''.join(ws)))
for case in (str.upper,str.lower): add(f'plainall{case.__name__[0]}sp',case(' '.join(allw))); add(f'plainall{case.__name__[0]}no',case(''.join(allw)))
# LP page images: bytes and reversed bytes
for f in sorted(glob.glob(R+'liber-primus__images--full/*')):
    b=open(f,'rb').read(); add('img:'+os.path.basename(f),b); add('imgrev:'+os.path.basename(f),b[::-1])
ntext=len(cands)
# every other held file, whole bytes (fast algorithms only)
files=[]
for root in ('/mnt/project-files/external','/mnt/project-files/uploads'):
    for dp,dn,fn in os.walk(root):
        for x in fn:
            p=os.path.join(dp,x)
            if os.path.isfile(p) and os.path.getsize(p)<200_000_000: files.append(p)
fast={'sha512':hashlib.sha512,'sha3_512':hashlib.sha3_512,'blake2b':hashlib.blake2b,'whirlpool':lambda b:hashlib.new('whirlpool',b)}
def strb(b): return gostcrypto.gosthash.new('streebog512',data=b).hexdigest()
# control: plant known digests of 3 candidates per algorithm, matcher must find them
targets={H:'ANEND'}
ctrl=[cands[17],cands[len(cands)//2],cands[ntext-1]]
for an,f in fast.items():
    for lab,b in ctrl: targets[f(b).hexdigest()]=f'CTRL:{an}:{lab}'
targets[strb(ctrl[0][1])]=f'CTRL:streebog:{ctrl[0][0]}'
hits=[];n=0;t0=time.time()
for lab,b in cands:
    for an,f in fast.items():
        d=f(b).hexdigest(); n+=1
        if d in targets: hits.append((targets[d],an,lab))
    if len(b)<3_000_000 or lab.startswith('img'):
        d=strb(b); n+=1
        if d in targets: hits.append((targets[d],'streebog',lab))
for p in files:
    b=open(p,'rb').read()
    for an,f in fast.items():
        d=f(b).hexdigest(); n+=1
        if d in targets: hits.append((targets[d],an,p))
real=[h for h in hits if h[0]=='ANEND']; c=[h for h in hits if h[0]!='ANEND']
out={'text_and_image_candidates':ntext,'files':len(files),'hashes':n,'controls_planted':len(targets)-1,'controls_found':len(set(h[0] for h in c)),'anend_hits':real,'secs':round(time.time()-t0)}
json.dump(out,open('/mnt/project-files/image-key/t184/t184_result.json','w'),indent=1); print(out)
