# T58 (tradition phrases) + T59 (Agrippa planetary squares) as repeating keys, skip-aware
import sys,os,json,numpy as np
LIB=sys.argv[1]; sys.argv=[sys.argv[0],'none',LIB]
exec(open('t54.py').read().split("if __name__=='__main__'")[0])
PH=['I AM THE WAY THE TRUTH AND THE LIFE','WHAT YOU SEEK IS SEEKING YOU','WHEN YOU COME TO KNOW YOURSELVES THEN YOU WILL BECOME KNOWN',
'WHOEVER FINDS THE INTERPRETATION OF THESE SAYINGS WILL NOT EXPERIENCE DEATH','SEEK AND YE SHALL FIND KNOCK AND IT SHALL BE OPENED UNTO YOU',
'AS ABOVE SO BELOW','KNOW THYSELF','THE TAO THAT CAN BE TOLD IS NOT THE ETERNAL TAO','THE TAO IS EMPTY','IN THE BEGINNING WAS THE WORD',
'SEFER SEFAR SIPPUR','THIRTY TWO PATHS OF WISDOM','TAT TVAM ASI','NETI NETI','DO WHAT THOU WILT SHALL BE THE WHOLE OF THE LAW',
'EVERY MAN AND EVERY WOMAN IS A STAR','THE KINGDOM OF GOD IS WITHIN YOU']
PH+='TAO LOGOS GNOSIS SOPHIA PLEROMA ABRAXAS AEON ATMAN BRAHMAN EINSOF KETHER MALKUTH TIPHARETH HERMES THOTH TRISMEGISTUS INDRA CICADA MUSES PHAEDRUS PILGRIM PRIMUS'.split()
KB={}
for p in PH:
    for sp in ('GP','LET'):
        for d in ('D1','D2','D3','D4','D5'):
            k=derive(p.split(),sp,d)
            if len(k)<1: continue
            for dr in ('fwd','rev'): KB[('T58',p[:28],sp,d,dr)]=k if dr=='fwd' else k[::-1]
SQ={'saturn':[[4,9,2],[3,5,7],[8,1,6]],
'jupiter':[[4,14,15,1],[9,7,6,12],[5,11,10,8],[16,2,3,13]],
'mars':[[11,24,7,20,3],[4,12,25,8,16],[17,5,13,21,9],[10,18,1,14,22],[23,6,19,2,15]],
'sun':[[6,32,3,34,35,1],[7,11,27,28,8,30],[19,14,16,15,23,24],[18,20,22,21,17,13],[25,29,10,9,26,12],[36,5,33,4,2,31]],
'venus':[[22,47,16,41,10,35,4],[5,23,48,17,42,11,29],[30,6,24,49,18,36,12],[13,31,7,25,43,19,37],[38,14,32,1,26,44,20],[21,39,8,33,2,27,45],[46,15,40,9,34,3,28]],
'mercury':[[8,58,59,5,4,62,63,1],[49,15,14,52,53,11,10,56],[41,23,22,44,45,19,18,48],[32,34,35,29,28,38,39,25],[40,26,27,37,36,30,31,33],[17,47,46,20,21,43,42,24],[9,55,54,12,13,51,50,16],[64,2,3,61,60,6,7,57]],
'moon':[[37,78,29,70,21,62,13,54,5],[6,38,79,30,71,22,63,14,46],[47,7,39,80,31,72,23,55,15],[16,48,8,40,81,32,64,24,56],[57,17,49,9,41,73,33,65,25],[26,58,18,50,1,42,74,34,66],[67,27,59,10,51,2,43,75,35],[36,68,19,60,11,52,3,44,76],[77,28,69,20,61,12,53,4,45]]}
chk={}
for n,s in SQ.items():
    a=np.array(s); m=len(a); tgt=m*(m*m+1)//2
    ok=all(a.sum(1)==tgt) and all(a.sum(0)==tgt) and np.trace(a)==tgt and np.trace(a[::-1])==tgt and sorted(a.ravel())==list(range(1,m*m+1))
    chk[n]=bool(ok)
    if not ok: continue
    for rd,v in (('rows',a.ravel()),('cols',a.T.ravel())):
        for tf,w in (('mod29',v%29),('minus1',(v-1)%29)):
            for dr in ('fwd','rev'): KB[('T59',n,rd,tf,dr)]=w if dr=='fwd' else w[::-1]
print('magic check',chk)
c,page,_=load_lp2(); what=os.environ.get('WHAT','real'); out={'n_keys':len(KB),'magic_check':chk}
if what=='real':
    b=scan(c,page,KB); out['top20']=b[:20]; print(len(KB),b[:5])
    for fam in ('T58','T59'):
        out['best_'+fam]=[x for x in b if x[1].startswith(fam)][:3]
else:
    for s in range(3):
        x=null_stream(len(c),seed=1500+s); b=scan(x,page,KB); out[f'null{s}']=b[:3]; print(s,b[:2],flush=True)
json.dump(out,open(f'../results/t58_59_{what}.json','w'),indent=1)
