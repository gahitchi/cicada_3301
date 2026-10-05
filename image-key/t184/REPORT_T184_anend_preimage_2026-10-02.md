# T184: is the AN END "page that hashes to ..." inside what we hold? (2026-10-02 02:08 local)
Target: 36367763ab73...32c2a8b4 (AN END plaintext; 5 witnesses agree per Dukotah).
Earlier coverage: our T57 (3,258 page/book renderings x SHA-512/SHA3-512/BLAKE2b), Dukotah (every held blob whole-file, SHA-2/3, BLAKE, BLAKE2, Skein, Whirlpool, Streebog), jens-wedin §59 (12 renderings x 11 algorithms), Leo (692,438 archive candidates SHA-512), community hashcat masks (IPv4, <=5 bytes, phone numbers).
New here: Whirlpool and Streebog-512 (KAT checked) on text renderings; sections and clauses as well as pages; GP index forms; rune and Latin forms with space/no/dash separators, with and without line breaks, both cases; CRLF; solved plaintext per page and whole; translation and sentence files line by line; page JPEG bytes and reversed bytes; every file under external/ and uploads/ (1,239 files) whole.
Result: 24,300 renderings + 1,239 files, 126,456 hashes, 0 AN END hits. Planted controls 13/13 found.
Reading: the page is not any page, section or text of the book in a common form, nor any file we hold. Remaining readings: an object never published or lost (Tor v2), or the LP2 plaintext itself (then the hash is the final verifier of a full decrypt).
Files: t184_anend_preimage.py, t184_result.json, t184.log.
