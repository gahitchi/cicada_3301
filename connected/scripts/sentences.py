"""Sentences of the whole book from atomic/chars.csv: split at clause_sep '.', paragraph_end, segment_end.
Each sentence: img of first rune, img of last rune, n_runes, n_words, plain text (solved) or None."""
import csv
C=list(csv.DictReader(open('/mnt/project-files/atomic/chars.csv')))
def sentences():
    out=[];cur=None;inword=False
    def close():
        nonlocal cur
        if cur and cur['n_runes']: out.append(cur)
        cur=None
    for r in C:
        k=r['kind']
        if k=='rune':
            if cur is None: cur=dict(img0=int(r['img']),img1=int(r['img']),n_runes=0,n_words=0,txt='',solved=r['solved']=='True',red=0,first_gid=int(r['rune_gid']))
            if not inword: cur['n_words']+=1; cur['txt']+=' '; inword=True
            cur['n_runes']+=1; cur['img1']=int(r['img']); cur['txt']+=(r['plain_latin'] or r['latin']); cur['red']+=float(r['red'] or 0)>0.5
        else:
            if k in('word_sep','line_end','page_end','clause_sep','paragraph_end','segment_end'): inword=False
            if k in('clause_sep','paragraph_end','segment_end'): close()
    close(); return out
if __name__=='__main__':
    for s in sentences():
        if s['img0']<17: print(s['img0'],s['img1'],s['n_runes'],s['n_words'],s['red'],s['txt'][:90])
