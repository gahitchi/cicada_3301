# Forensics on the exact original files (4 Oct 2026)

Source: byte-exact copies in `cicada-official/archives/*.tar`, extracted to local scratch with
`tools/extract.sh` (471 files, 0 sha256 mismatches). Nothing was read from the store-altered loose copies.
Scripts in `scripts/`, raw outputs in `results/`.

## 1. LP pages: the exact originals vs the copies earlier work used

- All 75 page JPEGs in `external/primary/iddqd/liber-primus__images--full/` equal the exact originals once the
  store's 5,771-byte C2PA segment (APP11) is removed: same headers, quantisation and Huffman tables, scan data
  and trailers (incl. the 05.jpg trailer). **Every DCT-, pixel- or OutGuess-level result (map lane G1-G6, G12)
  stands.** Only tests that hashed or read the *whole file bytes* were affected (T57/T184 page-JPEG hashes,
  T220 image hashes, E1/T18/T201 pads on images). T234 (lab) already re-runs T220 on the exact pages; section 4
  below re-runs the AN END hash check on exact bytes.
- The onion-7 folder in neuroretransmit (`2014/011-seventh-onion/`) is **not** a second original. Its 23 grey
  pages (LP 33-38, 41-42, 45-48, 58-65, 67-69, exactly the single-table greyscale pages) are libjpeg quality-90
  re-saves of the 400 dpi originals: decoding the original and saving at q90 reproduces their pixels exactly
  (23/23). Its 35 colour pages keep the original scan data with a rewritten 72 dpi JFIF header. A solver tool
  produced these; the 400 dpi Ghostscript files (whose LP1 pages carry Cicada's signed OutGuess messages) are
  the released originals.

## 2. Structural sweep of every exact media file (187 JPEG, 14 PNG, 3 MP3, 1 OGG, 1 MIDI, 1 GIF)

Parsed every format to its logical end, listed trailing bytes and metadata segments (`results/structure.json`).
- Trailing data only where already known: the 2012 final.jpg book-code text, the 2014 onion hex dumps
  (concatenated/reversed page JPEGs), the 05.jpg square, solver files (`outt.png`, `testout.jpg`).
- One small oddity: the 2014 copy of Cicada's Twitter avatar is the 2013 PNG plus **781 spaces (0x20)** after
  IEND. Most likely a download/host artefact (an archivist noted it in 2014); 781 = 11 x 71. Logged, not tested.
- Metadata holds nothing unexplained: 761.mp3 ID3 (Parable 1,595,277,641 / The Instar Emergence / 3301),
  Interconnectedness ID3, MIDI text events "Cicada at Fri Jan 20 03:57:39 2012", GIMP/LEAD comments on the
  2014 onion-5 images.

## 3. OutGuess on all 187 exact JPEGs (OutGuess 0.4 built from source, no key)

26 files give a payload; all are known: 24 good Cicada signatures (2012-2016) plus the 2012 book-code text and
the 2014 "For those who have fallen behind" note. All are in the project already. **No unknown carrier**,
including every LP2 page, the 2013 question images, posters and onion files (`results/outguess_sweep.json`).

## 4. AN END hash vs exact bytes

All 556 exact official files (incl. the 2012 subreddit crawl), each as whole bytes, reversed bytes, and for JPEGs
also scan data only, no-APP-segment form, cut at EOI and trailer alone; for text files also stripped/LF/CRLF forms:
2,515 byte strings x SHA-512, SHA3-512, BLAKE2b, Whirlpool (+ Streebog-512 under 4 MB) = 12,541 hashes.
**0 AN END hits; 5/5 planted controls found** (`results/anend_exact.json`). This closes the gap that T57/T184
hashed store-altered image copies.

## 5. Unmapped official material

- **2012 MIDI (song.mid)**: both tracks decoded in full (`results/midi_2012_decoded.txt`). The cipher is a
  plain grid, 8 pitches x 4 durations, A-Z in order, no keyword. Track 1 is the GPG/word-list instruction,
  track 2 is the Blake chorus three times. Nothing left over.
- **2012 phone audio** (`answering_machine_2143909608.mp3`, `0.ogg`): both are solver recordings over a phone
  line (ffmpeg 2012 and libvorbis 2015 encoders, 99% energy in 300-3,400 Hz, only a ~1,040 Hz beep). No Cicada
  bytes, no channel above the phone band.
- **2014 onion 3-7 dumps**: the onion-3 "server-status" page is Cicada's mock-up carrying the page hex. The real
  leaked status of the Linode host (9 Jan 2014) lists only /server-status polls, favicon, `GET /` and one
  `GET /accuracy` (all via Tor, so solvers), plus a solver drawing ASCII art in HEAD requests. No unpublished
  Cicada path.
- **2013 question images**: imgur re-encodes of solver screenshots (no APP segments, no OutGuess), so no Cicada
  bytes. The 19 questions are transcribed in `questions_2013.txt` (Cicada's own wording) for the hash-of-X checker.
- **761.mp3 tone (residue R13)**, re-measured on the exact file: 15,646.15 Hz in mid and side; its 10 ms
  amplitude follows the music level (r = 0.69) and its phase is not coherent, so it is not a separate keyed
  carrier. Not present in Interconnectedness or the phone audio. Cause still unexplained.

## 6. Possible key material for the lab

Nothing new and random-looking turned up. Items the lab may want to run through its checkers:
- `questions_2013.txt`: 19 Cicada sentences (hash-of-X).
- The number 15,646.15 Hz (R13) and the 781-space count, if numbers are wanted.
