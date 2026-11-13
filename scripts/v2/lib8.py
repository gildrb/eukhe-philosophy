# Rounds 16+: owner stop rule M1 (no distinct high defect in two consecutive rounds; medium defects go to backlog.md),
# owner decisions D17 and D18 settled, repairs address high defects only and only narrow.
# Load after lib.py, lib2.py, lib4.py, pool.py, lib6.py, lib7.py and the v9 setup (view, spec9, SR).

# Owner decision D1 re-settled after round 16 ("until finished" by default, limits opt-in) replaces SETTLED10's first
# bullet from round 17 on; round 16's repair ran with SETTLED10's first bullet (D1 = 1f) unchanged.
D1_1F = SETTLED10.split('\n')[1]
assert D1_1F.startswith('- va8, df5 and ds2: an unset limit takes the standing profile')
D1_UNTIL_FINISHED = ("- va8, df5 and ds2 (owner decision D1, until finished): an unset limit is unlimited by the shipped default, recorded and shown with "
                     "that source ('until finished, shipped default'), never silently; limits are an opt-in standing profile the principal turns on "
                     "(a plan reserve of each provider quota window, work backstops per kind of run); a limit the principal sets always applies; the "
                     "report states when a run had no limits; no refused or held message; no question before starting. Unset grants and the "
                     "irreversible allowance take the shipped default grants for that kind of run" + D1_1F.split('for that kind of run', 2)[2]
                     .replace(', recorded the same way:', ", recorded as 'shipped default, not set by the principal':", 1))
SETTLED16 = SETTLED10.replace(D1_1F, D1_UNTIL_FINISHED) + """
- tm8, ds2 (owner decision D17): the interactive shipped default declares the work scope unobserved by outside processes until acceptance, so in-scope writes are reversible from the held snapshot, the report's first line naming the shipped default as the declaration's setter; other kinds of run make no such declaration unless the principal sets one.
- ds2, tm11 (owner decision D18): under the interactive shipped default the configured provider is granted the highest mark, so model requests continue after shell calls; other kinds of run get no such grant unless the principal grants it."""

NARROW16 = """- Every edit NARROWS: it removes or weakens a claim, or names what falls outside a guarantee. Never add a mechanism, a new guarantee, or a condition that widens what a statement promises; a needed mechanism becomes a spec row and the statement claims only what holds without it.
- Only the HIGH defects below are repaired. Do not touch statements for any other reason."""

REPAIR16_RULES = (REPAIR10_RULES.replace(SETTLED10, SETTLED16)
                  .replace('\n- Keep statement ids', '\n' + NARROW16 + '\n- Keep statement ids', 1))
assert SETTLED16 in REPAIR16_RULES and NARROW16 in REPAIR16_RULES
SHRINK16_RULES = SHRINK_RULES.split(' Settled points stay:')[0] + ' ' + SETTLED16.replace('\n', ' ') + " Return edits (full statements), spec_rows for moved detail, declined empty, new_values empty; addresses = ['budget']."


def stop_ok_m1(met):
    return (met['defects_high_max'] == 0 and met['objections'] >= 100 and met['vantages'] >= 12
            and met.get('seed_accuracy_accepted', 0) >= 0.85)


def repair16(L, defects, objs, finals, rn, SRd, max_bytes, log=print):
    p = repair10_prompt(L, defects, objs, finals, SRd).replace(REPAIR10_RULES.replace('{BYTES}', str(len(view(L)))),
                                                               REPAIR16_RULES.replace('{BYTES}', str(len(view(L)))))
    assert NARROW16 in p
    rep = call(p, REPAIR9_SCHEMA).wait()
    L2, SR2, lg = apply9(L, rep, f'R{rn}', SRd)
    shrinks = []
    for i in range(4):
        problems = budget_problems(budget_check(L2, max_bytes))
        if not problems:
            break
        log(f'shrink {i + 1}: ' + '; '.join(problems))
        sp = shrink10_prompt(L2, SR2, '; '.join(problems), max_bytes).replace(
            SHRINK10_RULES.replace('{PROBLEM}', '; '.join(problems)).replace('{MAX}', str(max_bytes)),
            SHRINK16_RULES.replace('{PROBLEM}', '; '.join(problems)).replace('{MAX}', str(max_bytes)))
        sh = call(sp, REPAIR9_SCHEMA).wait()
        shrinks.append(sh)
        L2, SR2, lg2 = apply9(L2, sh, f'R{rn}', SR2)
        lg += lg2
    L2['version'] = L['version'] + 1
    return rep, shrinks, L2, SR2, lg, budget_check(L2, max_bytes)


