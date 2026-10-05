"""The one LP2 loader. Everything comes from atomic/ (read-only).

Words come from word_gid, never from splitting text at line ends (the wrapped-word bug).
Arrays are aligned to the unsolved LP2 stream, in reading order (rune_gid).
"""
import csv, json, functools
import numpy as np

ROOT = '/mnt/project-files/'


@functools.lru_cache(None)
def _rows():
    rows = [r for r in csv.DictReader(open(ROOT + 'atomic/runes.csv', encoding='utf-8'))
            if r['kind'] == 'rune' and r['part'] == 'LP2' and r['solved'] != 'True']
    rows.sort(key=lambda r: int(r['rune_gid']))
    return rows


def _ids(key):
    out, m = [], {}
    for r in _rows():
        out.append(m.setdefault(r[key], len(m)))
    return np.array(out, dtype=np.int64)


class LP2:
    """Unsolved LP2 stream. Attributes: c (values 0-28), n, word, line, page, segment, clause (ids from 0),
    page_no (LP2 page number = book page - 15), red (bool), dropcap (bool), pos_in_word, word_lens (in order)."""

    def __init__(self):
        R = _rows()
        self.rows = R
        self.c = np.array([int(r['value']) for r in R], dtype=np.int64)
        self.n = len(self.c)
        self.word, self.line, self.page = _ids('word_gid'), _ids('line_gid'), _ids('page')
        self.segment, self.clause = _ids('segment'), _ids('clause_gid')
        self.page_no = np.array([int(r['page']) - 15 for r in R])
        self.red = np.array([float(r['red'] or 0) > 0.5 for r in R])
        self.dropcap = np.array([r['dropcap'] == 'True' for r in R])
        self.word_lens = np.bincount(self.word)
        self.word_start = np.r_[0, np.cumsum(self.word_lens)[:-1]]
        self.pos_in_word = np.arange(self.n) - self.word_start[self.word]

    def starts(self, unit):
        """Boolean mask of the first rune of each unit: word, line, page, segment, clause, red_heading."""
        if unit == 'red_heading':
            s = self.red.copy(); s[1:] &= ~self.red[:-1]; return s
        u = getattr(self, unit)
        s = np.zeros(self.n, dtype=bool); s[0] = True; s[1:] = u[1:] != u[:-1]
        return s

    def start_positions(self, units=('page', 'segment', 'red_heading')):
        """The standard set of stream starts used by key sweeps (T92/T120 convention)."""
        m = np.zeros(self.n, dtype=bool)
        for u in units:
            m |= self.starts(u)
        return [int(i) for i in np.nonzero(m)[0]]

    def doubles(self, c=None):
        c = self.c if c is None else np.asarray(c)
        return int((c[1:] == c[:-1]).sum())


@functools.lru_cache(None)
def lp2():
    return LP2()


@functools.lru_cache(None)
def word_lengths_csv():
    """Unsolved LP2 word lengths from words.csv (cross-check of the rune loader)."""
    out = []
    for r in csv.DictReader(open(ROOT + 'atomic/words.csv', encoding='utf-8')):
        if int(r['page_start']) >= 15 and r['solved'] != 'True':
            out.append((int(r['word_gid']), int(r['length'])))
    return [L for _, L in sorted(out)]


@functools.lru_cache(None)
def solved():
    """All solved runes of the book (LP1 and the solved LP2 pages): arrays c, p, key (= (c - p) mod 29), page."""
    R = [r for r in csv.DictReader(open(ROOT + 'atomic/runes.csv', encoding='utf-8'))
         if r['kind'] == 'rune' and r['solved'] == 'True' and r['plain_value'] not in ('', None)]
    R.sort(key=lambda r: int(r['rune_gid']))
    a = lambda k: np.array([int(r[k]) for r in R])
    return dict(c=a('value'), p=a('plain_value'), key=a('key_diff'), page=a('page'))


@functools.lru_cache(None)
def red_spans():
    return json.load(open(ROOT + 'atomic/derived/lp2_red_spans.json'))
