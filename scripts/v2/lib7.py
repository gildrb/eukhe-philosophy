# Rounds 10+: count distinct DEFECTS (blind clusterer), narrowing repair rule, owner decision on base grants.
# Load after lib.py, lib2.py, lib4.py, pool.py, lib6.py and the v9 setup (view, spec9, SR).

# ---------------------------------------------------------------- clusterer
CLUSTER_SCHEMA = {"type": "object", "properties": {"defects": {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "string"}, "statements": {"type": "array", "items": {"type": "string"}},
    "failure": {"type": "string"}, "members": {"type": "array", "items": {"type": "string"}}},
    "required": ["id", "statements", "failure", "members"]}}}, "required": ["defects"]}

CLUSTER_RULES = """Below are objections against the ledger; each was found to land at least in part. Group them by ROOT DEFECT. A root defect is one statement (or one set of statements in conflict) failing in one way. Two objections share a root defect when both name the same statement, or the same conflict between the same statements, and the same failure, so that one repair of that statement answers both:
- Same statement, same failure, different wording or scenario: one defect.
- Several clauses of one statement that each claim more than the statement's mechanism or deps deliver, for the same reason: one defect (the statement overclaims).
- Same statement, different failures (an overclaim and, separately, an ambiguous term; a missing premise and a contradiction with another statement): different defects.
- Different statements: different defects, unless the objections name the same conflict between them.
- Same topic is not enough: two objections about budgets that fail for different reasons are different defects.
Every objection goes into exactly one defect. For each defect give an id (K1, K2, ...), the statement ids at fault, the failure in one sentence, and the member objection ids."""


def cluster_prompt(L, items):
    blocks = '\n'.join(f"[{oid}] against {', '.join(o['ids'])}\n{o['objection']}\nCounterexample: {o['counterexample']}\n" for oid, o in items)
    return SUB + f"""{CONTEXT}

{CLUSTER_RULES}

LEDGER:
{view(L)}

OBJECTIONS ({len(items)}):
{blocks}"""


def cluster_call(L, objs, finals, salt):
    items = [(oid, objs[oid]) for oid, f in finals.items() if f['final'] in ('LANDS', 'PARTLY')]
    random.Random(salt).shuffle(items)
    return call(cluster_prompt(L, items), CLUSTER_SCHEMA), [i for i, _ in items]


def clean_clusters(res, oids, finals):
    """Every landed objection in exactly one defect; severity of a defect = the highest final severity of its members."""
    seen, out = set(), []
    for d in res.get('defects', []):
        m = [x for x in d['members'] if x in oids and x not in seen]
        seen.update(m)
        if m:
            out.append({**d, 'members': m})
    for x in oids:
        if x not in seen:
            out.append({'id': f'S{x}', 'statements': [], 'failure': '(unassigned by clusterer: own defect)', 'members': [x]})
    for i, d in enumerate(out):
        d['id'] = f'K{i + 1}'
        d['severity'] = ['low', 'medium', 'high'][max(SEV[finals[x]['severity']] for x in d['members'])]
    return out


def defect_counts(ds):
    c = collections.Counter(d['severity'] for d in ds)
    return {'defects': len(ds), 'defects_high': c['high'], 'defects_medium': c['medium'], 'defects_low': c['low']}


def cluster_round(L, objs, finals, salt, n=2):
    hs = {i: cluster_call(L, objs, finals, f'{salt}{i}') for i in range(n)}
    res = wait_all({i: h for i, (h, _) in hs.items()})
    return [clean_clusters(res[i] if '_error' not in res[i] else {}, hs[i][1], finals) for i in range(n)]


def pair_set(groups, keep):
    return {frozenset((a, b)) for g in groups for a in g for b in g if a < b and a in keep and b in keep}


def compare(groups, ref):
    """Pairwise precision and recall of `groups` against reference groups, on the objections the reference covers."""
    keep = {x for g in ref for x in g}
    p, r = pair_set(groups, keep), pair_set(ref, keep)
    return {'pairs_found': len(p), 'pairs_ref': len(r), 'precision': round(len(p & r) / max(1, len(p)), 3),
            'recall': round(len(p & r) / max(1, len(r)), 3)}


# ---------------------------------------------------------------- stop rule on distinct defects
def stop_ok_defects(met):
    return (met['defects_high_max'] == 0 and met['defects_medium_max'] <= 3 and met['objections'] >= 100
            and met['vantages'] >= 12 and met.get('seed_accuracy_accepted', 0) >= 0.85)


# ---------------------------------------------------------------- repair
SETTLED10 = """Settled by the owner, keep:
- va8, df5 and ds2: an unset limit takes the standing profile for that kind of run or else the shipped default, recorded as 'shipped default, not set by the principal'; never zero or unlimited by omission; no refused or held message; no question before starting. Unset grants and the irreversible allowance take the shipped default grants for that kind of run, recorded the same way: interactive runs get what an interactive session does without asking (model requests to the provider configured on the principal channel, reads and writes inside the project scope, the tools allowed by default, listed per release); unattended kinds get the narrower grants of sr51. With no provider configured, the run issues its report saying so.
- tm6 and ds7: with no answer, the safe default is refuse and continue (unless the contract asks to wait until its deadline), never a yes.
- tm10 relies on no clock (storage fencing only); va6 never relaunches on elapsed time. tm7: before confinement, grants and stops bound decided effects only."""

