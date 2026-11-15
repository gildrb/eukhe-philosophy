# Session setup for rounds 18+ (exec in a Python session that provides completion(prompt, model, schema)).
# EUKHE: a checkout of Eukhe at origin/main; EXTRA: a folder holding, from the settled design branches,
#   agent-tree-README.md  (git show origin/design/agent-tree:spec/README.md)
#   CONFINEMENT.md        (git show origin/design/confinement:spec/security/CONFINEMENT.md)
# Round 18 used main 878bba3, design/agent-tree 36a718e, design/confinement 65e5756.
import os, json, yaml, collections, re, copy, random, textwrap, time
EUKHE = os.environ.get('EUKHE', os.path.expanduser('~/work/phil3/eukhe'))
EXTRA = os.environ.get('EXTRA', os.path.expanduser('~/work/phil3/extra'))
LOG = os.environ.get('ROUNDS_LOG', os.path.expanduser('~/work/phil3/rounds18.log'))
_P = os.path.dirname(os.path.abspath(__file__)) + '/' if '__file__' in globals() else os.path.expanduser('~/work/eukhe-philosophy/scripts/v2/')
for _f in ('lib.py', 'lib2.py', 'lib4.py', 'pool.py'):
    exec(open(_P + _f).read(), globals())

VIEW_KEYS = ['id', 'tag', 'text', 'symbols', 'deps', 'derivation', 'falsifier', 'scaling', 'spec', 'spec_rows', 'status']


def view(L):
    v = {}
    if L.get('bet'):
        v['bet'] = L['bet']
    v['statements'] = [{k: s[k] for k in VIEW_KEYS if s.get(k) not in (None, [], '')} for s in L['statements']]
    return yaml.safe_dump(v, sort_keys=False, allow_unicode=True, width=1000)


def depgraph(L):
    return '\n'.join(f"{s['id']} ({s['tag']}) <- {', '.join(s.get('deps', [])) or '-'}" for s in L['statements'])


def sr_index(SR):
    return '\n'.join(f"{k}: [to write; moved from the ledger] {t}: {x}" for k, (t, basis, x, src) in SR.items())


def _cut(s, n=230):
    s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + ' …'


def design_index():
    """The agent tree's T1-T14 as AT1-AT14 (the record spec owns T1-T12) and confinement's C9, C11, C15-C25."""
    out, seen = [], set()
    for line in open(os.path.join(EXTRA, 'agent-tree-README.md')):
        m = re.match(r'^\|T(\d+)\|(.*?)\|(.*)\|\s*$', line)
        if m and 'AT' + m.group(1) not in seen:
            seen.add('AT' + m.group(1))
            out.append(f"AT{m.group(1)}: {_cut(m.group(2))}  [agent tree, design branch: model and laws, no Rust runs it yet]")
    for line in open(os.path.join(EXTRA, 'CONFINEMENT.md')):
        m = re.match(r'^\|(C\d+)\|(.*?)\|(.*)\|\s*$', line)
        if m and m.group(1) not in seen:
            seen.add(m.group(1))
            out.append(f"{m.group(1)}: {_cut(m.group(2))}  [confinement design, owner-approved, not built]")
    return '\n'.join(out)


SPEC_NEW = '\n'.join(l for l in spec_index(EUKHE).split('\n') if not re.match(r'^C(9|11|1[5-9]|2[0-5]):', l)) + '\n' + design_index()


def spec9(SR):
    return SPEC_NEW + '\n' + sr_index(SR)


for _f in ('lib6.py', 'lib7.py', 'lib8.py', 'lib9.py'):
    exec(open(_P + _f).read(), globals())


def log(m):
    open(LOG, 'a').write(time.strftime('%H:%M:%S ') + m + '\n')


def load_state(ledger_path, sr_path):
    return yaml.safe_load(open(ledger_path)), {k: tuple(v) for k, v in json.load(open(sr_path)).items()}
