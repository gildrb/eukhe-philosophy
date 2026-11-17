"""Generate PILLARS-MAP.md: philosophy pillar -> ledger statements -> Eukhe spec rows -> laws -> code, with status.
Usage: python3 pillars_map.py <ledger.yaml> <spec-rows.json> <eukhe checkout> <out.md>"""
import os, re, sys, json, subprocess, collections
import yaml

LEDGER, SRJ, EUK, OUT = sys.argv[1:5]
L = yaml.safe_load(open(LEDGER))
SR = json.load(open(SRJ))
S = {s['id']: s for s in L['statements']}
BR_TREE, BR_CONF = 'origin/design/agent-tree', 'origin/design/confinement'


def git(*a):
    return subprocess.run(['git', '-C', EUK] + list(a), capture_output=True, text=True).stdout


def rows_of(text, pat):
    out = {}
    for line in text.split('\n'):
        m = re.match(pat, line)
        if m and m.group(1) not in out:
            out[m.group(1)] = m.groups()[1:]
    return out


readme = open(os.path.join(EUK, 'spec/README.md')).read()
REQ = rows_of(readme, r'^\|([A-Z]\d+)\|(.*?)\|(.*)\|\s*$')          # id -> (requirement, laws)
for folder, pre in [('security', 'C'), ('record', 'T'), ('orchestration', 'OR'), ('contract', 'W')]:
    p = os.path.join(EUK, f'spec/{folder}/SPEC.md')
    for k, v in rows_of(open(p).read(), r'^\|([A-Z]+\d+)\|(.*?)\|\s*$').items():
        kk = ('OR' + k[1:]) if folder == 'orchestration' else k
        REQ.setdefault(kk, (v[0], 'planned (spec only; proposed laws in `spec/%s/SPEC.md`)' % folder))
for k, v in rows_of(git('show', f'{BR_TREE}:spec/README.md'), r'^\|T(\d+)\|(.*?)\|(.*)\|\s*$').items():
    REQ['AT' + k] = (v[0], v[1] + ' (branch `design/agent-tree`)')
for k, v in rows_of(git('show', f'{BR_CONF}:spec/security/CONFINEMENT.md'), r'^\|(C\d+)\|(.*?)\|(.*)\|\s*$').items():
    REQ[k] = (v[0], 'none yet (design; law names proposed in `spec/security/CONFINEMENT.md` §6 on branch `design/confinement`)')

# law name -> laws file, on main and on the agent-tree branch
LAWFILE = {}
for root, _, files in os.walk(os.path.join(EUK, 'laws')):
    for f in files:
        if f.endswith('.bend'):
            p = os.path.join(root, f)
            for n in re.findall(r'^law (\w+):', open(p).read(), re.M):
                LAWFILE.setdefault(n, os.path.relpath(p, EUK))
for f in ('laws/agent_tree.bend', 'laws/agent_crown.bend'):
    for n in re.findall(r'^law (\w+):', git('show', f'{BR_TREE}:{f}'), re.M):
        LAWFILE.setdefault(n, f + ' (branch)')


def exists(path, branch):
    if branch:
        return subprocess.run(['git', '-C', EUK, 'cat-file', '-e', f'{BR_TREE}:{path}'], capture_output=True).returncode == 0
    return os.path.exists(os.path.join(EUK, path))


def code_of(lawfile):
    path, branch = lawfile.split(' ')[0], lawfile.endswith('(branch)')
    stem = os.path.splitext(os.path.basename(path))[0]
    if os.path.basename(os.path.dirname(path)) != 'laws':
        stem = os.path.basename(os.path.dirname(path))
    return [f'`{c}`' for c in (f'bend/{stem}.bend', f'bend/ffi_{stem}.bend', f'crates/eukhe-bend/src/rules/{stem}.rs') if exists(c, branch)]


PILLAR_ROWS = rows_of(readme, r'^\|([a-z]+)\|(.*?)\|(.*?)\|(.*)\|\s*$')   # pillar -> (source, spec, law areas)