NARROW_RULE = """- Repair rule for overclaims: a statement that claims more than its mechanism or deps deliver is NARROWED to what the mechanism gives, and what falls outside is named as outside the guarantee (example: a liveness claim becomes 'messages are delivered at most once and one of unknown delivery is reported interrupted, never silently lost; starvation is bounded only within carved limits; shared provider quotas and machines are outside the guarantee'). Never extend the philosophy with a new mechanism to make a claim true: a needed mechanism becomes a spec row, and the statement claims only what holds without it."""

REPAIR10_RULES = (REPAIR9_RULES.split('\n- Settled by the owner')[0] + '\n' + NARROW_RULE + '\n- ' + SETTLED10
                  + '\n- Keep statement ids' + REPAIR9_RULES.split('\n- Keep statement ids')[1])
REPAIR10_RULES = REPAIR10_RULES.replace('so that the objections that landed (rulings and judges\' reasons given) no longer apply',
                                        'so that the DEFECTS below (each a group of landed objections with one root cause; rulings and judges\' reasons given) no longer apply')
REPAIR10_RULES = REPAIR10_RULES.replace('Objections you do not repair go to declined with the reason.',
                                        'addresses lists defect ids (K..). Defects you do not repair go to declined (oid = the defect id) with the reason.')

SHRINK10_RULES = SHRINK_RULES.split(' Settled points stay:')[0] + ' ' + SETTLED10.replace('\n', ' ') + " Return edits (full statements), spec_rows for moved detail, declined empty, new_values empty; addresses = ['budget']."


def repair10_prompt(L, defects, objs, finals, SRd):
    blocks = []
    for d in defects:
        mem = []
        for oid in d['members'][:6]:
            o, fin = objs[oid], finals[oid]
            v = next((v for v in fin['verdicts'] if v['ruling'] == fin['final']), None)
            jr = f"\n  judge: {v['reason'][:500]}\n  judge repair: {v['repair'][:300]}" if v else ''
            mem.append(f" [{oid}] {fin['final']} {fin['severity']}: {o['objection'][:900]}\n  Counterexample: {o['counterexample'][:500]}{jr}")
        more = f"\n (+{len(d['members']) - 6} more objections of the same defect)" if len(d['members']) > 6 else ''
        blocks.append(f"[{d['id']}] {d['severity']} defect in {', '.join(d['statements'])}: {d['failure']}\n" + '\n'.join(mem) + more)
    return SUB + f"""{CONTEXT}

{REPAIR10_RULES.replace('{BYTES}', str(len(view(L))))}

LEDGER:
{view(L)}

SPEC ROWS ALREADY MOVED OUT OF THE LEDGER:
{sr_index(SRd)}

DEFECTS ({len(defects)}):
""" + '\n\n'.join(blocks)


def shrink10_prompt(L, SRd, problem, max_bytes):
    return SUB + f"""{CONTEXT}

{SHRINK10_RULES.replace('{PROBLEM}', problem).replace('{MAX}', str(max_bytes))}

LEDGER:
{view(L)}

SPEC ROWS ALREADY MOVED OUT OF THE LEDGER:
{sr_index(SRd)}
"""


def budget_problems(b):
    p = []
    if b['over_caps']: p.append(f"over caps {b['over_caps']}")
    if b['over_bytes']: p.append(f"{b['bytes']} bytes, {b['over_bytes']} over")
    if b['graph']['dangling']: p.append(f"dangling deps {b['graph']['dangling']}")
    if b['unused_definitions']: p.append(f"definitions no statement uses: {b['unused_definitions']}")
    return p


def repair10(L, defects, objs, finals, rn, SRd, max_bytes, log=print):
    rep = call(repair10_prompt(L, defects, objs, finals, SRd), REPAIR9_SCHEMA).wait()
    L2, SR2, lg = apply9(L, rep, f'R{rn}', SRd)
    shrinks = []
    for i in range(4):
        problems = budget_problems(budget_check(L2, max_bytes))
        if not problems:
            break
        log(f'shrink {i + 1}: ' + '; '.join(problems))
        sh = call(shrink10_prompt(L2, SR2, '; '.join(problems), max_bytes), REPAIR9_SCHEMA).wait()
        shrinks.append(sh)
        L2, SR2, lg2 = apply9(L2, sh, f'R{rn}', SR2)
        lg += lg2
    L2['version'] = L['version'] + 1
    return rep, shrinks, L2, SR2, lg, budget_check(L2, max_bytes)


