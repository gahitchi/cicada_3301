import json
D={o['img']:o for o in json.load(open('strips_data.json'))}
base=dict(runs=1,drop=1,sr=True,er=False,g10=0,gblk=0,q=0,a=0,g23=0)
D[73]=dict(base,img=73,sec=10,kind='M',start=True,g13=2,g10=1,num='hex block',comma=1,para=3)
D[74]=dict(base,img=74,sec=11,kind='P',start=True,g13=1,g23=1,num='',comma=0,para=1)
FR=[(17,19,'cross frames'),(20,24,'spiral scroll frames'),(25,31,'bare tree frames'),(32,40,''),(41,43,'insect frames'),(44,49,''),(50,56,'row frames'),(57,72,'vine frames')]
SG={74:'insect',19:'cicada',24:'frame variant, 5 dots',31:'mayfly',32:'∞ under block',39:'corpse, cross',40:'5 dots',44:'cicada wing',49:'blurred tree',70:'cicada',72:'cicada'}
def runs(a,b,spans):
    out=[]
    for s,e,t in spans:
        s2,e2=max(s,a),min(e,b)
        if s2>e2: continue
        out.append((s2,e2,t))
    return out
def half(a,b,name):
    pages=range(a,b+1); h=[]
    h.append(f'<h3 class="half">{name}</h3><div class="strip"><table class="map"><thead><tr><th scope="row">image</th>')
    for p in pages:
        cls=' class="hot"' if p in (24,70) else (' class="end"' if p>72 else '')
        h.append(f'<th{cls}>{p}{"<sup>*</sup>" if p==24 else ""}</th>')
    h.append('</tr></thead><tbody>')
    # section row
    secs=[];cur=None
    for p in pages:
        o=D[p]
        if cur and cur[2]==o['sec']: cur[1]=p
        else:
            cur=[p,p,o['sec'],o['kind']]; secs.append(cur)
    h.append('<tr><th scope="row">section</th>')
    for p in pages:
        o=D[p]
        h.append(f'<td class="sec {"m" if o["kind"]=="M" else "p"}{" st" if o["start"] else ""}">s{o["sec"]}<br>{o["kind"]}</td>')
    h.append('</tr>')
    def row(label,f):
        h.append(f'<tr><th scope="row">{label}</th>'+''.join(f'<td>{f(D[p])}</td>' for p in pages)+'</tr>')
    R=lambda s:f'<b class="r">{s}</b>'
    row('red runs',lambda o:R(o['runs']) if o['runs'] else '')
    row('drop caps',lambda o:R('▮'*o['drop']) if o['drop'] else '')
    row('page starts / ends red',lambda o:(R('start') if o['sr'] else '')+('<br>' if o['sr'] and o['er'] else '')+(R('END') if o['er'] else ''))
    row('ornaments',lambda o:' '.join([R('13')]*o['g13']+[R('10')]*o['g10']+['<b class="k">13</b>']*o['gblk']+[R('23')]*o.get('g23',0)))
    row('numbers',lambda o:o['num'].replace('●','<b class="r">●</b>'))
    row('commas',lambda o:',' if o['comma'] else '')
    row('quotes',lambda o:'“'*o['q'])
    row('apostrophes',lambda o:'’'*o['a'])
    row('paragraph ends',lambda o:'¶'*o['para'])
    def fr(p):
        for s_,e_,t in FR:
            if s_<=p<=e_: return t.split()[-2] if t else ''
        return ''
    h.append('<tr><th scope="row">frames</th>'+''.join(f'<td class="{"fr" if fr(p) else ""}">{fr(p)}</td>' for p in pages)+'</tr>')
    row('single pictures',lambda o:SG.get(o['img'],''))
    h.append('</tbody></table></div>')
    return ''.join(h)
css='''
.strip { overflow-x: auto; -webkit-overflow-scrolling: touch; border: 1px solid var(--rule); border-radius: 6px; background: var(--panel); }
table.map { width: auto; min-width: 100%; border-collapse: separate; border-spacing: 0; font: .78rem/1.3 var(--mono); }
table.map caption { text-align: left; padding: 8px 10px; font: 700 .95rem var(--display); color: var(--ink); caption-side: top; }
table.map th, table.map td { border-top: 1px solid var(--rule); padding: 5px 4px; text-align: center; vertical-align: middle; min-width: 2.6rem; width: auto; }
table.map th[scope=row] { position: sticky; left: 0; z-index: 1; background: var(--panel); text-align: left; min-width: 7.2rem; max-width: 7.2rem; font: 500 .74rem var(--body); color: var(--muted); border-right: 1px solid var(--rule); }
table.map thead th { color: var(--muted); font-weight: 500; }
table.map thead th.hot { color: var(--red); font-weight: 700; } table.map thead th.end { font-style: italic; color: var(--fact); }
table.map td.sec { font: 700 .74rem var(--body); } table.map td.sec.st { box-shadow: inset 2px 0 0 var(--ink); }
h3.half { margin: 6px 0 0; font: 700 1rem var(--display); }
table.map td.sec.m { background: color-mix(in srgb, var(--lead) 22%, transparent); }
table.map td.sec.p { background: color-mix(in srgb, var(--muted) 14%, transparent); }
table.map td.fr { background: color-mix(in srgb, var(--muted) 12%, transparent); }
table.map b.r { color: var(--red); } table.map b.k { color: var(--ink); text-decoration: underline; }
'''
sec=f'''
  <section aria-label="All layers page by page">
    <h2>All layers, page by page <small>T286–T295</small></h2>
    <p class="lede">One column per page image. Swipe sideways inside each strip; the row names stay put. Red marks are printed in red. Ornaments: 13 = 13-dot grid, 10 = 10-dot grid, underlined = the one black grid. ● = red digits. Section row: P = plain, M = marked; a dark left edge marks a section's first page. Half A is img 17–44, half B img 45–72; the split falls inside section 6. Img 73 (AN END) and 74 (PARABLE) are solved and read as s10 marked and s11 plain in LP2's grammar (T302), so the section order runs P M M M P P M M P | M P. A red 10-dot grid stands before a list and before a data block in both books (LP1 img 10-12 and 73; LP2 img 53/55 and 66; T301).</p>
    {half(17,44,'Half A · img 17–44')}
    {half(45,74,'Half B · img 45–72, then the solved end pages 73–74')}
    <p class="foot"><sup>*</sup> Img 24: the red line at the page bottom has two readings; B is favoured (T299 L1). B (T292): a closing line of section 2, like solved img 4's “AN INSTRUCTION. COMMAND YOUR OWN SELF.” A (T286): section 3's title, carried on the page before. Img 70 ends with a red closing sentence of section 8.</p>
  </section>
'''
open('strips_section.html','w').write(sec); open('strips_css.txt','w').write(css)
