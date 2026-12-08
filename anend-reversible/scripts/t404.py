"""T404: AN END 512-bit value read as a REVERSIBLE transform of a pointer/text.
Decoders use only Cicada-published material. Each decoder family has a planted control.
Score = printable bytes and English dictionary coverage; AN END ranked vs 2,000 random 64-byte values.
"""
import os, sys, json, base64, re, random, hashlib, csv, glob
random.seed(3301)
H = bytes.fromhex("36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4")
CO = "/tmp/co"; PF = "/mnt/project-files"
OUT = {}

# ---------- dictionary (English UD treebank + LP1 plaintext) ----------
from collections import Counter
cnt = Counter()
for l in open(f"{PF}/assumption-audit/corpus/en_ewt-ud-test.conllu", encoding="utf8"):
    p = l.split("\t")
    if len(p) > 2 and p[1].isalpha(): cnt[p[1].lower()] += 1
lp1 = json.load(open(f"{PF}/decoded-pages-inventory/lines_by_image.json"))
lp1txt = " ".join(x["plain"] for k in sorted(lp1, key=int) for x in lp1[k])
for w in re.findall(r"[A-Z]+", lp1txt): cnt[w.lower()] += 3
WORDS = {w for w, c in cnt.items() if c >= 3 and 4 <= len(w) <= 12}
WORDS |= {"onion", "http", "html", "page", "deep", "liber", "primus", "cicada", "www"}
BYLEN = {L: {w for w in WORDS if len(w) == L} for L in range(4, 13)}

def coverage(s):
    s = re.sub(r"[^a-z]", "", s.lower())
    if not s: return 0.0
    cov = [0] * len(s)
    for L, ws in BYLEN.items():
        for i in range(len(s) - L + 1):
            if s[i:i + L] in ws:
                for j in range(i, i + L): cov[j] = 1
    return sum(cov) / len(s)

def printable(b):
    return sum(1 for c in b if 32 <= c < 127 or c in (9, 10, 13)) / max(1, len(b))

def score_bytes(b):  # printable fraction + coverage of the printable letters
    txt = "".join(chr(c) for c in b if 32 <= c < 127)
    return printable(b) + coverage(txt)

def score_text(s): return coverage(s)

