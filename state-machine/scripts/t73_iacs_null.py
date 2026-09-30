"""T73: IACS -> WRONG on the canonical corpus, key null (reproduces v7 addendum B) plus the offset-15 word alone."""
import itertools, json
from smlib import *
D=dictionary(minrunes=4); DS=set(D)
w4=IACS_BODY[3]
any4=0; at15=0
for key in itertools.product(range(29),repeat=3):
    outs=[op(key,w) for w in IACS_BODY]
    any4+=any(t in DS for t in outs); at15+= op(key,w4) in DS
N=29**3; res=dict(keys=N,share_keys_any_dict_word_ge4runes=any4/N,share_keys_dict_word_at_offset15=at15/N,
  IACS_offset15=lat(op((27,5,15),w4)))
print(res); json.dump(res,open('../results/t73_iacs_null.json','w'))
