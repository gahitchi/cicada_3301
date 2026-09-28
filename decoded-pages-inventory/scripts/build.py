import re,base64,io,html
from PIL import Image
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
md=open('/mnt/project-files/decoded-pages-inventory/CATALOGUE_decoded_pages_2026-09-28.md').read()
def inline(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'`(.+?)`',r'<code>\1</code>',s)
    return s
def bullets(block):
    out=[];cur=None
    items=[]
    for ln in block.split('\n'):
        if re.match(r'^\s*(- |\d+\. )',ln): items.append(re.sub(r'^\s*(- |\d+\. )','',ln))
        elif ln.strip() and items: items[-1]+=' '+ln.strip()
    return items
def thumb(n):
    im=Image.open(D+n+'.jpg').convert('RGB'); im.thumbnail((360,540),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=72); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def crop(p,w=900):
    im=Image.open(p).convert('RGB'); im.thumbnail((w,w)); b=io.BytesIO(); im.save(b,'PNG',optimize=True); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
sec0=md.split('## 0.')[1].split('\n---')[0]
findings=bullets(sec0)
sec1=md.split('## 1.')[1].split('\n---')[0]; facts=bullets(sec1)
sec3=md.split('## 3.')[1].split('## 4.')[0]; leads=bullets(sec3)
per=md.split('## 2. Per image')[1].split('\n---')[0]
cards=re.split(r'\n### ',per)[1:]
C='/mnt/project-files/decoded-pages-inventory/crops/'
cardhtml=[]
for c in cards:
    head,body=c.split('\n',1)
    num=head.split(' ')[0]
    title=head.split('—',1)[1].strip() if '—' in head else head[len(num):].strip(' ()').capitalize()
    items=bullets(body)
    lis=''
    for it in items:
        m=re.match(r'([A-Z][A-Za-z /]+?):\s(.*)',it)
        lab=''
        if m and len(m.group(1))<22: lab,it=m.group(1),m.group(2)
        cls=' class="interp"' if lab.startswith('Interpretation') else (' class="lead"' if lab.startswith('Lead') else '')
        lis+=f'<li{cls}>'+(f'<span class="k">{html.escape(lab)}</span>' if lab else '')+f'<span class="v">{inline(it)}</span></li>'
    src=num if num!='72' else '72'
    ctx=' ctx' if num=='72' else ''
    cardhtml.append(f'''<article class="pg{ctx}" id="img{num}"><figure><img src="{thumb(src)}" alt="Liber Primus image {num}" loading="lazy" width="360" height="540"><figcaption>{num}.jpg</figcaption></figure><div class="txt"><h3><span class="no">{num}</span>{inline(title)}</h3><ul>{lis}</ul></div></article>''')
hidden=None
gallery=[('commas.png','The comma (3 dots) in context, all 12 occurrences: 11, 12, 12, 13, 14, 15, 22, 28, 37, 55, 63, 73'),('dcs.png','Every drop cap in scope: 01 ᚱ, 03 ᚢ, 04 ᛒ, 06 ᚹ, 09 ᚹ, 10 ᚦ, 13 ᛋ, 13 ᚪ, 14 ᚪ, 16 ᚪ, 73 ᚫ, 74 ᛈ'),('06top.png','Image 06: the sage above the tablet, two spirals, the three-peak zigzag'),('74top.png','Image 74: the stippled insect, a 96 dpi bitmap enlarged 4.17×'),('73dots.png','Image 73: the five dots, left–right mirror of image 24'),('14body.png','Images 14–16: the lying man')]
gal=''.join(f'<figure class="g"><img src="{crop(C+f)}" alt="{html.escape(t)}" loading="lazy"><figcaption>{html.escape(t)}</figcaption></figure>' for f,t in gallery)
toc=''.join(f'<a href="#img{re.split(" ",c)[0]}">{re.split(" ",c)[0]}</a>' for c in cards)
li=lambda xs:''.join(f'<li>{inline(x)}</li>' for x in xs)
tpl=open('/tmp/claude-0/-home-claude/7c7f1365-b450-5a94-af8c-f66eaaaf8273/scratchpad/tpl.html').read()
out=tpl.replace('%FIND%',li(findings)).replace('%FACTS%',li(facts)).replace('%LEADS%',li(leads)).replace('%CARDS%',''.join(cardhtml)).replace('%GAL%',gal).replace('%TOC%',toc)
open('/tmp/claude-0/-home-claude/7c7f1365-b450-5a94-af8c-f66eaaaf8273/scratchpad/decoded-pages.html','w').write(out)
print(len(out))
