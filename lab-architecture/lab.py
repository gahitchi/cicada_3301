#!/usr/bin/env python3
"""LP2 lab queries over the test registry and the belief tree.

  python3 lab.py check                      validate records against factors.json
  python3 lab.py audit [--top 40]           method rules (15 Dec): underpowered NULLs, unfrozen positives, uncounted families
  python3 lab.py covered axis=value ...     tests covering a hypothesis (e.g. key_class=prng generator=glibc stream_start=red_headings)
  python3 lab.py odds [--who ours|user] [--mode max|indep]
                                            prior vs remaining belief per key class, testable share
  python3 lab.py gaps --by a,b[,c] [--class prng] [--top 25] [--who ..] [--mode ..]
                                            where the remaining testable belief sits, with the strongest test seen there

Belief model (tree/priors.json): a hypothesis is one plaintext kind x one key class x one value per axis
of that class. Prior = product of marginals. Each null-type record that covers a cell multiplies it by
(1 - power). mode 'max' (default, conservative) uses only the strongest covering test per cell, since most
of our tests share an instrument and its blind spots; 'indep' multiplies all of them.
Coverage is read strictly: a key test covers only the axis values it names (see covers()).
"""
import json, os, sys, itertools, collections, glob

try:
    HERE = os.path.dirname(os.path.abspath(__file__))
except FileNotFoundError:   # the shared folder can drop the cwd for a moment
    HERE = '/mnt/project-files/lab-architecture'
FACT = json.load(open(os.path.join(HERE, 'registry/factors.json')))
PRI = json.load(open(os.path.join(HERE, 'tree/priors.json')))
EXCLUDING = {'NULL', 'CHANCE', 'OVERFIT', 'EXPLAINED', 'PARTIAL', 'FACT'}
TEXT_KINDS = ['english_ordered', 'english_global_shuffle', 'english_local_reorder', 'decoy_breaks', 'non_english']
DEFAULT_PLAIN = {  # which plaintext kinds an instrument can see, when a record does not say
    'english_trigram': ['english_ordered', 'english_global_shuffle', 'english_local_reorder', 'decoy_breaks'],
    'crib_match': ['english_ordered', 'english_global_shuffle', 'english_local_reorder'],
    'word_shape': ['english_ordered'],
    'prime_clause_oracle': ['english_ordered', 'english_local_reorder'],
}


def load_records():
    recs = []
    for f in sorted(glob.glob(os.path.join(HERE, 'registry/records/*.json'))):
        try:
            r = json.load(open(f))
        except Exception as e:
            print(f'! unreadable {os.path.basename(f)}: {e}', file=sys.stderr)
            continue
        r['_file'] = os.path.basename(f)
        recs.append(r)
    return recs


def plain_cover(r):
    cov = r.get('coverage') or {}
    if 'plaintext' in cov:
        got = set(cov['plaintext'])
        # a letter-trigram adjudicator ignores word breaks and keeps most of its power on shuffled words,
        # whatever plaintext the test's author had in mind
        if 'english_trigram' in (r.get('instrument') or []) and got & {'english_ordered', 'english_local_reorder'}:
            got |= {'english_global_shuffle', 'decoy_breaks'}
        return got
    seen = set()
    for ins in r.get('instrument') or []:
        seen |= set(DEFAULT_PLAIN.get(ins, TEXT_KINDS))
    return seen or set(TEXT_KINDS)


def usable(r):
    """A record moves belief only if it is a null-type result that names a key class or plaintext kind."""
    cov = r.get('coverage') or {}
    return r.get('result') in EXCLUDING and ('key_class' in cov or 'plaintext' in cov)


def power(r):
    p = r.get('power')
    return PRI['unknown_power_default'] if p is None else max(0.0, min(1.0, float(p)))


def axis_prior(axis, cls, who):
    a = PRI['axes'].get(f'{axis}@{cls}') or PRI['axes'].get(axis)
    return a


def cells(who, only_class=None):
    """Yield (cell dict, prior)."""
    pp = PRI['plaintext'][who]
    for cls, pc in PRI['key_class'][who].items():
        if only_class and cls != only_class:
            continue
        axes = PRI['class_axes'].get(cls, [])
        dists = [axis_prior(a, cls, who) for a in axes]
        for pt, pplain in pp.items():
            for combo in itertools.product(*[list(d.items()) for d in dists]):
                prior = pplain * pc
                cell = {'plaintext': pt, 'key_class': cls}
                for a, (v, w) in zip(axes, combo):
                    cell[a] = v
                    prior *= w
                yield cell, prior


