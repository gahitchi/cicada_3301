"""Shared structural frame of LP1/LP2 from atomic/chars.csv (read-only).
For each page (img): does the page end on a sentence end? Paragraph-end events, sentence counts."""
import csv
C=list(csv.DictReader(open('/mnt/project-files/atomic/chars.csv')))
def page_ends():
    res={}; last=None; cur=None
    for r in C:
        k=r['kind']
        if k=='page_end':
            res[int(r['img'])]=last in('clause_sep','paragraph_end','segment_end'); last=None
        elif k in('rune','clause_sep','paragraph_end','segment_end','word_sep','digit','latin'):
            last=k
    return res
if __name__=='__main__':
    pe=page_ends()
    lp2=[i for i in pe if i>=17]
    print('LP2 pages',len(lp2),'ending on sentence end',[i for i in lp2 if pe[i]])
    lp1=[i for i in pe if i<17]
    print('LP1 pages',len(lp1),'ending on sentence end',[i for i in lp1 if pe[i]])