def full_round16(L, SRd, k, rn, decisions, frontier, log=print, resume=False):
    """Attack ledger vk in round rn (protocol v2), cluster landed objections (two blind clusterers), stop rule M1.
    High defects (finer grouping) are repaired by narrowing under the size budget; with none, the ledger is unchanged."""
    if resume:  # judging and clustering already saved (the session running the round was lost before the repair)
        d = os.path.join(R, f'rounds/{rn + 2:02d}-attack-v{k}')
        objs = json.load(open(os.path.join(d, 'objections.json')))
        finals = {v['oid']: {'final': v['final'], 'severity': v['final_severity'], 'verdicts': v['verdicts']}
                  for v in json.load(open(os.path.join(d, 'verdicts.json')))}
        rr = {'dir': d, 'objs': objs, 'finals': finals, 'metrics': json.load(open(os.path.join(d, 'metrics.json')))}
        cl = json.load(open(os.path.join(d, 'defects.json')))
        log(f'round {rn} resumed from saved judging and clustering')
    else:
        rr = run_round9(L, k, rn, SRd, decisions, frontier, log=log)
        cl = cluster_round(L, rr['objs'], rr['finals'], f'r{rn}c')
    met, d = rr['metrics'], rr['dir']
    dc = [defect_counts(x) for x in cl]
    met.update({'defects_by_clusterer': dc, 'defects_high_max': max(x['defects_high'] for x in dc),
                'defects_medium_max': max(x['defects_medium'] for x in dc)})
    met['stop_ok_objections'] = met.pop('stop_ok')
    met['stop_ok_r10'] = stop_ok_defects(met)
    met['stop_ok'] = stop_ok_m1(met)
    json.dump(cl, open(os.path.join(d, 'defects.json'), 'w'), indent=1, ensure_ascii=False)
    log(f"round {rn} judged: obj={met['objections']} van={met['vantages']} L/P/F={met['lands']}/{met['partly']}/{met['fails']} "
        f"high={met['landed_high']} med={met['landed_medium']} defects={dc} acc={met.get('seed_accuracy_accepted')} stop_ok={met['stop_ok']}")
    max_bytes = len(view(L))
    fine = max(cl, key=len)
    highs = [x for x in fine if x['severity'] == 'high']
    if not highs:
        L2, SR2, rep, shrinks, bc = L, SRd, {'edits': [], 'spec_rows': [], 'declined': [], 'new_values': []}, [], budget_check(L, max_bytes)
        open(os.path.join(d, 'repairs.md'), 'w').write(
            f"# Round {rn} (attack on v{k}): no high defect\n\nNo distinct high defect in either grouping; the ledger is unchanged (v{k}). "
            f"Medium defects are not repaired (stop rule M1); they feed `backlog.md`.\n")
    else:
        rep, shrinks, L2, SR2, lg, bc = repair16(L, highs, rr['objs'], rr['finals'], rn, SRd, max_bytes, log=log)
        json.dump(rep, open(os.path.join(d, 'repairs.json'), 'w'), indent=1, ensure_ascii=False)
        if shrinks:
            json.dump(shrinks, open(os.path.join(d, 'budget-passes.json'), 'w'), indent=1, ensure_ascii=False)
        open(os.path.join(d, 'repairs.md'), 'w').write(repairs_md10(highs, rr['objs'], rr['finals'], rep, shrinks, k, rn)
                                                       + "\nOnly high defects are repaired (stop rule M1); medium defects feed `backlog.md`.\n")
        yaml.safe_dump(L2, open(os.path.join(d, f'ledger-v{k + 1}.yaml'), 'w'), sort_keys=False, allow_unicode=True, width=200)
        json.dump({x: list(v) for x, v in SR2.items()}, open(os.path.join(d, f'spec-rows-v{k + 1}.json'), 'w'), indent=1, ensure_ascii=False)
    met.update({'ledger_after': f"v{L2['version']}", 'ledger_after_view_bytes': bc['bytes'], 'statements_after': len(L2['statements']),
                'budget_after': bc, 'edits': len(rep['edits']), 'spec_rows_added': len(set(SR2) - set(SRd)), 'declined': len(rep['declined'])})
    json.dump(met, open(os.path.join(d, 'metrics.json'), 'w'), indent=1)
    log(f"round {rn} repaired: {len(rep['edits'])} edits, {len(set(SR2) - set(SRd))} spec rows, view {bc['bytes']} (max {max_bytes}), "
        f"counts {bc['counts']}, over {bc['over_caps']} {bc['over_bytes']}")
    return rr, cl, rep, L2, SR2


