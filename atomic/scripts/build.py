# Build the atomic dataset for Liber Primus -> out/
import json,csv,os,numpy as np,collections
from PIL import Image
from lp import *
OUT='out'; os.makedirs(OUT,exist_ok=True)
M=json.load(open('metrics.json')); ADV=M['adv']
SOL=json.load(open('lpc/data/solved_plaintext_runes.json'))
AR=json.load(open('align_rows.json')); AL=json.load(open('align_lines.json')); MK=json.load(open('marks.json'))
arow={(r['page'],r['line'],r['col']):r for r in AR}
aline={(l['page'],l['line']):l for l in AL}
P=pages()
def part(p): return 'LP1' if p<15 else 'LP2'
chars=[]; runes=[]
seg=0; para=0; chap=0; word=0; clause=0; line_g=0
in_word=False
gchar=0; grune=0
page_rune_ct={}
rgbc={}
def red_frac(img,x,y,w):
    if img not in rgbc: rgbc.clear(); rgbc[img]=np.asarray(Image.open(f'img/{img:02d}.jpg').convert('RGB')).astype(np.int16)
    a=rgbc[img][y-57:y+57,x:x+w]
    ink=(a.mean(2)<140)|((a[:,:,0]-a[:,:,1])>80)
    if ink.sum()==0: return None
    return float((((a[:,:,0]-a[:,:,1])>80)&ink).sum()/ink.sum())
for p in range(73):
    im=img_of(p); prc=0
    sol=SOL.get(str(p)); solp=sol['plain'] if sol else None
    L=[l for l in P[p].split('\n')]
    li=-1
    for raw in L:
        s=raw.strip()
        if s=='' : continue
        if s in ('&','$','§'):
            kind={'&':'paragraph_end','$':'segment_end','§':'chapter_end'}[s]
            chars.append(dict(gid=gchar,page=p,img=im,line=None,col=None,ch=s,kind=kind,segment=seg,paragraph=para)); gchar+=1
            if s=='&': para+=1
            if s=='$': seg+=1
            if s=='§': chap+=1
            in_word=False; continue
        li+=1; line_g+=1
        text=raw.rstrip('/')
        for k,ch in enumerate(text):
            ar=arow.get((p,li,k))
            base=dict(gid=gchar,page=p,img=im,part=part(p),line=li,line_gid=line_g-1,col=k,ch=ch,segment=seg,paragraph=para,
                      x=ar['x'] if ar else None,y=ar['y'] if ar else None,verify=ar['status'] if ar else 'not_located',
                      tpl_dist=ar['d'] if ar else None,tpl_margin=ar['margin'] if ar else None,best_match=ar['best'] if ar else None)
            if ch in IDX:
                if not in_word: word+=1; in_word=True
                v=IDX[ch]
                w=int(round(ADV[ch]))
                rf=red_frac(im,ar['x'],ar['y'],w) if ar and ar['status']!='dropcap' else (1.0 if ar and ar['status']=='dropcap' else None)
                r=dict(base,kind='rune',rune_gid=grune,rune_in_page=prc,value=v,latin=LAT[v],prime=PR[v],word_gid=word-1,clause_gid=clause,
                       red=None if rf is None else round(rf,3),dropcap=bool(ar and ar['status']=='dropcap'),solved=sol is not None,
                       plain_value=solp[prc] if solp else None,plain_latin=LAT[solp[prc]] if solp else None,
                       key_diff=(v-solp[prc])%29 if solp else None)
                chars.append(r); runes.append(r); grune+=1; prc+=1
            elif ch=='-':
                chars.append(dict(base,kind='word_sep')); in_word=False
            elif ch=='.':
                chars.append(dict(base,kind='clause_sep')); in_word=False; clause+=1
            elif ch.isdigit() or ch.isalpha():
                chars.append(dict(base,kind='digit' if ch.isdigit() else 'latin')); in_word=False
            else:
                chars.append(dict(base,kind='other'))
            gchar+=1
        chars.append(dict(gid=gchar,page=p,img=im,part=part(p),line=li,line_gid=line_g-1,col=len(text),ch='/',kind='line_end',segment=seg,paragraph=para)); gchar+=1
    chars.append(dict(gid=gchar,page=p,img=im,part=part(p),line=None,col=None,ch='%',kind='page_end',segment=seg,paragraph=para)); gchar+=1
    page_rune_ct[p]=prc
    if sol: assert prc==len(solp),(p,prc,len(solp))
# words
W=collections.OrderedDict()
for r in runes: W.setdefault(r['word_gid'],[]).append(r)
words=[]
for wid,rs in W.items():
    for i,r in enumerate(rs): r['pos_in_word']=i; r['word_len']=len(rs)
    words.append(dict(word_gid=wid,page_start=rs[0]['page'],page_end=rs[-1]['page'],line_start=rs[0]['line'],line_end=rs[-1]['line'],
        split_across_lines=rs[0]['line_gid']!=rs[-1]['line_gid'],length=len(rs),runes=''.join(r['ch'] for r in rs),
        latin='-'.join(r['latin'] for r in rs),gp_sum=sum(r['prime'] for r in rs),value_sum=sum(r['value'] for r in rs),
        clause_gid=rs[0]['clause_gid'],segment=rs[0]['segment'],paragraph=rs[0]['paragraph'],solved=rs[0]['solved'],
        plain_latin=''.join(r['plain_latin'] for r in rs) if rs[0]['solved'] else None))
