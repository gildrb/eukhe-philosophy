# A3: re-judge rounds 1-6 under protocol v2 against the ledger each was raised on.
def rejudge_round(r, per=15, log=print):
    L = Ls[r - 1]
    seeds = SEEDS[r - 1]
    reals = {}
    for o in OLD[r]:
        reals[o['oid']] = {k: o[k] for k in ('ids', 'kind', 'severity', 'objection', 'counterexample', 'repair')}
    judg, recs = judge_all(L, SPEC_OLD, reals, seeds, f'rj{r}', per=per, log=log)
    finals, recs3 = settle(judg, reals, L, SPEC_OLD, seeds, f'rj{r}', log=log)
    recs_all = recs + recs3
    stats = calib_stats(recs_all, {o: v['verdicts'][:2] for o, v in finals.items()})
    cnt = counts(finals)
    old = collections.Counter(o['final'] for o in OLD[r])
    trans = collections.Counter((o['final'], finals[o['oid']]['final']) for o in OLD[r])
    met = {'round': r, 'ledger': f'v{r - 1}', **cnt, **stats,
           'protocol_v1': {'lands': old['LANDS'], 'partly': old['PARTLY'], 'fails': old['FAILS']},
           'v1_to_v2': {f'{a}->{b}': n for (a, b), n in sorted(trans.items())}}
    d = os.path.join(R, f'rounds/calibration/rejudge-round{r}')
    os.makedirs(d, exist_ok=True)
    out = [{'oid': oid, 'v1_final': next(o['final'] for o in OLD[r] if o['oid'] == oid), 'final': f['final'],
            'final_severity': f['severity'], 'verdicts': f['verdicts']} for oid, f in finals.items()]
    json.dump(out, open(os.path.join(d, 'verdicts.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump([{k2: v for k2, v in x.items() if k2 != 'rulings'} for x in recs_all], open(os.path.join(d, 'batches.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump(met, open(os.path.join(d, 'metrics.json'), 'w'), indent=1)
    log(f"round {r}: {cnt} acc={stats['seed_accuracy_all_attempts']} inv={stats['invalid_seed_rejection_all_attempts']} agree={stats['agreement_j1_j2']} discarded={stats['batches_discarded']}/{stats['batches_run']}")
    return {'finals': finals, 'records': recs_all, 'metrics': met}