# ---------------------------------------------------------------- backlog of medium defects
NARROWING_SCHEMA = {"type": "object", "properties": {"items": {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "string"}, "clause": {"type": "string"}, "narrowing": {"type": "string"}},
    "required": ["id", "clause", "narrowing"]}}}, "required": ["items"]}

NARROWING_RULES = """For each defect below (a group of objections that landed against the ledger), propose the narrowest repair: quote the clause at fault verbatim (clause), and give its replacement (narrowing) that removes or weakens the claim, or names what falls outside the guarantee, so that the objections no longer apply. Never add a mechanism, a new guarantee or a widening condition; if the defect needs a mechanism, the narrowing states the claim without it and names the mechanism as a spec row to write. Keep each narrowing no longer than the clause it replaces plus 120 characters. Settled by the owner, never narrowed away:
""" + SETTLED16


def backlog_build(L, rounds, salt='backlog'):
    """rounds: list of (rn, objs, finals) attacking ledger L. Clusters the landed medium objections of all of them
    (two blind clusterers, the finer grouping kept), ranks defects and asks one call for a proposed narrowing each."""
    objs, fins = {}, {}
    for rn, o, f in rounds:
        for oid, fin in f.items():
            if fin['final'] in ('LANDS', 'PARTLY') and fin['severity'] == 'medium':
                objs[f'r{rn}:{oid}'] = o[oid]
                fins[f'r{rn}:{oid}'] = fin
    cl = cluster_round(L, objs, fins, salt)
    fine = max(cl, key=len)
    for x in fine:
        x['rounds'] = sorted({m.split(':')[0] for m in x['members']})
        x['vantages'] = sorted({objs[m]['role'] for m in x['members']})
    fine.sort(key=lambda x: (-len(x['rounds']), -len(x['members']), -len(x['vantages'])))
    for i, x in enumerate(fine):
        x['id'] = f'B{i + 1}'
    blocks = []
    for x in fine:
        mem = '\n'.join(f" [{m}] {objs[m]['objection'][:700]}\n  Counterexample: {objs[m]['counterexample'][:400]}" for m in x['members'][:5])
        blocks.append(f"[{x['id']}] defect in {', '.join(x['statements'])}: {x['failure']}\n{mem}")
    p = SUB + f"""{CONTEXT}

{NARROWING_RULES}

LEDGER:
{view(L)}

DEFECTS ({len(fine)}):
""" + '\n\n'.join(blocks)
    res = call(p, NARROWING_SCHEMA).wait()
    nar = {it['id']: it for it in res.get('items', [])}
    for x in fine:
        x['clause'] = nar.get(x['id'], {}).get('clause', '')
        x['narrowing'] = nar.get(x['id'], {}).get('narrowing', '')
    return {'groupings': cl, 'counts': [defect_counts(c) for c in cl], 'backlog': fine, 'objs': objs, 'finals': fins}


def backlog_md(B, L, rounds_label):
    S = {s['id']: s for s in L['statements']}
    c = B['counts']
    out = ['# Backlog of medium defects', '',
           f"Ledger v{L['version']}, {rounds_label}. Stop rule M1 (`decisions.md`): medium defects are no stop condition; they are listed here, ranked, "
           'for the owner to take up. Landed medium objections of those rounds were grouped by root defect by two blind clusterers '
           f"({c[0]['defects']} and {c[1]['defects']} defects); the finer grouping is kept. Rank: number of rounds the defect landed in, then objections, then vantages. "
           'Each proposed narrowing comes from one fresh call under the narrowing rule (`scripts/v2/lib8.py`, `NARROWING_RULES`); none is applied to the ledger.', '']
    for x in B['backlog']:
        out += [f"## {x['id']}. {', '.join(x['statements']) or '(unassigned)'}: {x['failure']}", '',
                f"Rounds {', '.join(r[1:] for r in x['rounds'])}; {len(x['members'])} objections from {len(x['vantages'])} vantages ({', '.join(x['vantages'])}).", '']
        for sid in x['statements']:
            if sid in S:
                out += [f"**{sid}** ({S[sid]['tag']}): {S[sid]['text']}", '']
        out += ['Objections:', '']
        for m in x['members']:
            o, f = B['objs'][m], B['finals'][m]
            out.append(f"- {m} ({o['role']}, {f['final']}): {o['objection'].strip()} *Counterexample:* {o['counterexample'].strip()}")
        out += ['', f"Clause: \"{x['clause']}\"", '', f"Proposed narrowing: \"{x['narrowing']}\"", '']
    return '\n'.join(out)