def laws_and_code(req_id):
    if req_id.startswith('pillar:'):
        p = PILLAR_ROWS.get(req_id.split(':', 1)[1])
        if not p:
            return 'not in the spec index', '', '', '-'
        return (f"every requirement of Eukhe's {req_id.split(':', 1)[1]} pillar (spec {p[1]})", 'law areas ' + p[2], '`bend/`, `crates/eukhe-bend/src/rules/` per area', 'law')
    if req_id not in REQ:
        return 'not in the spec index', '', '', '-'
    req, laws = REQ[req_id]
    names = re.findall(r'`(\w+)`', laws)
    files = sorted({LAWFILE[n] for n in names if n in LAWFILE})
    code = sorted({c for f in files for c in code_of(f)})
    if req.startswith('Planned'):
        built = 'planned'
    elif files:
        built = 'law (branch; no Rust runs it)' if all(f.endswith('(branch)') for f in files) else 'law'
    elif re.search(r'\blaws\b', laws) and 'planned' not in laws.lower() and 'design' not in laws:
        built = 'law'
    elif re.search(r'\btests?\b', laws) and 'planned' not in laws.lower():
        built = 'test'
    else:
        built = 'planned' if 'planned' in laws.lower() else 'design' if 'design' in laws else '-'
    return req, f"{len([n for n in names if n in LAWFILE])} ({', '.join('`' + f + '`' for f in files)})" if files else laws[:120], ', '.join(code), built


def cut(s, n=140):
    s = re.sub(r'\s+', ' ', s).strip().replace('|', '/')
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + ' …'


PILLARS = [
    ('Attention and liveness', ['pm19', 'tm5', 'tm6', 'ds7'], 'Attention, the first pillar; Liveness; agent tree'),
    ('Scope, confinement and isolation', ['tm1', 'ds10'], 'Guarantees and what Eukhe does: Scope'),
    ('Limits', ['tm2', 'ds1', 'ds2'], 'Limits'),
    ('Sound report and label', ['tm3', 'ds4'], 'Sound report'),
    ('Checks', ['tm4', 'ds3'], 'Checks'),
    ('Authority and stops', ['tm7', 'ds6'], 'Authority'),
    ('Irreversible effects', ['tm8', 'ds8'], 'Irreversible effects'),
    ('Record, once and loops', ['tm9', 'tm10', 'ds5'], 'Record and once'),
    ('Trees, data marks and the core', ['tm11', 'ds9', 'ds11', 'ds12'], 'Trees, data and core'),
    ('The bet', ['tm12', 'ds13', 'bet'], 'The bet'),
]

out = ['# Pillars map', '',
       f"Each pillar of `PHILOSOPHY.md`, traced to the ledger statements behind it (ledger v{L['version']}), the Eukhe requirement rows those statements cite, the laws that state each row, and the code that runs the proven model, with the status of each. Eukhe read at `origin/main` {git('rev-parse', '--short', 'origin/main').strip()}, `design/agent-tree` {git('rev-parse', '--short', BR_TREE).strip()}, `design/confinement` {git('rev-parse', '--short', BR_CONF).strip()}. The agent tree's rows T1-T14 appear as AT1-AT14 (the record spec owns T1-T12). Status of a row: law (stated by laws in `laws/`, proven in `PROOF.bend`), test (Rust, gated by a test), planned (spec only), design (owner-approved design, nothing built). Spec rows `srNN` are requirements the philosophy moved out and Eukhe has not written yet (`spec-rows.md`).", '']
cover = collections.Counter()
summary = ['## Summary', '', '|Pillar|Ledger|Rows|law|law on branch|test|planned|design|', '|---|---|---|---|---|---|---|---|']
body = []
for title, ids, sec in PILLARS:
    pc = collections.Counter(laws_and_code(r)[3] for r in dict.fromkeys(r for i in ids if S.get(i) for r in (S[i].get('spec') or [])))
    summary.append(f"|{title}|{', '.join(i for i in ids if i in S)}|{sum(pc.values())}|{pc['law']}|{pc['law (branch; no Rust runs it)']}|{pc['test']}|{pc['planned']}|{pc['design']}|")
out += summary + ['']
for title, ids, sec in PILLARS:
    ids = [i for i in ids if i in S]
    out += [f'## {title}', '', f'Text: {sec}. Ledger: ' + ', '.join(ids) + '.', '']
    for i in ids:
        s = S.get(i)
        if s and s.get('status'):
            out.append(f"- {i} status: {s['status']}")
    rows = [r for i in ids if S.get(i) for r in (S[i].get('spec') or [])]
    rows = list(dict.fromkeys(rows))
    srs = list(dict.fromkeys(r for i in ids if S.get(i) for r in (S[i].get('spec_rows') or [])))
    if srs:
        out.append(f"- Spec rows to write: {', '.join(srs)}")
    out.append('')
    if rows:
        out += ['|Row|Requirement|Laws|Code|Status|', '|---|---|---|---|---|']
        for r in rows:
            req, laws, code, st = laws_and_code(r)
            cover[st] += 1
            out.append(f"|{r}|{cut(req)}|{cut(laws, 160)}|{code or '-'}|{st}|")
        out.append('')
out += ['## Totals', '', ', '.join(f'{k}: {v}' for k, v in sorted(cover.items())) + ' (a row cited by two pillars counts twice).', '']
open(OUT, 'w').write('\n'.join(out))
print(cover)
