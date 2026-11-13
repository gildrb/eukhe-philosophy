# Rounds 9+ (after consolidation): size-budgeted repair, spec rows for moved detail, minimalist schema fix.
# Load after lib.py, lib2.py, lib4.py, pool.py and the v9 setup (view, spec9, SR).

CAPS = {'THEOREM': 12, 'PREMISE': 20, 'AXIOM': 8}

# The minimalist's objections often used kinds outside the enum ('redundant', 'restatement'), so its whole output
# failed schema validation (round 8: no minimalist objections). It gets a free-text kind, mapped back afterwards.
MIN_ITEM = copy.deepcopy(OBJ_SCHEMA_ITEM)
MIN_ITEM['properties']['kind'] = {"type": "string"}
MIN_SCHEMA = {"type": "object", "properties": {"objections": {"type": "array", "items": MIN_ITEM}}, "required": ["objections"]}
KINDS = set(OBJ_SCHEMA_ITEM['properties']['kind']['enum'])


def norm_kind(k):
    k = (k or 'other').strip().lower()
    if k in KINDS:
        return k
    if any(x in k for x in ('redund', 'restat', 'trivial', 'delet', 'duplicat')):
        return 'trivial'
    return 'other'


# The minimalist's failure in round 8 was not the schema: its reply wrapped the array in tool-call markup
# ('{"objections": <parameter name="objections">[...'), so the JSON parse failed. Recover the array from the raw text.
def recover(x, key='objections'):
    if not isinstance(x, dict) or key in x or '__rawJson' not in x:
        return x
    raw = x['__rawJson']
    i = raw.find('[', raw.find(key))
    while i != -1:
        try:
            arr, _ = json.JSONDecoder().raw_decode(raw[i:])
            if isinstance(arr, list):
                return {key: arr, '_recovered': True}
        except ValueError:
            pass
        i = raw.find('[', i + 1)
    return {'_error': 'unparseable: ' + x.get('__parseError', '')}


