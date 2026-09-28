"""Re-checks every number the puzzle comparison relies on. Output: results/checks.txt"""
import sympy as s
from gp import gp, isprime
out=[]
def P(*a): out.append(' '.join(str(x) for x in a))
P('## Gematria Primus sums (ING/NG = one rune, V=U, K=C)')
for t in ["Patience is a virtue","The Instar Emergence","Interconnectedness",
          "Like the instar tunneling to the surface","We must shed our own circumferences","Find the divinity within and emerge",
          "BELIEVE NOTHING FROM THIS BOOK","EXCEPT WHAT YOU KNOW TO BE TRUE","TEST THE KNOWLEDGE","FIND YOUR TRUTH",
          "EXPERIENCE YOUR DEATH","DO NOT EDIT OR CHANGE THIS BOOK","OR THE MESSAGE CONTAINED WITHIN",
          "EITHER THE WORDS OR THEIR NUMBERS","FOR ALL IS SACRED",
          "Hello. The path lies empty; epiphany seeks the devoted. Liber Primus is the way.",
          "Its words are the map, their meaning is the road, and their numbers are the direction.",
          "Seek and you will be found. Good luck. Beware false paths. Verify OpenPGP 7A35090F.",
          "Beware false paths. Always verify PGP signature from 7A35090F."]:
    n=gp(t); P(f"{n:6d} prime={isprime(n)} idx={s.primepi(n) if isprime(n) else '-'}  {t}")
P('1259*1031*1229 =',1259*1031*1229,'(Parable number 1,595,277,641)')
P('## 1033 square: words stand for their GP sums')
for w,v in [('shadows',341),('aethereal',366),('buffers',199),('void',130),('carnal',320),('obscura',245),('form',91),('mobius',226),('analog',320),('mournful',199),('cabal',341)]:
    P(f"{w:10s} GP={gp(w):4d} square={v} match={gp(w)==v}")
P('## Numbers')
for x in [3301,1033,761,167,845145127,1231507051321,33091839349,1853143003544,1595277641]:
    P(x,'prime' if s.isprime(x) else s.factorint(x))
for a,b in [(509,503),(563,569)]:
    P(f"image {a}x{b}: prime indices {s.primepi(a)},{s.primepi(b)}; consecutive primes={s.nextprime(min(a,b))==max(a,b)}")
n12=int('10412790658919985359827898739594318956404425106955675643739226952372682423852959081739834390370374475764863415203423499357108713631')
p=99554414790940424414351515490472769096534141749790794321708050837;q=104593961812606247801193807142122161186583731774511103180935025763
n14=97513779050322159297664671238670850085661086043266591739338007321*77506098606928780021829964781695212837195959082370473820509360759
P('2012 P.S. number: bits',n12.bit_length(),'= p*q',n12==p*q,'p,q prime',s.isprime(p),s.isprime(q))
P('2014 onion-1 RSA n: bits',n14.bit_length())
P('3301 base 29 =',s.ntheory.digits(3301,29)[1:],' 1033 base 29 =',s.ntheory.digits(1033,29)[1:])
P('3301 octal->decimal: int("3301",8) =',int('3301',8))
open('/mnt/project-files/cicada-puzzles/results/checks.txt','w').write('\n'.join(out)+'\n')
print('\n'.join(out))