OMITTED_DEFAULT = {  # what an axis left out of a key test is taken to mean (the old sweeps' implicit setting)
    'alphabet': ['gp_order'],
    'coin_model': ['independent_coin'],
    'stream_start': ['page0'],
}


def covers(r, cell):
    """Strict reading: a key test covers only what it names. 'any' must be written out.
    A record with no key class moves belief only if it is a FACT about the plaintext (T170, T192 style)."""
    if cell['key_class'] in PRI['untestable_classes'] or cell['plaintext'] == 'no_text':
        return False
    cov = r.get('coverage') or {}
    if cell['plaintext'] not in plain_cover(r):
        return False
    if 'key_class' not in cov:
        return r.get('result') == 'FACT' and 'plaintext' in cov
    for axis in ['key_class'] + PRI['class_axes'].get(cell['key_class'], []):
        vals = cov.get(axis, OMITTED_DEFAULT.get(axis, []))
        if 'any' in vals:
            continue
        v = cell[axis]
        if v in vals:
            continue
        # a full 32-bit seed sweep covers any seed material of a generator whose seed is <= 32 bits
        if axis == 'key_material' and 'full_seed_space' in vals and cell.get('generator') in PRI['seed_space_le_32bit']:
            continue
        if axis == 'key_material' and 'full_seed_space' in vals and v in ('small_integer_seed', 'clock_dates') and cell.get('generator') in ('py_mt', 'ruby_mt'):
            continue
        return False
    return True


def shuffle_discount(r, cell):
    """A program that shuffles words with the same generator before encrypting starts the key after the
    shuffle draws (T193). Half the global-shuffle belief is put on that case, which only a test covering
    arbitrary offsets can see; trigram scoring on shuffled words is taken to keep 90% of its power."""
    if cell['plaintext'] != 'english_global_shuffle':
        return 1.0
    f = 0.9 if 'english_trigram' in (r.get('instrument') or []) else 1.0
    if cell['key_class'] == 'prng' and 'arbitrary_offset' not in (r.get('coverage') or {}).get('stream_start', []):
        f *= 0.5
    return f


def evaluate(who, mode, only_class=None):
    recs = [r for r in load_records() if usable(r)]
    out = []
    for cell, prior in cells(who, only_class):
        ps = [(power(r) * shuffle_discount(r, cell), r['id']) for r in recs if covers(r, cell)]
        if not ps:
            resid, best = prior, (0.0, None)
        elif mode == 'max':
            best = max(ps)
            resid = prior * (1 - best[0])
        else:
            best = max(ps)
            resid = prior
            for p, _ in ps:
                resid *= (1 - p)
        out.append((cell, prior, resid, best, len(ps)))
    return out


def cmd_check():
    recs = load_records()
    bad = 0
    ids = collections.Counter(r.get('id') for r in recs)
    for r in recs:
        for axis, vals in (r.get('coverage') or {}).items():
            if axis not in FACT:
                print(f"{r['_file']}: unknown axis {axis}"); bad += 1; continue
            for v in vals:
                if v != 'any' and v not in FACT[axis]:
                    print(f"{r['_file']}: {axis}={v} not in factors.json"); bad += 1
        for ins in r.get('instrument') or []:
            if ins not in FACT['instrument']:
                print(f"{r['_file']}: instrument {ins} not in factors.json"); bad += 1
    for i, n in ids.items():
        if n > 1:
            print(f'duplicate id {i} x{n}'); bad += 1
    res = collections.Counter(r.get('result') for r in recs)
    print(f'{len(recs)} records, {sum(usable(r) for r in recs)} move belief; results {dict(res)}; {bad} problems')
    nopow = [r['id'] for r in recs if usable(r) and r.get('power') is None]
    print(f'{len(nopow)} belief-moving records without a power figure (default {PRI["unknown_power_default"]} used)')


