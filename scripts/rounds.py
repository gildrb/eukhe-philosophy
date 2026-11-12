"""Run one attack round on the current ledger.

Usage: python3 scripts/rounds.py <eukhe checkout> <round number>

Needs a `complete(prompt, schema) -> dict` function bound to a strong model
(fresh, stateless call per prompt); set it in `model.py` next to this file.
Writes rounds/NN-attack-vK/{objections,verdicts,term-audit}.json. Repairs are
made by hand in ledger/ledger.yaml, each tagged `R<round>:<objection id>` in
the statement's `src`; then run with `--metrics` to write metrics.json.
"""
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor

import yaml

from model import complete  # noqa: E402  (user-provided)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
P = json.load(open(os.path.join(HERE, 'prompts.json')))
ROLES = list(P['prompts']['attack'])
PILLAR_OF = {'D': 'durable', 'R': 'rlm', 'H': 'harness', 'M': 'memory', 'A': 'agents', 'X': 'autoresearch',
             'L': 'loop', 'V': 'verified', 'B': 'budgets', 'O': 'once', 'C': 'security', 'T': 'record',
             'OR': 'orchestration', 'W': 'contract'}
PILLARS = ['durable', 'rlm', 'harness', 'memory', 'agents', 'autoresearch', 'loop', 'verified', 'settings',
           'theme', 'once', 'budgets', 'security', 'record', 'orchestration', 'contract']


def spec_index(eukhe):
    def cut(s, n=230):
        s = re.sub(r'\s+', ' ', s).strip()
        return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + ' …'
    spec = {}
    for line in open(os.path.join(eukhe, 'spec/README.md')):
        m = re.match(r'^\|([A-Z]\d+)\|(.*?)\|(.*)\|\s*$', line)
        if m:
            spec[m.group(1)] = cut(m.group(2))
    for folder in ['security', 'record', 'orchestration', 'contract']:
        for line in open(os.path.join(eukhe, f'spec/{folder}/SPEC.md')):
            m = re.match(r'^\|([A-Z]+)(\d+)\|(.*?)\|\s*$', line)
            if m:
                key = ('OR' if folder == 'orchestration' else m.group(1)) + m.group(2)
                spec.setdefault(key, cut(m.group(3)) + '  [planned, not built]')
    return spec


def pillar(key):
    return PILLAR_OF[re.match(r'[A-Z]+', key).group()]


def ledger_view(ledger):
    keep = ['id', 'tag', 'text', 'deps', 'motivation', 'derivation', 'skeleton', 'falsifier', 'scaling', 'spec',
            'spec_none', 'status']
    view = {'statements': [{k: s[k] for k in keep if s.get(k) not in (None, [], '')} for s in ledger['statements']]}
    return yaml.safe_dump(view, sort_keys=False, allow_unicode=True, width=1000)


def fill(template, **values):
    for k, v in values.items():
        template = template.replace('{' + k + '}', v)
    return template


def run(eukhe, n):
    ledger = yaml.safe_load(open(os.path.join(ROOT, 'ledger/ledger.yaml')))
    spec = spec_index(eukhe)
    index = '\n'.join(f'{k} ({pillar(k)}): {v}' for k, v in spec.items())
    index += '\nsettings: config and cvar laws; no requirement ids.\ntheme: theme, theme_model and color laws; no requirement ids.'
    view = ledger_view(ledger)
    out = os.path.join(ROOT, f"rounds/{n + 1:02d}-attack-v{ledger['version']}")
    os.makedirs(out, exist_ok=True)
    with ThreadPoolExecutor(32) as pool:
        attacks = dict(zip(ROLES, pool.map(
            lambda r: complete(fill(P['prompts']['attack'][r], LEDGER=view, SPEC_INDEX=index), P['schemas']['attack']),
            ROLES)))
        objs = []
        for role, a in attacks.items():
            for o in a['objections']:
                o = dict(o, role=role, oid=f'{role[:3].upper()}{len(objs) + 1:03d}')
                objs.append(o)

        def judge(o):
            return complete(fill(P['prompts']['judge'], LEDGER=view, SPEC_INDEX=index, IDS=', '.join(o['ids']),
                                 KIND=o['kind'], OBJECTION=o['objection'], COUNTEREXAMPLE=o['counterexample'],
                                 REPAIR=o['repair']), P['schemas']['judge'])
        pairs = list(pool.map(lambda o: [judge(o), judge(o)], objs))
        for o, vs in zip(objs, pairs):
            if vs[0]['ruling'] != vs[1]['ruling']:
                vs.append(judge(o))
            rulings = [v['ruling'] for v in vs]
            counts = {r: rulings.count(r) for r in set(rulings)}
            best = max(counts.values())
            o['final'] = rulings[0] if len(vs) == 2 else ([r for r in counts if counts[r] == best][0] if best >= 2 else 'PARTLY')
            sev = sorted({'low': 0, 'medium': 1, 'high': 2}[v['severity']] for v in vs if v['ruling'] == o['final']) or [0]
            o['final_severity'] = ['low', 'medium', 'high'][sev[len(sev) // 2]]
            o['verdicts'] = vs
        terms = list(pool.map(lambda _: complete(fill(P['prompts']['term'], LEDGER=view), P['schemas']['term']), range(2)))
    json.dump(objs, open(os.path.join(out, 'verdicts.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump(terms, open(os.path.join(out, 'term-audit.json'), 'w'), indent=1, ensure_ascii=False)
    landed = [o for o in objs if o['final'] != 'FAILS']
    print(json.dumps({'objections': len(objs), 'lands': sum(o['final'] == 'LANDS' for o in objs),
                      'partly': sum(o['final'] == 'PARTLY' for o in objs),
                      'landed_above_low': sum(o['final_severity'] != 'low' for o in landed),
                      'ambiguous_terms': [len(t['terms']) for t in terms]}))


if __name__ == '__main__':
    run(sys.argv[1], int(sys.argv[2]))
