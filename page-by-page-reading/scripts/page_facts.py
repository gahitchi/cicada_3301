import csv,collections,json
A='atomic/'
R=lambda f:list(csv.DictReader(open(A+f)))
ch=R('chars.csv');W=R('words.csv');L=R('lines.csv');M=R('marks.csv');Ru=R('runes.csv')
img=lambda p:1 if p==0 else p+2
for p in range(0,73):
    n=img(p)
    ws=[w for w in W if int(w['page_start'])==p]
    ln=[l for l in L if int(l['page'])==p]
    ld=[len([r for r in Ru if int(r['page'])==p and r['line']==l['line']]) for l in ln]
    lens=[int(w['length']) for w in ws]
    if not lens: print(n,'no words');continue
    cr=[w for w in W if int(w['page_start'])<p==int(w['page_end'])]
    cnt=collections.Counter(w['runes'] for w in ws if int(w['length'])>=3)
    rep=[(k,v) for k,v in cnt.items() if v>1]
    mk=collections.Counter()
    for m in M:
        if int(m['img'])==n: mk[m['kind']+(m['n'] if m['kind']=='grid' else '')]+=1
    txt=''.join(c['ch'] for c in ch if int(c['page'])==p)
    f=[c for c in ch if int(c['page'])==p]
    mx=max(ws,key=lambda w:int(w['length']))
    dbl=sum(1 for a,b in zip(*(lambda r:(r,r[1:]))([r for r in Ru if int(r['page'])==p])) if a['value']==b['value'])
    ys=[l['y'] for l in ln]
    print(f"img{n} r{sum(ld)} w{len(ws)} L{len(ln)} y0={ys[0]} perline={ld} one={lens.count(1)} max={mx['length']}:{mx['latin']}(l{mx['line_start']}) carry_in={len(cr)} dbl={dbl} rep={rep} stops={mk['clause_mark']} marks={ {k:v for k,v in mk.items() if k not in('word_dot','clause_mark')} }")
# whole LP2 repeats of words