def cmd_audit(top):
    """Method rules of 15 Dec 2026 (method-review/): power before closing, freeze first, count the family."""
    recs = load_records()
    weak = [r for r in recs if r.get('result') == 'NULL' and (r.get('power') is None or float(r['power']) < 0.8)]
    weak.sort(key=lambda r: (r.get('power') is not None, r.get('power') or 0, r['id']))
    print(f'NULL without power >= 0.8 (closed lanes that are really UNDERPOWERED until a control curve exists): {len(weak)}')
    for r in weak[:top]:
        print(f"  {r['id']:<16} power {r.get('power')!s:<5} {r.get('title','')[:80]}")
    pos = [r for r in recs if r.get('result') in ('STRUCTURE', 'PARTIAL', 'FACT', 'HIT')]
    unfrozen = [r for r in pos if r.get('frozen') is not True]
    nofam = [r for r in pos if r.get('result') != 'FACT' and r.get('family_size') is None]
    print(f'positive results not confirmed with a frozen measure: {len(unfrozen)} of {len(pos)}')
    print(f'STRUCTURE/PARTIAL/HIT without a family size (tries not counted): {len(nofam)}')
    for lab in ('UNDERPOWERED', 'UNTESTABLE'):
        ids = [r['id'] for r in recs if r.get('result') == lab]
        print(f'{lab}: {len(ids)} {ids}')


def cmd_covered(args):
    want = dict(a.split('=', 1) for a in args)
    cell = {'plaintext': 'english_ordered', **want}
    cell.setdefault('key_class', 'prng')
    hits = []
    for r in load_records():
        cov = r.get('coverage') or {}
        ok = all(('any' in cov[a]) or (v in cov[a]) or
                 (a == 'key_material' and 'full_seed_space' in cov[a] and cell.get('generator') in PRI['seed_space_le_32bit'])
                 for a, v in want.items() if a in cov)
        if ok and any(a in cov for a in want):
            hits.append(r)
    hits.sort(key=lambda r: -(r.get('power') or 0))
    for r in hits:
        print(f"{r['id']:<16} {r.get('result',''):<9} power {r.get('power')!s:<5} {r.get('title','')[:70]}\n{'':16} range: {str(r.get('range',''))[:160]}")
    print(f'{len(hits)} records cover {want}')


def cmd_odds(who, mode):
    ev = evaluate(who, mode)
    pri, res = collections.Counter(), collections.Counter()
    for cell, p, r, _, _ in ev:
        pri[cell['key_class']] += p
        res[cell['key_class']] += r
    tot_r = sum(res.values())
    print(f'belief ({who}, mode {mode}); remaining shares are renormalised')
    print(f"{'key class':<24}{'prior':>8}{'left':>8}{'share now':>11}")
    for k in sorted(pri, key=lambda k: -res[k]):
        print(f'{k:<24}{pri[k]:>8.3f}{res[k]:>8.3f}{res[k]/tot_r:>11.1%}')
    testable = sum(r for c, p, r, _, _ in ev if c['key_class'] not in PRI['untestable_classes'] and c['plaintext'] != 'no_text')
    print(f'\nshare of remaining belief that our instruments could still reach: {testable/tot_r:.1%}')


def cmd_gaps(by, who, mode, cls, top):
    ev = evaluate(who, mode, cls)
    tot = sum(r for _, _, r, _, _ in ev)
    agg = collections.defaultdict(lambda: [0.0, 0.0, 0.0, collections.Counter()])
    for cell, p, r, best, n in ev:
        if cell['key_class'] in PRI['untestable_classes'] or cell['plaintext'] == 'no_text':
            continue
        key = tuple(cell.get(a, '-') for a in by)
        g = agg[key]
        g[0] += p; g[1] += r; g[2] += p * best[0]
        if best[1]:
            g[3][best[1]] += 1
    rows = sorted(agg.items(), key=lambda kv: -kv[1][1])[:top]
    print(f"testable belief left, grouped by {', '.join(by)} ({who}, mode {mode}); % of all remaining belief")
    for key, (p, r, pw, ids) in rows:
        cov = pw / p if p else 0
        top_ids = ','.join(i for i, _ in ids.most_common(3)) or 'none'
        print(f"{r/tot:>7.2%}  avg power seen {cov:>4.2f}  {' | '.join(key):<70} strongest: {top_ids}")


if __name__ == '__main__':
    a = sys.argv[1:]
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d
    who, mode = opt('--who', 'ours'), opt('--mode', 'max')
    if not a or a[0] == 'check':
        cmd_check()
    elif a[0] == 'audit':
        cmd_audit(int(opt('--top', '40')))
    elif a[0] == 'covered':
        cmd_covered([x for x in a[1:] if '=' in x])
    elif a[0] == 'odds':
        cmd_odds(who, mode)
    elif a[0] == 'gaps':
        cmd_gaps(opt('--by', 'key_class,generator').split(','), who, mode, opt('--class', None), int(opt('--top', '25')))
    else:
        print(__doc__)
