# T384 Cicada audio files vs LP2 structural counts (2 Dec 2026)

Run length: about 15 min of a 30 min cap. Byte-exact files from cicada-official/archives (2012, 2013, 2014 .tar) via tools/extract.sh into scratch, 0 sha256 mismatches.

## Own measurement
| File | Facts |
|---|---|
| 761.mp3 (2013, CicadaOS disc) | "The Instar Emergence", artist 3301. TXXX tag "Parable 1,595,277,641" + parable text. 44,100 Hz stereo, 192 kbps, LAME 3.98r, 6,395 frames, 7,365,632 samples/ch, 167.02 s, 4,010,732 bytes, ID3 196 B, LAME delay 576 / pad 1,984. Strongest tone 59.2 Hz; steady 15,645.9 Hz tone (prominence 40 dB, also the band edge). Pitch classes A#, E, F. Tempo estimate ~129 BPM (rough). |
| Interconnectedness (2014 stage 7 index.mp3) | 44,100 Hz, 192 kbps, 10,610 frames, 12,222,720 samples/ch, 277.16 s, 6,651,873 bytes. Standard A = 440 Hz tuning; peaks 73.3 (D2), 110 (A2), 146.7 (D3), 440 Hz; pitch classes D, A, C, F (D minor-like). Tempo ~130-136 BPM (rough). No tone above 18 kHz other than MP3 coder artefacts. |
| 03.mp3 / c.mp3 (2014 fifth onion) | 24,000 Hz, 24 kbps, 129 frames, 74,304 samples/ch, 3.096 s, 9,288 bytes. Peaks 788 and 888 Hz. |
| song.mid (2012) | 96 ticks/quarter, 120 BPM, 3 tracks, 1,272 notes, 15 pitches, end ticks 81,912 / 93,936, 10,889 bytes. Text "Cicada at Fri Jan 20 03:57:39 2012". |
| 0.ogg, answering_machine mp3 (2012 phone) | Recordings made by solvers, not Cicada bytes (as found 4 Oct). Left out. |

41 integers taken (names, tags, sizes, frames, samples, seconds, ms, rates, Hz peaks, MIDI fields; list and factorisations in scripts/cmp.py output).

## Comparison
Targets: 729, 1145, 1729, 1903, 1021, 1433, 1680, 3008, 308, 12956, 2896, 168, 604, 16, 12, 541, 19.
- Exact equal: 0. Neighbour baseline (whole target set shifted by -50..+50, 100 sets): median 0, max 2, 100 of 100 sets reach 0.
- Audio integer divisible by a target >= 100: 0. Neighbours median 1, max 5.
- Targets 12, 16, 19 not scored: powers of 2 and 3 fill MP3/MIDI fields, so they divide almost anything.

## Others' numbers (community, not re-checked)
- 761 is prime; 1,595,277,641 = 1031 x 1229 x 1259 (factorisation re-done here: true). 1031 is not an LP2 count (s5 = 1,021).
- 15,646 Hz tone in 761.mp3 found by this project on 4 Oct (R13): follows music level, cause open.

## Inference
- No Hz value, duration, frame or sample count of Cicada's audio equals or divides an LP2 structural count beyond what neighbouring numbers do. The "audio as dry run of LP" idea gets no support from raw numbers.
- Assumption: the numbers that matter are the file-level ones listed; a hidden pitch sequence (melody as data) is not covered, except the 2012 MIDI, already decoded (8 pitches x 4 durations = A-Z).
- Interconnectedness is ordinary 12-tone music at A = 440; the 12 there is the octave, nothing links it to step 12 in LP2 words.
