"""Gematria Primus: rune index <-> Latin <-> prime, and the two spellings of English."""
import re

LAT = ["F", "U", "TH", "O", "R", "C", "G", "W", "H", "N", "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
       "L", "NG", "OE", "D", "A", "AE", "Y", "IA", "EA"]
PRIME = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109]
RUNES = "ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ"
L2I = {l: i for i, l in enumerate(LAT)}
R2I = {r: i for i, r in enumerate(RUNES)}
DIGRAPHS = ['TH', 'EO', 'NG', 'OE', 'AE', 'IA', 'IO', 'EA']
M = 29


def _clean(word):
    return re.sub('[^A-Z]', '', word.upper().replace('K', 'C').replace('Q', 'C').replace('V', 'U').replace('Z', 'S'))


def letters(word):
    """Letter-level spelling (what LP2's word lengths fit, constraint C8): one rune per letter."""
    return [L2I[ch] for ch in _clean(word) if ch in L2I]


def book(word):
    """LP1 book spelling: TH EO NG OE AE IA/IO EA as one rune."""
    t, out, i = _clean(word), [], 0
    while i < len(t):
        m = [d for d in DIGRAPHS if t.startswith(d, i)]
        if m:
            out.append(L2I['IA' if m[0] == 'IO' else m[0]]); i += 2; continue
        if t[i] in L2I:
            out.append(L2I[t[i]])
        i += 1
    return out


SPELL = {'letters': letters, 'book': book}


def lat(v):
    return ''.join(LAT[x] if len(LAT[x]) == 1 else '(' + LAT[x] + ')' for x in v)
