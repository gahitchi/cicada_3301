# T57: is the AN END "page" a page of Liber Primus itself? (see PREREG)
import hashlib,json,glob,csv,re
H='36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4'
from gp import *
txt=open('/mnt/project-files/external/primary/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt',encoding='utf-8').read()
pages=txt.split('%')
cands=[]
def add(label,s):
    b=s.encode('utf-8') if isinstance(s,str) else s
    for suf in (b'',b'\n',b'\r\n'): cands.append((label+('' if not suf else repr(suf)),b+suf))
seps=re.compile('[^'+RUNES+']')
for i,p in enumerate(pages+[txt]):
    lab='book' if i==len(pages) else f'p{i}'
    q=p.strip(); add(lab+':raw',q); add(lab+':raw_nolf',q.replace('\n',''))
    r=seps.sub('',p); add(lab+':runes',r)
    words=[w for w in re.split('[-./&$§%\\s]+',p) if any(ch in IDX for ch in w)]
    lw=[''.join(LAT[IDX[ch]] for ch in w if ch in IDX) for w in words]
    for j,s in enumerate((' '.join(lw),''.join(lw),' '.join(lw).lower(),''.join(lw).lower(),'-'.join(lw))): add(lab+f':lat{j}',s)
    add(lab+':gp',' '.join(str(PR[IDX[ch]]) for ch in r)); add(lab+':gpc',''.join(str(PR[IDX[ch]]) for ch in r))
d=json.load(open('/tmp/claude-0/-home-claude/6d45fe55-4f40-556b-b6c8-36b6a6513f03/scratchpad/lpc/data/solved_plaintext_runes.json'))
for k,v in d.items():
    s=lat(v['plain']); add(f'plain{k}',s); add(f'plain{k}l',s.lower())
kp=open('/mnt/project-files/external/primary/iddqd/liber-primus__translation/liber-primus__known-plain-text.txt',encoding='utf-8',errors='replace').read()
add('knownplain',kp); 
for j,line in enumerate(kp.split('\n')):
    if line.strip(): add(f'kpline{j}',line.strip())
for f in sorted(glob.glob('/mnt/project-files/external/primary/iddqd/liber-primus__images--full/*.jpg')): add('img'+f[-6:],open(f,'rb').read())
algs={'sha512':hashlib.sha512,'sha3_512':hashlib.sha3_512,'blake2b':hashlib.blake2b}
try: hashlib.new('whirlpool'); algs['whirlpool']=lambda b: hashlib.new('whirlpool',b)
except Exception: pass
hits=[];n=0
for lab,b in cands:
    for an,f in algs.items():
        n+=1
        if f(b).hexdigest()==H: hits.append((lab,an))
out={'candidates':len(cands),'hashes':n,'algorithms':list(algs),'hits':hits}
json.dump(out,open('../results/t57.json','w'),indent=1); print(out)