# clauses
Cl=collections.OrderedDict()
for r in runes: Cl.setdefault(r['clause_gid'],[]).append(r)
clauses=[dict(clause_gid=c,page_start=rs[0]['page'],page_end=rs[-1]['page'],n_runes=len(rs),n_words=len(set(r['word_gid'] for r in rs)),
    gp_sum=sum(r['prime'] for r in rs),segment=rs[0]['segment'],solved=rs[0]['solved']) for c,rs in Cl.items()]
# lines
lines=[]
for (p,li),l in sorted(aline.items()):
    rs=[r for r in runes if r['page']==p and r['line']==li]
    cs=[c for c in chars if c['page']==p and c.get('line')==li and c['kind'] not in('line_end',)]
    width_pred=sum(ADV.get(c['ch'],45) for c in cs)
    lines.append(dict(page=p,img=l['img'],line=li,text=l['text'],n_chars=len(cs),n_runes=len(rs),y=l.get('y'),x_start=l.get('x0'),
        x_end_pred=l.get('x_end_pred'),x_end_img=l.get('x_end_img'),width_pred=round(width_pred,1),dropcap=l.get('dropcap'),
        located=l.get('band') is not None,n_verified=l.get('n_ok'),first_rune=rs[0]['ch'] if rs else None,last_rune=rs[-1]['ch'] if rs else None,
        gp_sum=sum(r['prime'] for r in rs),segment=cs[0]['segment'] if cs else None))
# pages
IS=json.load(open('imgsum.json'))
pg=[]
for p in range(73):
    rs=[r for r in runes if r['page']==p]; im=img_of(p)
    pg.append(dict(page=p,img=im,part=part(p),lp2_page=p-15 if p>=15 else None,n_runes=len(rs),n_words=len(set(r['word_gid'] for r in rs)),
       n_lines=sum(1 for l in lines if l['page']==p),solved=str(p) in SOL,method=SOL[str(p)]['method'] if str(p) in SOL else None,
       gp_sum=sum(r['prime'] for r in rs),n_red_runes=sum(1 for r in rs if r['red'] and r['red']>0.5),
       img_mode=IS[str(im)]['mode'],ink_frac=round(IS[str(im)]['ink'],4),colour_frac=round(IS[str(im)]['colour'],4)))
for extra in (0,2):
    pg.append(dict(page=None,img=extra,part='LP1',note='title page, no transcription',img_mode=IS[str(extra)]['mode'],ink_frac=round(IS[str(extra)]['ink'],4)))
# marks: link to nearest located line
byimg=collections.defaultdict(list)
for l in lines:
    if l['y'] is not None: byimg[l['img']].append(l)
for m in MK:
    cy=(m['y0']+m['y1'])/2; cands=[l for l in byimg[m['img']] if abs(l['y']-cy)<=75]
    if cands:
        l=min(cands,key=lambda l:abs(l['y']-cy)); m['page']=l['page']; m['line']=l['line']
        prev=[c for c in chars if c['page']==l['page'] and c.get('line')==l['line'] and c.get('x') is not None and c['x']<=m['x0']+3]
        m['after_col']=prev[-1]['col'] if prev else -1
        m['after_char']=prev[-1]['ch'] if prev else None
        if prev:
            pc=prev[-1]; m['explained_by']=pc['ch'] if (pc['x']<= m['x0'] <= pc['x']+ADV.get(pc['ch'],45)+3 and pc['ch'] in '-.') else None
        else: m['explained_by']=None
    else:
        m['page']=None; m['line']=None; m['explained_by']=None
    m['in_text_band']=m['page'] is not None
def wcsv(name,rows):
    keys=[]; [keys.append(k) for r in rows for k in r if k not in keys]
    with open(f'{OUT}/{name}','w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=keys); w.writeheader()
        for r in rows: w.writerow({k:(json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v) for k,v in r.items()})
wcsv('chars.csv',chars); wcsv('runes.csv',runes); wcsv('words.csv',words); wcsv('clauses.csv',clauses)
wcsv('lines.csv',lines); wcsv('pages.csv',pg); wcsv('marks.csv',MK)
json.dump(dict(adv=ADV,note='ink-left to ink-left advance in px at 400 dpi, fitted on 425 exactly matching lines, RMS 0.44 px'),open(f'{OUT}/glyph_metrics.json','w'),ensure_ascii=False,indent=1)
print(len(chars),len(runes),len(words),len(clauses),len(lines),len(pg),len(MK))
print(collections.Counter(c['kind'] for c in chars))
