import csv,collections,math
def load(cond):
    R=sorted([r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if cond(r)],key=lambda r:int(r['rune_gid']))
    return R
def rates(R,val='value'):
    S=[int(r[val]) for r in R]; W=[r['word_gid'] for r in R]; n=len(S); out=[]
    for d in range(1,13):
        ih=ip=xh=xp=0
        for i in range(n-d):
            if W[i]==W[i+d]: ip+=1; ih+=S[i]==S[i+d]
            else: xp+=1; xh+=S[i]==S[i+d]
        out.append((d,ih,ip,round(ih/max(ip,1)*29,2),xh,xp,round(xh/xp*29,2)))
    return out
sets={'LP2 unsolved':load(lambda r:r['solved']!='True' and r['part']=='LP2'),
      'LP2 solved cipher':load(lambda r:r['solved']=='True' and r['part']=='LP2'),
      'LP1 solved cipher':load(lambda r:r['solved']=='True' and r['part']=='LP1')}
for k,R in sets.items():
    print(k,len(R))
    for row in rates(R): print('  lag %d in-word %d/%d x%.2f | cross %d/%d x%.2f'%row)
R=sets['LP1 solved cipher']+sets['LP2 solved cipher']
R=[r for r in R if r['plain_value']!='']
print('solved plaintext')
for row in rates(R,'plain_value'): print('  lag %d in-word %d/%d x%.2f | cross %d/%d x%.2f'%row)