def repairs_md10(defects, objs, finals, rep, shrinks, k, rn):
    by = collections.defaultdict(list)
    for e in rep['edits']:
        for a in e['addresses']:
            by[a].append(f"{e['op']} {e['id']}")
    dec = {x['oid']: x['why'] for x in rep['declined']}
    lines = [f"# Round {rn} (attack on v{k}): defects and repairs", '',
             'Landed objections grouped by a blind clusterer into root defects; a defect\'s severity is the highest final severity of its members.', '',
             '|defect|severity|statements|failure|objections|repair|', '|---|---|---|---|---|---|']
    for d in defects:
        rp = ', '.join(by.get(d['id'], [])) or ('declined: ' + dec.get(d['id'], 'not addressed')[:160])
        lines.append(f"|{d['id']}|{d['severity']}|{', '.join(d['statements'])}|{d['failure'].replace('|', '/')}|{', '.join(d['members'])}|{rp}|")
    lines += ['', '## Edits', ''] + [f"- {e['op']} {e['id']} ({', '.join(e['addresses'])}): {e['why']}" + (f" Paid by: {e['paid_by']}" if e.get('paid_by') else '') for e in rep['edits']]
    if rep.get('spec_rows'):
        lines += ['', '## Moved to spec rows', ''] + [f"- {r['id']} {r['title']} (basis {r['basis']}): {r['text']}" for r in rep['spec_rows']]
    for i, sh in enumerate(shrinks):
        lines += ['', f'## Budget pass {i + 1}', ''] + [f"- {e['op']} {e['id']}: {e['why']}" for e in sh['edits']]
        lines += [f"- moved {r['id']} {r['title']}: {r['text']}" for r in sh.get('spec_rows', [])]
    if rep.get('new_values'):
        lines += ['', '## New values for the owner', ''] + [f"- {x['id']}: {x['question']} Options: {x['options']}" for x in rep['new_values']]
    return '\n'.join(lines) + '\n'


def full_round10(L, SRd, k, rn, decisions, frontier, log=print, pre_repair=None, res_pre=None):
    """Attack ledger vk in round rn (protocol v2), cluster landed objections into defects (two blind clusterers),
    repair per defect under the size budget. pre_repair(L, SRd) -> (L, SRd) applies hand edits (owner decisions) first."""
    rr = run_round9(L, k, rn, SRd, decisions, frontier, log=log, res_pre=res_pre)
    met, d = rr['metrics'], rr['dir']
    cl = cluster_round(L, rr['objs'], rr['finals'], f'r{rn}c')
    dc = [defect_counts(x) for x in cl]
    met.update({'defects_by_clusterer': dc, 'defects_high_max': max(x['defects_high'] for x in dc),
                'defects_medium_max': max(x['defects_medium'] for x in dc)})
    met['stop_ok_objections'] = met.pop('stop_ok')
    met['stop_ok'] = stop_ok_defects(met)
    json.dump(cl, open(os.path.join(d, 'defects.json'), 'w'), indent=1, ensure_ascii=False)
    log(f"round {rn} judged: obj={met['objections']} van={met['vantages']} L/P/F={met['lands']}/{met['partly']}/{met['fails']} "
        f"high={met['landed_high']} med={met['landed_medium']} defects={dc} acc={met.get('seed_accuracy_accepted')} stop_ok={met['stop_ok']}")
    max_bytes = len(view(L))
    Lr, SRr = pre_repair(L, SRd) if pre_repair else (L, SRd)
    defects = max(cl, key=len)  # the finer grouping drives the repair
    rep, shrinks, L2, SR2, lg, bc = repair10(Lr, defects, rr['objs'], rr['finals'], rn, SRr, max_bytes, log=log)
    json.dump(rep, open(os.path.join(d, 'repairs.json'), 'w'), indent=1, ensure_ascii=False)
    if shrinks:
        json.dump(shrinks, open(os.path.join(d, 'budget-passes.json'), 'w'), indent=1, ensure_ascii=False)
    open(os.path.join(d, 'repairs.md'), 'w').write(repairs_md10(defects, rr['objs'], rr['finals'], rep, shrinks, k, rn))
    yaml.safe_dump(L2, open(os.path.join(d, f'ledger-v{k + 1}.yaml'), 'w'), sort_keys=False, allow_unicode=True, width=200)
    json.dump({x: list(v) for x, v in SR2.items()}, open(os.path.join(d, f'spec-rows-v{k + 1}.json'), 'w'), indent=1, ensure_ascii=False)
    met.update({'ledger_after_view_bytes': bc['bytes'], 'statements_after': len(L2['statements']), 'budget_after': bc,
                'edits': len(rep['edits']), 'spec_rows_added': len(SR2) - len(SRd), 'declined': len(rep['declined'])})
    json.dump(met, open(os.path.join(d, 'metrics.json'), 'w'), indent=1)
    log(f"round {rn} repaired: {len(rep['edits'])} edits, {len(SR2) - len(SRd)} spec rows, view {bc['bytes']} (max {max_bytes}), "
        f"counts {bc['counts']}, over {bc['over_caps']} {bc['over_bytes']}")
    return rr, cl, rep, L2, SR2
