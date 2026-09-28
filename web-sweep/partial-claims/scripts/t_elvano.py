"""C-025 (u/elvano124 via pastawithsaucehi): (byte % 29 * 7) % 29 on the p56 hash, claimed to read 'TWENTY FOUR MONTHS WAS HERE ...'."""
import pclib, itertools, random
H = ("36367763ab73783c7af284446c" "59466b4cd653239a311cb7116" "d4618dee09a8425893dc7500b"
     "464fdaf1672d7bef5e891c6e227" "4568926a49fb4f45132c2a8b4")
B = [int(H[i:i+2], 16) for i in range(0, len(H), 2)]
ALPH = ['F','U','TH','O','R','C','G','W','H','N','I','J','EO','P','X','S','T','B','E','M','L','NG','D','O','A','AE','Y','IA','EA']  # the script's own (mis-ordered) table
out = [ALPH[(b % 29 * 7) % 29] for b in B]
print(len(B), 'bytes ->', len(out), 'symbols')
print(''.join(out))
claim = "TWENTYFOURMONTHSWASHEREEUROPEEXCEPTENGLANDOLDAFRICAANDOLDENGLAND"
print('claimed text letters (first fragment only):', len(claim))
# multiset test: can the claimed first fragment be an anagram (columnar transposition) of the output?
from collections import Counter
o = Counter(''.join(out)); c = Counter(claim)
print('letters needed but missing from output:', {k: c[k]-o.get(k,0) for k in c if c[k] > o.get(k,0)})