# ---------- Gematria Primus ----------
GP = ["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]
def to_digits(n, base):
    d = []
    while n: n, r = divmod(n, base); d.append(r)
    return d[::-1]
def from_digits(d, base):
    n = 0
    for x in d: n = n * base + x
    return n
def gp_str(d): return "".join(GP[x] for x in d)

# ---------- RSA material ----------
n12 = int("10412790658919985359827898739594318956404425106955675643739226952372682423852959081739834390370374475764863415203423499357108713631")
p12 = 99554414790940424414351515490472769096534141749790794321708050837
q12 = 104593961812606247801193807142122161186583731774511103180935025763
p14 = 97513779050322159297664671238670850085661086043266591739338007321
q14 = 77506098606928780021829964781695212837195959082370473820509360759
n14 = p14 * q14
assert n12 == p12 * q12
E = 65537
d12 = pow(E, -1, (p12 - 1) * (q12 - 1)); d14 = pow(E, -1, (p14 - 1) * (q14 - 1))
import subprocess
os.environ["GNUPGHOME"] = "/tmp/gpgh"
pk = subprocess.run(["gpg", "--with-key-data", "--list-keys"], capture_output=True, text=True).stdout
mods = [l.split(":")[3] for l in pk.splitlines() if l.startswith("pkd:0:4096")]
nPGP, nPGPsub = int(mods[0], 16), int(mods[1], 16)
FPR = bytes.fromhex("6D854CD7933322A601C3286D181F01E57A35090F")

# ---------- PGP signature integers from every held .asc ----------
def armor_blocks(t, kind):
    out = []
    for m in re.finditer(r"-----BEGIN PGP %s-----\n(.*?)-----END PGP %s-----" % (kind, kind), t, re.S):
        body = m.group(1).split("\n\n", 1)[-1]
        body = "\n".join(l for l in body.splitlines() if l and not l.startswith("="))
        try: out.append(base64.b64decode(body))
        except Exception: pass
    return out
def sig_ints(pkt):
    res = []; i = 0
    while i < len(pkt):
        h = pkt[i]; i += 1
        if h & 0x40:
            tag = h & 0x3f; l = pkt[i]; i += 1
            if l >= 192 and l < 224: l = ((l - 192) << 8) + pkt[i] + 192; i += 1
            elif l == 255: l = int.from_bytes(pkt[i:i + 4], "big"); i += 4
        else:
            tag = (h >> 2) & 0xf; lt = h & 3; L = [1, 2, 4][lt] if lt < 3 else 0
            l = int.from_bytes(pkt[i:i + L], "big"); i += L
        body = pkt[i:i + l]; i += l
        if tag == 2 and body[0] == 4:
            hl = int.from_bytes(body[4:6], "big"); j = 6 + hl
            ul = int.from_bytes(body[j:j + 2], "big"); j += 2 + ul + 2
            bits = int.from_bytes(body[j:j + 2], "big"); j += 2
            res.append(body[j:j + (bits + 7) // 8])
    return res
SIGS = {}
for f in sorted(glob.glob(f"{CO}/**/*.asc", recursive=True)) + [f"{PF}/last-page-and-message/beware-false-paths_2017-04-04.asc"]:
    t = open(f, errors="ignore").read()
    for blk in armor_blocks(t, "SIGNATURE") + armor_blocks(t, "MESSAGE"):
        for s in sig_ints(blk):
            SIGS[os.path.basename(f)] = s
# signature control: s^e mod n must give PKCS#1 00 01 FF.. for genuine Cicada sigs
sig_ok = 0
for k, s in SIGS.items():
    m = pow(int.from_bytes(s, "big"), E, nPGP).to_bytes(512, "big")
    if m[:3] == b"\x00\x01\xff": sig_ok += 1
OUT["pgp_sig_control"] = f"{sig_ok}/{len(SIGS)} held signatures verify to PKCS#1 under the 7A35090F modulus"

# ---------- XOR materials (published) ----------
def rd(p): return open(p, "rb").read()
tw = []
for r in csv.DictReader(open(f"{PF}/cicada-official/twitter_1231507051321_all_992_tweets.csv")):
    m = re.match(r"[0-9a-f]{7}: ([0-9a-f]+)", r["text"])
    if m: tw.append(bytes.fromhex(m.group(1)))
TW = b"".join(tw)
MAT = {
    "LP1_plaintext": lp1txt.encode(),
    "LP1_plaintext_nospace": re.sub(r"[^A-Z]", "", lp1txt).encode(),
    "3301_ascii": b"3301" * 16, "1033_ascii": b"1033" * 16,
    "3301_int": (3301).to_bytes(2, "big") * 32, "1033_int": (1033).to_bytes(2, "big") * 32,
    "845145127_ascii": b"845145127" * 8, "845145127_int": (845145127).to_bytes(4, "big") * 16,
    "1231507051321_ascii": b"1231507051321" * 5,
    "gematria.jpg": rd(f"{CO}/2013/neuroretransmit/2013/003-twitter/gematria.jpg"),
    "b64.txt_raw": rd(f"{CO}/2013/neuroretransmit/2013/003-twitter/b64.txt"),
    "twitter_hex_data": TW,
    "560.13_head": rd(f"{CO}/2013/neuroretransmit/2013/003-twitter/560.13^b64.txt.bin"),
    "PGP_fingerprint": FPR * 4, "PGP_keyid": FPR[-8:] * 8,
    "PGP_mod_primary": nPGP.to_bytes(512, "big"), "PGP_mod_sub": nPGPsub.to_bytes(512, "big"),
    "PS_n12": n12.to_bytes(54, "big"), "PS_p12": p12.to_bytes(27, "big") + q12.to_bytes(27, "big"),
    "onion_n14": n14.to_bytes(54, "big"),
    "uid_text": b"Cicada 3301 (845145127)" * 3,
}
try: MAT["b64.txt_decoded"] = base64.b64decode(MAT["b64.txt_raw"], validate=False)
except Exception: pass
for k, s in SIGS.items(): MAT["sig_" + k] = s

def xor(a, b): return bytes(x ^ y for x, y in zip(a, b))
def views(m):  # fixed alignments only: start, end, reversed start; repeated to 64 if short
    if len(m) < 64: m = (m * (64 // len(m) + 1))
    return {"start": m[:64], "end": m[-64:], "rev": m[::-1][:64]}

# ---------- decoder family ----------
def bitrev(b): return bytes(int(f"{c:08b}"[::-1], 2) for c in b)
def b2i(b): return int.from_bytes(b, "big")
def decoders(h):
    """yield (name, kind, output) for a 64-byte input"""
    yield "raw", "b", h
    yield "raw_rev", "b", h[::-1]
    yield "nibswap", "b", bytes(((c & 15) << 4) | (c >> 4) for c in h)
    yield "bitrev", "b", bitrev(h)
    yield "complement", "b", bytes(255 - c for c in h)
    yield "hexstr_as_text", "t", h.hex()
    n = b2i(h)
    for nm, x in (("BE", n), ("LE", int.from_bytes(h, "little"))):
        d = to_digits(x, 29)
        yield f"base29_GP_{nm}", "t", gp_str(d)
        yield f"base29_GP_{nm}_rev", "t", gp_str(d[::-1])
        yield f"base29_GPrev_{nm}", "t", gp_str([28 - v for v in d])  # Atbash, LP1 habit
        yield f"base26_{nm}", "t", "".join(chr(65 + v) for v in to_digits(x, 26))
        yield f"base36_{nm}", "t", "".join("0123456789abcdefghijklmnopqrstuvwxyz"[v] for v in to_digits(x, 36))
        yield f"base60_{nm}", "t", "".join(chr(65 + v % 26) for v in to_digits(x, 60))
    yield "bytes_mod29_GP", "t", gp_str([c % 29 for c in h])
    yield "nibbles_GP", "t", gp_str([c for b in h for c in (b >> 4, b & 15)])
    yield "base32", "t", base64.b32encode(h).decode()
    yield "base64", "t", base64.b64encode(h).decode()
    for k, m in MAT.items():
        for v, mm in views(m).items():
            yield f"xor_{k}_{v}", "b", xor(h, mm)
    # RSA: whole value mod n, and 32-byte halves (each < n), private and public op
    for nm, N, D in (("PS2012", n12, d12), ("onion2014", n14, d14)):
        for op, ex in (("dec", D), ("enc", E)):
            yield f"rsa_{nm}_{op}_whole_modn", "b", pow(n % N, ex, N).to_bytes(54, "big")
            yield f"rsa_{nm}_{op}_halves", "b", b"".join(pow(b2i(c), ex, N).to_bytes(54, "big") for c in (h[:32], h[32:]))
    for nm, N in (("PGPprimary", nPGP), ("PGPsub", nPGPsub)):
        yield f"rsa_{nm}_pub", "b", pow(n, E, N).to_bytes(512, "big")

def score(kind, o):
    if kind == "b":
        return score_bytes(o.lstrip(b"\x00"))
    return score_text(o)

def run(h):
    return {nm: score(k, o) for nm, k, o in decoders(h)}

real = run(H)
NULLN = int(os.environ.get("NULLN","2000"))
nulls = [run(os.urandom(64)) for _ in range(NULLN)]
names = list(real)
res = {}
for nm in names:
    ns = sorted(x[nm] for x in nulls)
    ge = sum(1 for x in ns if x >= real[nm])
    res[nm] = (real[nm], ns[-1], ge)
# family-wise: how many decoders would a random value top at this rank by chance -> best real per decoder rank
best = sorted(res.items(), key=lambda kv: kv[1][2])[:12]
OUT["n_decoders"] = len(names)
OUT["best12"] = [(k, round(v[0], 3), round(v[1], 3), v[2]) for k, v in best]
OUT["anend_above_null_max"] = [k for k, v in res.items() if v[0] > v[1]]
# family null: for each null value, its own minimum 'ge' over decoders (leave-one-out approx using the other nulls)
fam = []
for i in range(min(200,NULLN)):
    x = nulls[i]
    mn = min(sum(1 for y in nulls if y[nm] >= x[nm]) for nm in names)
    fam.append(mn)
OUT["family_null_min_ge_over_200_randoms"] = sorted(fam)[:10]
OUT["anend_min_ge"] = min(v[2] for v in res.values())

# ---------- planted controls: one per decoder class ----------
PLANT = b"http://3g2upl4pq6kufc4m.onion/an-end/divinity-within/page.html  "[:64]
assert len(PLANT) == 64
ctl = {}
def ctl_rank(h, nm):
    s = run(h)[nm]; return s, sum(1 for x in nulls if x[nm] >= s)
ctl["raw"] = ctl_rank(PLANT, "raw")
ctl["raw_rev"] = ctl_rank(PLANT[::-1], "raw_rev")
ctl["bitrev"] = ctl_rank(bitrev(PLANT), "bitrev")
txt_runes = "WITHINTHEDEEPWEBTHEREEXISTSAPAGEDIVINITYWITHINFINDYOURTRUTHPILGRIMTHEPAGEISAUOIDAMID"
# encode letters as GP indices greedily, then as base-29 int (must fit 512 bits)
def gp_enc(s):
    d = []; i = 0
    while i < len(s):
        for L in (2, 1):
            if s[i:i + L] in GP: d.append(GP.index(s[i:i + L])); i += L; break
        else: i += 1
    return d
dd = gp_enc(txt_runes)
while from_digits(dd, 29).bit_length() > 511: dd = dd[:-1]
xx = from_digits([1] + dd[1:], 29)  # leading non-zero digit
ctl["base29_GP_BE"] = ctl_rank(xx.to_bytes(64, "big"), "base29_GP_BE")
ctl["xor_LP1_plaintext_start"] = ctl_rank(xor(PLANT, views(MAT["LP1_plaintext"])["start"]), "xor_LP1_plaintext_start")
ctl["xor_gematria.jpg_end"] = ctl_rank(xor(PLANT, views(MAT["gematria.jpg"])["end"]), "xor_gematria.jpg_end")
k0 = list(SIGS)[0]
ctl["xor_sig"] = ctl_rank(xor(PLANT, views(MAT["sig_" + k0])["start"]), f"xor_sig_{k0}_start")
halves = [pow(b2i(PLANT[:32]), E, n12), pow(b2i(PLANT[32:]), E, n12)]
# planted: halves encrypted, then packed as the hash would be -> can't fit 2x54 bytes in 64; test op on each half directly
c1 = pow(b2i(PLANT[:32]), E, n12)
dec = pow(c1, d12, n12).to_bytes(54, "big")
ctl["rsa_PS2012_roundtrip_half"] = (score_bytes(dec.lstrip(b"\0")), "recovers" if dec.lstrip(b"\0") == PLANT[:32] else "FAILS")
_t = ("THEPAGEISWITHINTHEDEEPWEBFINDTHEDIVINITYWITHINANDEMERGETHEPAGEISWITHINTHEDEEPWEBFINDTHEDIVINITYWITHINAND"[:102] + "AA")[:103] + "="
ctl["base32_plant"] = ctl_rank(base64.b32decode(_t), "base32")
OUT["controls"] = {k: (round(v[0], 3), v[1]) for k, v in ctl.items()}

# ---------- structure inside the 64 bytes ----------
def is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
import math
def struct(h):
    n = b2i(h)
    return {
        "int_prime": is_prime(n), "int_LE_prime": is_prime(int.from_bytes(h, "little")),
        "halves_prime": sum(is_prime(b2i(c)) for c in (h[:32], h[32:])),
        "u32_prime": sum(is_prime(b2i(h[i:i + 4])) for i in range(0, 64, 4)),
        "u16_prime": sum(is_prime(b2i(h[i:i + 2])) for i in range(0, 64, 2)),
        "distinct_bytes": len(set(h)),
        "repeated_2grams": 63 - len({h[i:i + 2] for i in range(63)}),
        "repeated_hexdigit_runs>=3": len(re.findall(r"(.)\1\1", h.hex())),
        "gcd_n12": math.gcd(n, n12), "gcd_n14": math.gcd(n, n14), "gcd_pgp": math.gcd(n, nPGP), "gcd_pgpsub": math.gcd(n, nPGPsub),
        "mod3301": n % 3301, "mod1033": n % 1033, "mod845145127": n % 845145127, "mod761": n % 761,
        "decimal_has_3301": "3301" in str(n), "decimal_has_1033": "1033" in str(n),
        "fpr_common_3byte": len({FPR[i:i + 3] for i in range(18)} & {h[i:i + 3] for i in range(62)}),
    }
S = struct(H)
SN = [struct(os.urandom(64)) for _ in range(2000)]
st = {}
for k, v in S.items():
    if isinstance(v, bool):
        st[k] = (v, sum(1 for x in SN if x[k]))
    elif k.startswith("gcd"):
        st[k] = v
    elif k.startswith("mod"):
        st[k] = v
    else:
        vals = [x[k] for x in SN]
        st[k] = (v, f"null min {min(vals)} median {sorted(vals)[1000]} max {max(vals)}; >= real {sum(1 for x in vals if x >= v)}/2000")
OUT["structure"] = st
OUT["note_onion_v2"] = "any 10 bytes base32 to a valid-looking v2 address; the reading cannot be told from chance without the address"
print(json.dumps(OUT, indent=1, default=str))