def run_round9(L, k, rn, SRd, decisions, frontier, log=print):
    """k: ledger version attacked; rn: round number. Writes rounds/{rn+2:02d}-attack-v{k}/."""
    d = os.path.join(R, f'rounds/{rn + 2:02d}-attack-v{k}')
    os.makedirs(d, exist_ok=True)
    spec = spec9(SRd)
    seeds_path = os.path.join(R, f'rounds/calibration/seeds-v{k}.json')
    # attacks and seeds concurrently: seeds block inside make_seeds; attacks are queued in the pool before it
    hs = {r: call(attack_prompt2(r, L, spec, 9), MIN_SCHEMA if r == 'minimalist' else ATTACK_SCHEMA2) for r in ROLES2}
    hs['dimensions'] = call(dims_prompt(L, decisions, frontier, 12), ATTACK_SCHEMA2)
    if os.path.exists(seeds_path):
        seeds = json.load(open(seeds_path))
    else:
        seeds = make_seeds(L, k, n_valid=16, n_invalid=20, n_border=12)
        json.dump(seeds, open(seeds_path, 'w'), indent=1, ensure_ascii=False)
    log(f'seeds v{k}: ' + str(collections.Counter((s['class'], s['kept']) for s in seeds)))
    res = {r: recover(x) for r, x in wait_all(hs).items()}
    for attempt in range(2):
        bad = [r for r, x in res.items() if '_error' in x or not x.get('objections')]
        if not bad:
            break
        log(f'retrying attackers {bad}')
        hs2 = {r: (call(dims_prompt(L, decisions, frontier, 12), ATTACK_SCHEMA2) if r == 'dimensions' else
                   call(attack_prompt2(r, L, spec, 9), MIN_SCHEMA if r == 'minimalist' else ATTACK_SCHEMA2)) for r in bad}
        res.update({r: recover(x) for r, x in wait_all(hs2).items()})
    objs, n_ = {}, 0
    for r, x in res.items():
        if '_error' in x:
            log(f'attack error {r}: {x["_error"][:200]}')
            continue
        for o in x.get('objections', []):
            if not isinstance(o, dict) or not all(o.get(f) for f in ('ids', 'objection', 'counterexample')):
                continue
            n_ += 1
            o = dict(o)
            o.setdefault('repair', ''); o.setdefault('severity', 'medium')
            o['role'] = r
            o['kind'] = norm_kind(o.get('kind'))
            objs[f"{r[:3].upper()}{n_:03d}"] = o
    json.dump(objs, open(os.path.join(d, 'objections.json'), 'w'), indent=1, ensure_ascii=False)
    log(f'round {rn}: {len(objs)} objections from {len(set(o["role"] for o in objs.values()))} vantages')
    judg, recs = judge_all(L, spec, objs, seeds, f'r{rn}', log=None)
    finals, recs3 = settle(judg, objs, L, spec, seeds, f'r{rn}', log=None)
    recs_all = recs + recs3
    stats = calib_stats(recs_all, {o: v['verdicts'][:2] for o, v in finals.items()})
    cnt = counts(finals)
    roles_landed = collections.Counter(objs[o]['role'] for o, f in finals.items() if f['final'] in ('LANDS', 'PARTLY'))
    met = {'round': rn, 'ledger': f'v{k}', 'ledger_view_bytes': len(view(L)), 'statements': len(L['statements']),
           'vantages': len(set(o['role'] for o in objs.values())), **cnt, **stats,
           'objections_by_vantage': dict(collections.Counter(o['role'] for o in objs.values())),
           'landed_by_vantage': dict(roles_landed)}
    met['stop_ok'] = stop_ok(met) and met.get('seed_accuracy_accepted', 0) >= 0.85
    out = [{'oid': oid, **objs[oid], 'final': f['final'], 'final_severity': f['severity'], 'verdicts': f['verdicts']}
           for oid, f in finals.items()]
    json.dump(out, open(os.path.join(d, 'verdicts.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump([{k2: v for k2, v in r.items() if k2 != 'rulings'} for r in recs_all],
              open(os.path.join(d, 'batches.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump(met, open(os.path.join(d, 'metrics.json'), 'w'), indent=1)
    return {'dir': d, 'objs': objs, 'finals': finals, 'records': recs_all, 'metrics': met, 'seeds': seeds}


# ---------------------------------------------------------------- budgeted repair
STMT9 = copy.deepcopy(STMT_SCHEMA)
STMT9['properties']['spec_rows'] = {"type": "array", "items": {"type": "string"}}
STMT9['properties']['symbols'] = {"type": "string"}
SR_ITEM = {"type": "object", "properties": {"id": {"type": "string"}, "title": {"type": "string"},
                                             "basis": {"type": "string"}, "text": {"type": "string"},
                                             "from": {"type": "array", "items": {"type": "string"}}},
           "required": ["id", "title", "basis", "text"]}
REPAIR9_SCHEMA = {"type": "object", "properties": {
    "edits": {"type": "array", "items": {"type": "object", "properties": {
        "op": {"type": "string", "enum": ["replace", "add", "delete"]},
        "id": {"type": "string"}, "statement": STMT9,
        "addresses": {"type": "array", "items": {"type": "string"}},
        "why": {"type": "string"}, "paid_by": {"type": "string"}}, "required": ["op", "id", "addresses", "why"]}},
    "spec_rows": {"type": "array", "items": SR_ITEM},
    "declined": {"type": "array", "items": {"type": "object", "properties": {"oid": {"type": "string"}, "why": {"type": "string"}}, "required": ["oid", "why"]}},
    "new_values": {"type": "array", "items": {"type": "object", "properties": {"id": {"type": "string"}, "question": {"type": "string"}, "options": {"type": "string"}}, "required": ["id", "question", "options"]}}},
    "required": ["edits", "spec_rows", "declined", "new_values"]}

REPAIR9_RULES = """You repair the ledger below so that the objections that landed (rulings and judges' reasons given) no longer apply, under a HARD SIZE BUDGET. Rules:
- Budget: at most 12 THEOREM, 20 PREMISE and 8 AXIOM statements; definitions only for terms other statements use. The ledger view after your edits must be no longer than now ({BYTES} bytes). Every condition you add is paid for by a cut: shorten or delete text elsewhere, merge statements, or move a design detail to a spec row. State in paid_by what pays for each edit that adds text.
- A design detail (formats, field lists, numeric bounds, windows, coalescing rules, a mechanism) is a spec requirement, not philosophy: move it to a spec row (spec_rows: new id srNN continuing the numbering, title, basis = the ledger ids it rests on, text) and cite the row in the statement's spec_rows. An objection that only asks for more detail is repaired by a spec row, not by a longer statement.
- Prefer weakening and deleting to adding. Statements a judge found trivial or redundant are deleted and their dependants re-pointed.
- Never smuggle a new value in as a THEOREM: a new value is an AXIOM (within the 8) and goes to new_values as a question for the owner.
- Every THEOREM lists in deps every statement its derivation uses; give the derivation in numbered steps that use only those deps.
- Scaling: every non-definition carries scaling_label, scaling_of and scaling_argument. No SUPERLINEAR label unless a PREMISE of this ledger delivers the rise; the bet section states the unmeasured claim.
- Settled by the owner, keep: va8 and ds2 (an unset limit takes the standing profile or the shipped default, recorded as 'shipped default, not set by the principal'; never zero or unlimited by omission; no refused or held message; no question before starting). tm10 relies on no clock (storage fencing only); va6 never relaunches on elapsed time. tm7: before confinement, grants and stops bound decided effects only.
- Keep statement ids; new statements use the prefixes df, va, pm, tm, ds, px.
- No personal names, no names of companies or other products.
- For each edit give the full new statement (all fields: id, tag, text, deps, derivation for THEOREM, falsifier for PREMISE, scaling for non-definitions, spec and spec_rows for DESIGN) and the objection ids it addresses. Objections you do not repair go to declined with the reason."""


def repair9_prompt(L, landed, SRd):
    blocks = []
    for oid, (o, fin) in landed.items():
        vs = [v for v in fin['verdicts'] if v['ruling'] == fin['final']][:2]
        jr = '\n'.join(f"  judge: {v['reason'][:700]}\n  witness: {v['witness'][:500]}\n  judge repair: {v['repair'][:400]}" for v in vs)
        blocks.append(f"[{oid}] {fin['final']} {fin['severity']} against {', '.join(o['ids'])}\n{o['objection']}\n"
                      f"Counterexample: {o['counterexample']}\nProposed repair: {o['repair']}\n{jr}")
    return SUB + f"""{CONTEXT}

{REPAIR9_RULES.replace('{BYTES}', str(len(view(L))))}

LEDGER:
{view(L)}

SPEC ROWS ALREADY MOVED OUT OF THE LEDGER:
{sr_index(SRd)}

LANDED OBJECTIONS ({len(landed)}):
""" + '\n\n'.join(blocks)


def apply9(L, rep, rnd_tag, SRd):
    L2 = copy.deepcopy(L)
    SR2 = dict(SRd)
    idx = {s['id']: i for i, s in enumerate(L2['statements'])}
    log = []
    for e in rep['edits']:
        st = e.get('statement') or {}

        def mk(old=None):
            s = dict(old or {})
            for k in ('id', 'tag', 'text', 'deps', 'derivation', 'falsifier', 'spec', 'spec_rows', 'symbols'):
                if st.get(k) not in (None, '', []):
                    s[k] = st[k]
            if st.get('tag') == 'DEFINITION':
                s.pop('derivation', None); s.pop('falsifier', None)
            if st.get('scaling_label') and st['scaling_label'] != 'NONE':
                s['scaling'] = {'class': st['scaling_label'], 'of': st.get('scaling_of', ''), 'argument': st.get('scaling_argument', '')}
            s['src'] = list((old or {}).get('src', [])) + [f"{rnd_tag}:{a}" for a in e['addresses']]
            return s
        if e['op'] == 'delete' and e['id'] in idx and L2['statements'][idx[e['id']]] is not None:
            L2['statements'][idx[e['id']]] = None; log.append(('delete', e['id']))
        elif e['op'] == 'replace' and e['id'] in idx and L2['statements'][idx[e['id']]] is not None:
            L2['statements'][idx[e['id']]] = mk(L2['statements'][idx[e['id']]]); log.append(('replace', e['id']))
        elif e['op'] in ('add', 'replace') and st:
            s = mk(); s['id'] = e['id']
            L2['statements'].append(s); idx[e['id']] = len(L2['statements']) - 1; log.append(('add', e['id']))
    L2['statements'] = [s for s in L2['statements'] if s]
    for r in rep.get('spec_rows', []):
        SR2[r['id']] = (r['title'], r['basis'], r['text'], r.get('from') or [rnd_tag])
    return L2, SR2, log


def budget_check(L, max_bytes):
    c = collections.Counter(s['tag'] for s in L['statements'])
    over = {t: c[t] - n for t, n in CAPS.items() if c[t] > n}
    size = len(view(L))
    used = set(d for s in L['statements'] for d in s.get('deps', []))
    # the scaling-class definition is used by every statement's scaling field, not through deps
    unused_defs = [s['id'] for s in L['statements'] if s['tag'] == 'DEFINITION' and s['id'] not in used
                   and not s['text'].startswith('Scaling class')]
    return {'counts': dict(c), 'over_caps': over, 'bytes': size, 'max_bytes': max_bytes, 'over_bytes': max(0, size - max_bytes),
            'unused_definitions': unused_defs, 'graph': graph_check(L)}


SHRINK_RULES = """The ledger below is over its hard budget: {PROBLEM}. Bring it within budget (at most 12 THEOREM, 20 PREMISE, 8 AXIOM; view size at most {MAX} bytes; every definition used by another statement; no dangling deps). Means, in this order: move design details (formats, field lists, numeric bounds, windows, mechanisms) to spec rows; delete restatements; merge statements that do the same work; shorten derivations to the steps that use deps. Do not remove a condition a THEOREM needs or the support of a DESIGN: when you merge or delete, re-point every dependant. Settled points stay: va8/ds2 (shipped default, never zero or unlimited by omission, no refused message, no question before start), tm10 without clocks, tm7 decided effects only before confinement. Return edits (full statements), spec_rows for moved detail, declined empty, new_values empty; addresses = ['budget']."""


def shrink_prompt(L, SRd, problem, max_bytes):
    return SUB + f"""{CONTEXT}

{SHRINK_RULES.replace('{PROBLEM}', problem).replace('{MAX}', str(max_bytes))}

LEDGER:
{view(L)}

SPEC ROWS ALREADY MOVED OUT OF THE LEDGER:
{sr_index(SRd)}
"""


def repair9(L, rr, rn, SRd, log=print):
    max_bytes = len(view(L))
    landed = {oid: (rr['objs'][oid], f) for oid, f in rr['finals'].items() if f['final'] in ('LANDS', 'PARTLY')}
    rep = call(repair9_prompt(L, landed, SRd), REPAIR9_SCHEMA).wait()
    L2, SR2, lg = apply9(L, rep, f'R{rn}', SRd)
    shrinks = []
    for i in range(3):
        b = budget_check(L2, max_bytes)
        problems = []
        if b['over_caps']: problems.append(f"over caps {b['over_caps']}")
        if b['over_bytes']: problems.append(f"{b['bytes']} bytes, {b['over_bytes']} over")
        if b['graph']['dangling']: problems.append(f"dangling deps {b['graph']['dangling']}")
        if b['unused_definitions']: problems.append(f"definitions no statement uses: {b['unused_definitions']}")
        if not problems:
            break
        log(f'shrink {i + 1}: ' + '; '.join(problems))
        sh = call(shrink_prompt(L2, SR2, '; '.join(problems), max_bytes), REPAIR9_SCHEMA).wait()
        shrinks.append(sh)
        L2, SR2, lg2 = apply9(L2, sh, f'R{rn}', SR2)
        lg += lg2
    L2['version'] = L['version'] + 1
    return rep, shrinks, L2, SR2, lg, budget_check(L2, max_bytes)


def repairs_md9(rr, rep, shrinks, k, rn):
    by = collections.defaultdict(list)
    for e in rep['edits']:
        for a in e['addresses']:
            by[a].append(f"{e['op']} {e['id']}")
    dec = {x['oid']: x['why'] for x in rep['declined']}
    lines = [f"# Round {rn} (attack on v{k}): repairs", '', '|objection|vantage|ruling|severity|attacks|repair|', '|---|---|---|---|---|---|']
    for oid, f in rr['finals'].items():
        if f['final'] not in ('LANDS', 'PARTLY'):
            continue
        o = rr['objs'][oid]
        rp = ', '.join(by.get(oid, [])) or ('declined: ' + dec.get(oid, 'not addressed')[:160])
        lines.append(f"|{oid}|{o['role']}|{f['final']}|{f['severity']}|{', '.join(o['ids'])}|{rp}|")
    lines += ['', '## Edits', ''] + [f"- {e['op']} {e['id']} ({', '.join(e['addresses'])}): {e['why']}" + (f" Paid by: {e['paid_by']}" if e.get('paid_by') else '') for e in rep['edits']]
    if rep.get('spec_rows'):
        lines += ['', '## Moved to spec rows', ''] + [f"- {r['id']} {r['title']} (basis {r['basis']}): {r['text']}" for r in rep['spec_rows']]
    for i, sh in enumerate(shrinks):
        lines += ['', f'## Budget pass {i + 1}', ''] + [f"- {e['op']} {e['id']}: {e['why']}" for e in sh['edits']]
        lines += [f"- moved {r['id']} {r['title']}: {r['text']}" for r in sh.get('spec_rows', [])]
    if rep.get('new_values'):
        lines += ['', '## New values for the owner', ''] + [f"- {x['id']}: {x['question']} Options: {x['options']}" for x in rep['new_values']]
    return '\n'.join(lines) + '\n'


# ---------------------------------------------------------------- rendering
SECTIONS9 = [('DEFINITION', 'Definitions'), ('AXIOM', 'Values'), ('PREMISE', 'Premises'), ('THEOREM', 'Theorems'),
             ('DESIGN', 'Design consequences'), ('PRACTICE', 'Practices')]


def render_md(L):
    out = [f"# Eukhe philosophy ledger, version {L['version']}", '',
           'Generated from `ledger.yaml`. Ids: df (definition), va (value), pm (premise), tm (theorem), ds (design consequence), '
           'px (practice). Design details live in `spec-rows.md` (sr ids). Budget: at most 12 theorems, 20 premises, 8 values.', '',
           f"Aim: {L['aim']}", '']
    for tag, title in SECTIONS9:
        out += [f'## {title}', '']
        for s in [x for x in L['statements'] if x['tag'] == tag]:
            out.append(f"**{s['id']}**. {s['text']}")
            for key, name in (('symbols', 'symbols'), ('derivation', 'derivation'), ('falsifier', 'falsifier'), ('status', 'status')):
                if s.get(key):
                    out.append(f"- {name}: {s[key]}")
            if s.get('deps'):
                out.append(f"- deps: {', '.join(s['deps'])}")
            if s.get('scaling'):
                sc_ = s['scaling']
                out.append(f"- scaling: {sc_.get('class')} in {sc_.get('of', '')}. {sc_.get('argument', '')}")
            if s.get('spec') or s.get('spec_rows'):
                out.append(f"- spec: {', '.join(list(s.get('spec', [])) + list(s.get('spec_rows', [])))}")
            out.append('')
    if L.get('bet'):
        out += ['## The bet', ''] + [f"- {k}: {v}" for k, v in L['bet'].items()] + ['']
    return '\n'.join(out)


def spec_rows_md(SRd, version):
    out = ['# Spec rows to write', '',
           f'Requirements moved out of the philosophy ledger (v{version}): design details, not principles. Each row names the '
           'ledger statements it rests on (basis) and where its content came from. On writing, each row becomes a requirement '
           'in the matching Eukhe spec folder.', '',
           '|id|title|basis|requirement|from|', '|---|---|---|---|---|']
    for k, (t, basis, x, src) in sorted(SRd.items(), key=lambda kv: int(re.sub(r'\D', '', kv[0]) or 0)):
        out.append(f"|{k}|{t}|{basis}|{x.replace('|', '/')}|{', '.join(src)}|")
    return '\n'.join(out) + '\n'
