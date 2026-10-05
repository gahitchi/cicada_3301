import sys,datetime
def fac(m):
    if m<2: return str(m)
    r=[];p=2;o=m
    while p*p<=m:
        while m%p==0: r.append(p); m//=p
        p+=1
    if m>1: r.append(m)
    return 'PRIME' if len(r)==1 else '*'.join(map(str,r))
def nthprime_index(p):
    # index of prime p (0-based) if prime, by sieve up to 2e6 only
    return None
import math
def isprime(n): return n>1 and fac(n)=='PRIME'
def pi(n):
    s=bytearray([1])*(n+1); s[0:2]=b'\0\0'
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return sum(s)
items={
 'ISO bytes':136398848,'ISO sectors':66601,'pad sectors after last file':150,
 '761.MP3 size':4010732,'560.13 size':118818811,'560.17 size':1183811,'_560.00 size':3992970,'3301.IMG size':5494774,'VMLINUZ size':2491968,
 'ISOLINUX.BIN size':14336,'ISOLINUX.CFG size':214,'ISOLINUX.TXT size':12,'SPLASH.RLE size':14120,
 '761 lba':37,'560.13 lba':1996,'560.17 lba':60013,'_560.00 lba':60592,'3301.IMG lba':62542,'VMLINUZ lba':65225,
 '761 sectors':1959,'560.13 sectors':58017,'560.17 sectors':579,'_560.00 sectors':1950,'3301.IMG sectors':2683,'VMLINUZ sectors':1217,
 'sum of 4 data sizes':4010732+118818811+1183811+3992970,'sum 560 sizes':118818811+1183811+3992970,
 '560.13 slack bytes':58017*2048-118818811,'560.17 slack':579*2048-1183811,'_560.00 slack':1950*2048-3992970,'761 slack':1959*2048-4010732,
 'numbers in names':560,'13':13,'17':17,'761':761,'3301':3301,
}
for k,v in items.items():
    print(f'{k}: {v} = {fac(v)}  mod29={v%29} mod3301={v%3301} mod1033={v%1033}')
for k,v in (('560.13',118818811),('560.17',1183811),('66601 sectors',66601)):
    if isprime(v) and v<2_000_000: print(k,'is prime number #',pi(v))
print('pi(118818811) computed:', pi(118818811))
print('1183811 reversed', str(1183811)[::-1], '118818811 reversed',str(118818811)[::-1])
