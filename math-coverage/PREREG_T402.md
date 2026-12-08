# Pre-registration T402: base-60 block and AN END hex vs number objects (8 Dec 2026, written before any count)
Data (data/, VERIFY.md): base-60 block img 66-68 = 256 values, each two base-60 digits (0-9A-Za-x), all in 0-255. AN END hex img 73 = 128 hex digits = 64 bytes (a hash by AN END's own text: used as the CONTROL, expected null).
Halves: values 1-128 / 129-256.

A. Membership (null: 100,000 sets of uniform random bytes of the same size). Classes (13): primes, Fibonacci, Lucas, triangular, squares, cubes, totient values (n = phi(m) for some m), decimal palindromes, emirps, Mersenne 2^k-1, perfect, floors of zeta-zero heights (111 values <= 255), non-squarefree (mu = 0).
B. Benford (1): chi-square of the decimal first digit against Benford, vs the same uniform-byte null (bounded bytes cannot follow Benford; this measures distance only).
C. Sequence relations (null: 10,000 shuffles of the same values): (1) b[i+2] = b[i+1]+b[i] mod 256, (2) same mod 60 on digits-as-values mod 60, (3) b[i+1] = Collatz(b[i]), (4) b[i+1] = phi(b[i]); (5-13) powers of a primitive root: most frequent ratio b[i+1]/b[i] mod p for p in 257 263 269 271 277 281 283 293 307 (9 variants).
D. Elliptic curve (18): consecutive pairs as points (x, y), pairing from value 1 and from value 2, over p in the same 9 primes: largest number of points on one curve y^2 = x^3 + ax + b mod p. Null: 200 shuffles (cost).
E. 3301 family (1): adjacent pairs read as 16-bit big-endian words equal to 3301, 1033, 761, 1729 or 729.
F. Row sums (1): of the 32 printed rows of 8 values, how many sums are prime (null: uniform bytes).
Variants: 13 + 1 + 13 + 18 + 1 + 1 = 47 on the block, the same 47 on the hex control.
Bar: lead only if the null reaches it in fewer than 1 in 1,000 AND both halves point the same way AND the hex control does not show the same thing. With 47 variants about 0.05 false leads expected at that bar. Run cap 30 minutes.
