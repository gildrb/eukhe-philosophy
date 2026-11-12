# Round driver for rounds 7+.
def run_attack_round(L, k, decisions, frontier, log=print):
    """k: ledger version attacked. Returns dict with objs, finals, records, metrics, seeds."""
    rn = k + 1  # round number (v6 -> round 7)
    d = os.path.join(R, f'rounds/{rn + 1:02d}-attack-v{k}')
    os.makedirs(d, exist_ok=True)
    # attacks and seeds concurrently: start attack handles, then generate seeds (blocks), then collect attacks
    ah = {r: call(attack_prompt2(r, L, SPEC_NEW, 9), ATTACK_SCHEMA2) for r in ROLES2}
    ah['dimensions'] = call(dims_prompt(L, decisions, frontier, 12), ATTACK_SCHEMA2)
    seeds = make_seeds(L, k, n_valid=16, n_invalid=20, n_border=12)
    json.dump(seeds, open(os.path.join(R, f'rounds/calibration/seeds-v{k}.json'), 'w'), indent=1, ensure_ascii=False)
    log(f'seeds v{k}: ' + str(collections.Counter((s['class'], s['kept']) for s in seeds)))
    res = wait_all(ah)
    objs = {}
    n = 0
    for r, x in res.items():
        if '_error' in x:
            log(f'attack error {r}'); continue
        for o in x.get('objections', []):
            n += 1
            o = dict(o); o['role'] = r
            objs[f"{r[:3].upper()}{n:03d}"] = o
    json.dump(objs, open(os.path.join(d, 'objections.json'), 'w'), indent=1, ensure_ascii=False)
    log(f'round {rn}: {len(objs)} objections from {len(set(o["role"] for o in objs.values()))} vantages')
    judg, recs = judge_all(L, SPEC_NEW, objs, seeds, f'r{rn}', log=None)
    finals, recs3 = settle(judg, objs, L, SPEC_NEW, seeds, f'r{rn}', log=None)
    recs_all = recs + recs3
    stats = calib_stats(recs_all, {o: v['verdicts'][:2] for o, v in finals.items()})
    cnt = counts(finals)
    roles_landed = collections.Counter(objs[o]['role'] for o, f in finals.items() if f['final'] in ('LANDS', 'PARTLY'))
    met = {'round': rn, 'ledger': f'v{k}', 'vantages': len(set(o['role'] for o in objs.values())), **cnt, **stats,
           'landed_by_vantage': dict(roles_landed)}
    out = [{'oid': oid, **objs[oid], 'final': f['final'], 'final_severity': f['severity'], 'verdicts': f['verdicts']}
           for oid, f in finals.items()]
    json.dump(out, open(os.path.join(d, 'verdicts.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump([{k2: v for k2, v in r.items() if k2 != 'rulings'} for r in recs_all], open(os.path.join(d, 'batches.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump(met, open(os.path.join(d, 'metrics.json'), 'w'), indent=1)
    return {'dir': d, 'objs': objs, 'finals': finals, 'records': recs_all, 'metrics': met, 'seeds': seeds}


def stop_ok(met):
    return met['landed_high'] == 0 and met['landed_medium'] <= 3 and met['objections'] >= 100 and met['vantages'] >= 12


def do_repair(L, rr, k):
    landed = {oid: (rr['objs'][oid], f) for oid, f in rr['finals'].items() if f['final'] in ('LANDS', 'PARTLY')}
    rep = call(repair_prompt(L, landed), REPAIR_SCHEMA).wait()
    L2, lg, dangling = apply_repairs(L, rep, f'R{k + 1}')
    L2['version'] = k + 1
    return rep, L2, lg, dangling


def repairs_md(rr, rep, k):
    by = collections.defaultdict(list)
    for e in rep['edits']:
        for a in e['addresses']:
            by[a].append(f"{e['op']} {e['id']}")
    dec = {x['oid']: x['why'] for x in rep['declined']}
    lines = [f"# Round {k + 1} (attack on v{k}): repairs", '', '|objection|vantage|ruling|severity|attacks|repair|', '|---|---|---|---|---|---|']
    for oid, f in rr['finals'].items():
        if f['final'] not in ('LANDS', 'PARTLY'):
            continue
        o = rr['objs'][oid]
        rp = ', '.join(by.get(oid, [])) or ('declined: ' + dec.get(oid, 'not addressed')[:160])
        lines.append(f"|{oid}|{o['role']}|{f['final']}|{f['severity']}|{', '.join(o['ids'])}|{rp}|")
    lines += ['', '## Edits', ''] + [f"- {e['op']} {e['id']} ({', '.join(e['addresses'])}): {e['why']}" for e in rep['edits']]
    if rep.get('new_values'):
        lines += ['', '## New values for the owner', ''] + [f"- {x['id']}: {x['question']} Options: {x['options']}" for x in rep['new_values']]
    return '\n'.join(lines) + '\n'
