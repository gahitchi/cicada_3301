# T406: 2012 P.S. semiprime + 2013 cookies 167/761 as AN END preimages and vs LP2 features. Fixed list.
import hashlib, json, itertools, random, gostcrypto, whirlpool
H='36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4'
n=int("10412790658919985359827898739594318956404425106955675643739226952372682423852959081739834390370374475764863415203423499357108713631")
p=99554414790940424414351515490472769096534141749790794321708050837
q=104593961812606247801193807142122161186583731774511103180935025763
assert n==p*q
c167='6941f707ff39d259ff71657a79cb6b54c184d2f0455810109c1a960860bde0e6'
c761='7bc1e7805ccfa518920f0d94fc4e8f7dbd83287a03b337b89109cd2287befae5'
ps_lines=["1041279065891998535982789873959431895640","442510695567564373922695237268242385295908173","9834390370374475764863415203423499357108713631"]
N={'n':n,'p':p,'q':q,'c167':int(c167,16),'c761':int(c761,16)}
def ib(x): return x.to_bytes((x.bit_length()+7)//8,'big')
base={}
for k,v in N.items():
    base[k+'_dec']=str(v).encode(); base[k+'_hex']=format(v,'x').encode(); base[k+'_HEX']=format(v,'X').encode()
    base[k+'_raw']=ib(v); base[k+'_rawLE']=ib(v)[::-1]
base['ps_text']=("P.S. "+"".join(ps_lines)).encode()
base['ps_lines_bs']=("P.S. "+"\\\n".join(ps_lines)).encode()
base['ps_lines']=("\n".join(ps_lines)).encode()
base['pq_dec']=f"{p}{q}".encode(); base['qp_dec']=f"{q}{p}".encode()
base['pq_raw']=ib(p)+ib(q); base['qp_raw']=ib(q)+ib(p)
base['pxq']=f"{p}*{q}".encode(); base['p_q_comma']=f"{p},{q}".encode()
ck={'c167':c167,'c761':c761}
base['cookie167_str']=f"167={c167}".encode(); base['cookie761_str']=f"761={c761}".encode()
base['cookies_both']=f"167={c167}; 761={c761}".encode(); base['cookies_both;']=f"167={c167};761={c761};".encode()
base['cookies_both_rev']=f"761={c761}; 167={c167}".encode()
base['c167c761_hex']=(c167+c761).encode(); base['c761c167_hex']=(c761+c167).encode()
base['c167c761_raw']=bytes.fromhex(c167+c761); base['c761c167_raw']=bytes.fromhex(c761+c167)
base['c_xor_raw']=bytes(a^b for a,b in zip(bytes.fromhex(c167),bytes.fromhex(c761)))
base['c_xor_hex']=base['c_xor_raw'].hex().encode()
forms={}
for k,v in base.items():
    for suf,s in (('',b''),('_nl',b'\n'),('_crlf',b'\r\n')): forms[k+suf]=v+s
def hashes(b):
    yield 'sha512',hashlib.sha512(b).hexdigest(); yield 'sha3_512',hashlib.sha3_512(b).hexdigest()
    yield 'blake2b',hashlib.blake2b(b).hexdigest(); yield 'whirlpool',whirlpool.new(b).hexdigest()
    yield 'streebog',gostcrypto.gosthash.new('streebog512',data=b).hexdigest()
# control: plant one form's sha3 and one form's streebog as extra targets
ctl_forms=['cookies_both_nl','n_dec']
T={H:'ANEND'}
T[hashlib.sha3_512(forms[ctl_forms[0]]).hexdigest()]='CTRL1'; T[gostcrypto.gosthash.new('streebog512',data=forms[ctl_forms[1]]).hexdigest()]='CTRL2'
hits=[];cnt=0
for k,b in forms.items():
    for a,d in hashes(b):
        cnt+=1
        if d in T: hits.append((T[d],a,k))
        if d[:8]==H[:8]: hits.append(('ANEND_prefix32',a,k))
out={'A_forms':len(forms),'A_hashes':cnt,'A_hits':hits}
# Part B: vs LP2 features (prereg: B1 divisibility by section sizes, B2 section sizes as decimal substrings, B3 value mod 12956 on a doublet position)
sec=[729,1145,1729,1903,1021,1433,1680,3008,308]
D=json.load(open('/mnt/project-files/lab-architecture/tests/T356/doublets.json')); dpos={d['i'] for d in D}
def score(vals):
    b1=sum(v%s==0 for v in vals for s in sec)
    b2=sum(str(s) in str(v) for v in vals for s in sec)
    b3=sum((v%12956) in dpos for v in vals)+sum(((v%12956)+1) in dpos for v in vals)
    return b1,b2,b3
real=score(list(N.values()))
rng=random.Random(3301); R=10000; null=[]
for _ in range(R):
    null.append(score([rng.getrandbits(N[k].bit_length()-1)|(1<<(N[k].bit_length()-1)) for k in N]))
out['B_real']=dict(zip(['div_by_section','section_substr','mod12956_on_doublet'],real))
out['B_reach']={nm:sum(x[i]>=real[i] for x in null) for i,nm in enumerate(['div_by_section','section_substr','mod12956_on_doublet'])}
out['B_null_median']=[sorted(x[i] for x in null)[R//2] for i in range(3)]
out['doublets']=len(dpos)
print(json.dumps(out,indent=1)); json.dump(out,open('/mnt/project-files/brainstorm-five/T406_output.json','w'),indent=1)
