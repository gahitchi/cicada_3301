"""T405: AN END 64 bytes as ciphertext of a 2014-era symmetric cipher, passphrase from Cicada's own words.
Small list, no brute force. Planted controls. Family-wise null over random 64-byte values."""
import json, re, os, hashlib, random, sys, time
from cryptography.hazmat.primitives.ciphers import Cipher, modes, algorithms
try:
    from cryptography.hazmat.decrepit.ciphers.algorithms import Blowfish, TripleDES
except ImportError:
    Blowfish, TripleDES = algorithms.Blowfish, algorithms.TripleDES
H = bytes.fromhex("36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4")
PF = "/mnt/project-files"
lp = json.load(open(f"{PF}/decoded-pages-inventory/lines_by_image.json"))
text = " ".join(x["plain"] for k in sorted(lp, key=int) for x in lp[k])
sent = [s.strip() for s in re.split(r"[.:]", text) if len(s.strip()) > 3]
base = ["DIVINITY", "CIRCUMFERENCE", "FIRFUMFERENFE", "INSTAR", "PARABLE", "3301", "1033", "845145127",
        "7A35090F", "WELCOME PILGRIM", "WELCOME PILGRIM TO THE GREAT JOURNEY", "AN END", "LIBER PRIMUS",
        "A KOAN", "A WARNING", "WELCOME", "SOME WISDOM", "AN INSTRUCTION", "THE LOSS OF DIVINITY",
        "KNOW THIS", "COMMAND YOUR OWN SELF", "PATIENCE IS A VIRTUE", "INTERCONNECTEDNESS", "CICADA 3301",
        "1231507051321", "761", "1595277641", "6D854CD7933322A601C3286D181F01E57A35090F",
        "THE PRIMES ARE SACRED", "THE TOTIENT FUNCTION IS SACRED", "ALL THINGS SHOULD BE ENCRYPTED",
        "INSTAR EMERGENCE", "THE INSTAR EMERGENCE", "DEEP WEB", "WITHIN THE DEEP WEB THERE EXISTS A PAGE THAT HASHES TO",
        "IT IS THE DUTY OF EUERY PILGRIM TO SEEC OUT THIS PAGE", "IT IS THE DUTY OF EVERY PILGRIM TO SEEK OUT THIS PAGE"]
phr = set()
for p in base + sent:
    p = re.sub(r"\s+", " ", p).strip()
    for v in (p, p.lower(), p.title(), p.replace(" ", ""), p.lower().replace(" ", "")):
        phr.add(v)
phr = sorted(phr)

def evp(pw, klen, ivlen):  # OpenSSL EVP_BytesToKey, MD5, no salt
    d, prev = b"", b""
    while len(d) < klen + ivlen:
        prev = hashlib.md5(prev + pw).digest(); d += prev
    return d[:klen], d[klen:klen + ivlen]
def fit(b, n): return (b * (n // max(1, len(b)) + 1))[:n] if b else b"\0" * n
def kdfs(pw, klen):
    yield "raw0", (pw + b"\0" * klen)[:klen]
    yield "rawrep", fit(pw, klen)
    yield "md5", fit(hashlib.md5(pw).digest(), klen)
    yield "sha1", fit(hashlib.sha1(pw).digest(), klen)
    yield "sha256", fit(hashlib.sha256(pw).digest(), klen)
    yield "evp", evp(pw, klen, 0)[0]
CIPH = [("aes128", algorithms.AES, 16, 16), ("aes256", algorithms.AES, 32, 16),
        ("blowfish", Blowfish, 16, 8), ("3des", TripleDES, 24, 8)]

def decs(ct, pw):
    for cn, alg, kl, bl in CIPH:
        for kn, key in kdfs(pw, kl):
            yield (cn, kn, "ecb"), Cipher(alg(key), modes.ECB()).decryptor().update(ct)
            yield (cn, kn, "cbc0"), Cipher(alg(key), modes.CBC(b"\0" * bl)).decryptor().update(ct)
            yield (cn, kn, "cbcIVfirst"), Cipher(alg(key), modes.CBC(ct[:bl])).decryptor().update(ct[bl:])
            if kn == "evp":
                k2, iv = evp(pw, kl, bl)
                yield (cn, "evp+iv", "cbc"), Cipher(alg(k2), modes.CBC(iv)).decryptor().update(ct)

def pscore(b):  # printable fraction (null-friendly, cheap)
    return sum(1 for c in b if 32 <= c < 127 or c in (9, 10, 13)) / len(b)

def best(ct, keep=3):
    top = []
    for pw in phr:
        for tag, out in decs(ct, pw.encode()):
            s = pscore(out)
            top.append((s, pw, tag, out))
    top.sort(key=lambda x: -x[0])
    return top[:keep], len(top)

t0 = time.time()
real, ncomb = best(H)
t1 = time.time()
# planted controls
from cryptography.hazmat.primitives.ciphers import Cipher as C
PL = b"http://3g2upl4pq6kufc4m.onion/an-end/divinity-within/page.html  "[:64]
ctl = []
pw = b"CIRCUMFERENCE"; k, iv = evp(pw, 32, 16)
ctl.append(("aes256 evp+iv cbc / CIRCUMFERENCE", C(algorithms.AES(k), modes.CBC(iv)).encryptor().update(PL)))
k = hashlib.md5(b"welcome pilgrim").digest()
ctl.append(("blowfish md5 ecb / welcome pilgrim", C(Blowfish(k), modes.ECB()).encryptor().update(PL)))
k = fit(hashlib.sha256(b"3301").digest(), 24)
ctl.append(("3des sha256 cbc0 / 3301", C(TripleDES(k), modes.CBC(b"\0" * 8)).encryptor().update(PL)))
ctlres = []
for nm, ct in ctl:
    b, _ = best(ct, 1)
    ctlres.append((nm, round(b[0][0], 3), b[0][1], "/".join(b[0][2]), b[0][3][:40]))
# family null: best printable over all combos for random 64-byte values
NR = int(os.environ.get("NR", "100"))
random.seed(3301)
nullbest = [best(os.urandom(64), 1)[0][0][0] for _ in range(NR)]
out = {
    "passphrases": len(phr), "combos_per_value": ncomb, "sec_per_value": round(t1 - t0, 1),
    "anend_top3": [(round(s, 3), p, "/".join(t), o.hex()[:64]) for s, p, t, o in real],
    "anend_best_printable": round(real[0][0], 3),
    "random_best_printable": {"min": round(min(nullbest), 3), "median": round(sorted(nullbest)[NR // 2], 3), "max": round(max(nullbest), 3),
                               "n_ge_anend": sum(1 for x in nullbest if x >= real[0][0]), "n": NR},
    "controls": [(a, b, c, d, e.decode(errors="replace")) for a, b, c, d, e in ctlres],
}
print(json.dumps(out, indent=1))
