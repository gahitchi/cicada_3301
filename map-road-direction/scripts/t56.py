# T56: Buddhist short keys, skip-aware, repeating (see PREREG)
import sys,os,json,numpy as np
LIB=sys.argv[1]; sys.argv=[sys.argv[0],'none',LIB]
exec(open('t54.py').read().split("if __name__=='__main__'")[0])
PH=['THE PATH IS BUT NO TRAVELLER ON IT IS SEEN','FORM IS EMPTINESS EMPTINESS IS FORM','GATE GATE PARAGATE PARASAMGATE BODHI SVAHA','OM MANI PADME HUM','NOBLE EIGHTFOLD PATH',
'RIGHT VIEW RIGHT INTENTION RIGHT SPEECH RIGHT ACTION RIGHT LIVELIHOOD RIGHT EFFORT RIGHT MINDFULNESS RIGHT CONCENTRATION','FOUR NOBLE TRUTHS','SUFFERING ORIGIN CESSATION PATH',
'BELIEVE NOTHING NO MATTER WHERE YOU READ IT OR WHO SAID IT UNLESS IT AGREES WITH YOUR OWN REASON']
PH+='EMPTINESS SUNYATA NIRVANA NIBBANA SAMSARA DHARMA DHAMMA BUDDHA ANATTA ANATMAN SATORI KENSHO MU ZEN KOAN BODHI SANGHA KARMA MAYA TATHATA EPIPHANY DEVOTED'.split()
KB={}
for p in PH:
    ws=p.split()
    for sp in ('GP','LET'):
        for d in ('D1','D2','D3','D4','D5'):
            k=derive(ws,sp,d)
            if len(k)<1: continue
            for dr in ('fwd','rev'): KB[(p[:30],sp,d,dr)]=k if dr=='fwd' else k[::-1]
for nm,a in (('108',[108]),('4-8',[4,8]),('3-4-8-12',[3,4,8,12]),('1..8',list(range(1,9))),('1..12',list(range(1,13)))):
    for dr in ('fwd','rev'): KB[('NUM'+nm,'','',dr)]=np.array(a[::(1 if dr=='fwd' else -1)])%29
KB={n:(np.resize(k,max(2,len(k))) ) for n,k in KB.items()}
c,page,_=load_lp2(); what=os.environ.get('WHAT','real'); out={'n_keys':len(KB)}
if what=='real':
    b=scan(c,page,KB); out['top20']=b[:20]; print(len(KB),b[:5])
else:
    for s in range(3):
        x=null_stream(len(c),seed=1200+s); b=scan(x,page,KB); out[f'null{s}']=b[:5]; print(s,b[:2],flush=True)
json.dump(out,open(f'../results/t56_{what}.json','w'),indent=1)
