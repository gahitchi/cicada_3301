"""The run contract. A test lives in lab-architecture/tests/<ID>/ with prereg.md, test.py and the result.json
this module writes. Finishing a test also writes its registry record, so registration is automatic.

    t = run.Test('T200', 'title', thread='...', coverage={...}, instrument=['english_trigram'], null='per_stream x1000',
                 range='seeds 0..2^20, page starts')
    t.control('plant py3 seed 7 page 3', ok=True)
    t.real(best_score, null_values)          # applies the shuffle gate
    t.finish()                               # refuses NULL without controls, HIT without a null

Refusals are exceptions on purpose: a result that breaks the doctrine must not be written.
"""
import json, os, time, datetime
import numpy as np
from . import nulls

LAB = '/mnt/project-files/lab-architecture/'
FACTORS = json.load(open(LAB + 'registry/factors.json'))


class DoctrineError(RuntimeError):
    pass


def _now():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=2))).strftime('%Y-%m-%d %H:%M')


def checkpoint(path, state):
    """Atomic JSON checkpoint for long runs (write temp, then rename)."""
    tmp = path + '.tmp'
    json.dump(state, open(tmp, 'w'), default=float); os.replace(tmp, path)


def resume(path, default=None):
    return json.load(open(path)) if os.path.exists(path) else default


class Test:
    def __init__(self, id, title, thread, coverage, instrument, null, range='', question='', blind_spots=(), gate_P=0.01,
                 overwrite=False, key_test=True):
        for axis, vals in coverage.items():
            for v in vals:
                if v != 'any' and v not in FACTORS.get(axis, []):
                    raise DoctrineError(f'{axis}={v} is not in factors.json; add it there first')
        for i in instrument:
            if i not in FACTORS['instrument']:
                raise DoctrineError(f'instrument {i} not in factors.json')
        self.dir = LAB + f'tests/{id}/'
        os.makedirs(self.dir, exist_ok=True)
        if not os.path.exists(self.dir + 'prereg.md'):
            raise DoctrineError(f'write {self.dir}prereg.md before running (pre-register)')
        rec = LAB + f'registry/records/{id}.json'
        if os.path.exists(rec) and not overwrite:
            raise DoctrineError(f'{id} already has a registry record; claim a new id in registry/ID_BLOCKS.md')
        self.r = dict(id=id, title=title, origin='this project', thread=thread, date_local=_now(),
                      files=dict(prereg=f'lab-architecture/tests/{id}/prereg.md', report=f'lab-architecture/tests/{id}/result.json',
                                 scripts=f'lab-architecture/tests/{id}/'),
                      question=question, coverage=coverage, range=range, instrument=list(instrument), null=null,
                      blind_spots=list(blind_spots), backfilled=False, confidence='high')
        self.gate_P = gate_P
        self.ctrl, self.reals = [], []
        self.key_test, self.warm = key_test, []
        self.t0 = time.time()

    def warmth(self, label, decrypt=None, c=None, key=None, **kw):
        """Run contract (4 Oct 2026): a key test reports W1 warmth for its best candidate(s): f (share of runes right), longest
        right stretch, LLR in nats (bench/warmth.py). Pass a decrypt, or ciphertext c plus raw key draws (drift-tolerant)."""
        from . import warmth as _w
        m = _w.meter(decrypt, **kw) if decrypt is not None else _w.meter_key(c, key, **kw)
        g = dict(label=label, f=round(float(m['f']), 4), longest=int(m['longest']), llr=round(float(m['llr']), 2))
        self.warm.append(g)
        return g

    def control(self, name, ok, detail=None):
        self.ctrl.append(dict(name=name, ok=bool(ok), detail=detail))

    def real(self, best, null_values, higher_is_better=True, label='main'):
        if null_values is None or len(null_values) < 20:
            raise DoctrineError('the shuffle gate needs a null distribution (>= 20 samples)')
        g = nulls.gate(best, null_values, higher_is_better)
        g.update(label=label, best=float(best))
        self.reals.append(g)
        return g

    def bar(self, best, bar, higher_is_better=True, label='main', null_note=''):
        """Fixed-bar keyspace test: the whole keyspace is the null, so a hit is any candidate past a bar set before the run
        (from planted controls and the random-key tail). Do not gate a keyspace maximum against chunk maxima."""
        hit = best >= bar if higher_is_better else best <= bar
        g = dict(label=label, best=float(best), bar=float(bar), P=0.0 if hit else 1.0, z=float(best - bar),
                 null_mean=float('nan'), null_max=float('nan'), n_null=0, kind='fixed_bar', note=null_note)
        self.reals.append(g)
        return g

    def finish(self, notes='', residues=()):
        n, k = len(self.ctrl), sum(c['ok'] for c in self.ctrl)
        if n == 0:
            raise DoctrineError('no planted controls ran in this job; a null without controls is not a result')
        if not self.reals:
            raise DoctrineError('no real-data statistic was gated')
        if self.key_test and not self.warm:
            raise DoctrineError('key test without a warmth reading: call .warmth() on the best candidate (or key_test=False)')
        n_tests = len(self.reals)
        hit = [g for g in self.reals if (g['P'] == 0.0 if g.get('kind') == 'fixed_bar' else g['P'] < self.gate_P / n_tests)]      # Bonferroni over the gated statistics
        if k == 0:
            result = 'PARTIAL'; notes = 'no control recovered: instrument has no power here. ' + notes
        else:
            result = 'HIT' if hit else 'NULL'
        best = max(self.reals, key=lambda g: g['z'])
        if best.get('kind') == 'fixed_bar':
            desc = f"{best['label']}: {best['best']:.4g} vs bar {best['bar']:.4g} ({best['note']})"
        else:
            desc = (f"{best['label']}: {best['best']:.4g} vs null mean {best['null_mean']:.4g}, max {best['null_max']:.4g}, "
                    f"z {best['z']:.2f}, P {best['P']:.3g} (gate {self.gate_P}/{n_tests})")
        if self.warm: self.r['warmth'] = self.warm
        self.r.update(controls=dict(planted=n, recovered=k, note='; '.join(c['name'] for c in self.ctrl if not c['ok'])[:300]),
                      power=round(k / n, 3), power_basis='controls', result=result,
                      best=desc,
                      residues=list(residues), notes=notes, runtime_s=round(time.time() - self.t0, 1))
        json.dump(dict(record=self.r, controls=self.ctrl, gated=self.reals), open(self.dir + 'result.json', 'w'), indent=1, default=float)
        json.dump(self.r, open(LAB + f"registry/records/{self.r['id']}.json", 'w'), indent=1, default=float)
        return self.r
