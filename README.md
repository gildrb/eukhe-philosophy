# eukhe-philosophy

Working repository for Eukhe's PHILOSOPHY.md. The philosophy is kept as a ledger of numbered statements (definitions, axioms, premises, theorems, design consequences, practices), attacked in rounds by blind reviewers and repaired until the attacks stop landing. Specs follow the philosophy; laws follow the specs. Nothing here ships until the owner moves it into Eukhe.

## Aim

Eukhe gets more valuable as models get more capable, ideally more than proportionally: each guarantee lets more work be delegated without a human present, and that work is multiplied by capability. Every statement carries how its value scales with capability: FALLS, CONSTANT, LINEAR or SUPERLINEAR, with the argument. Statements that fall are practices for current models and stay out of the principles.

## Layout

- `ledger/ledger.yaml`, `ledger/ledger.md`: the current ledger.
- `rounds/NN-<phase>/`: one directory per phase: objections, verdicts, repairs, term audit, `metrics.json`.
- `frontier.md`: what becomes scarce or valuable when capable agents are abundant, beyond time and money.
- `proposed/PHILOSOPHY.md`: candidate text written from the ledger.
- `decisions.md`: decisions only the owner makes, with options, consequences and a recommendation.
- `OPEN-DEFECTS.md`: high defects of rounds 18-22 not fully answered by the final ledger, each with its fix or the owner decision it needs.
- `PILLARS-MAP.md`: each pillar of the text, traced to ledger statements, Eukhe requirement rows, laws and code, with status (`scripts/pillars_map.py`).
- `backlog.md`: medium defects left in the final ledger, ranked, each with its objections, the statement and a proposed narrowing.
- `build-plan.md`: every design consequence against Eukhe today, with an order.
- `designs/`: worked design problems (`default-limits.md`: decision 1).
- `rounds/calibration/`: seeds, protocol v2 re-judging of rounds 1-6, reverted repairs.
- `rounds/reader-test/`: blind comprehension test of `proposed/PHILOSOPHY.md`.
- `spec-gaps.md`: statements without a spec, specs without a statement, requirements without a law.
- `sources/`: research material (quotes, analysis). Not shipped.
- `METHOD.md`: the exact prompts and the procedure.
- `scripts/check_names.sh`: fails when shipped text names a person, company or other product.

## Method

1. Extract: the philosophy as atomic statements with tags, dependencies, falsifiers and spec links.
2. Generate: fresh reviewers from different vantages derive dimensions that rise in value with capability; each candidate is attacked and judged before it enters the ledger.
3. Attack: fresh blind reviewers, one role each, see only the ledger and the spec index.
4. Judge: two fresh judges per objection, blind to its author; a third on disagreement. LANDS or PARTLY changes the ledger.
5. Repair minimally; new values become axioms and go to `decisions.md`.

Stop rule M1 (rounds 16+, owner): two consecutive rounds in which no distinct high-severity defect lands (landed objections grouped by root defect by two blind clusterers; the higher count counts), each with at least 100 objections from at least 12 vantages, under seed accuracy of at least 85 %; cap: round 21. Medium defects are no stop condition; they go to `backlog.md`. Rounds 10-15 ran under the earlier rule (also at most 3 distinct medium defects), which was not met.

## Another round

`METHOD.md` lists the prompts and the order of calls. Every round writes `rounds/NN-attack-vK/` and a new `ledger/ledger.yaml`:

Protocol v2 runs from a Python session that provides `completion(prompt, model, schema)`: load `scripts/v2/lib.py`, `lib2.py`, `lib4.py`, `pool.py`, `lib6.py`, `lib7.py`, `lib8.py` in that order, then `full_round16(ledger, spec_rows, version, round, decisions, frontier)`, which attacks, judges, clusters defects and repairs high defects by narrowing under the size budget; `backlog_build` and `backlog_md` write `backlog.md`; the commit follows `METHOD.md`. Reader test: `scripts/v2/reader.py`. Before committing: `scripts/check_names.sh`.

## Metric curve

Protocol v2 (calibrated judges, `METHOD.md`); rounds 1-6 re-judged against the ledger each attacked (`rounds/calibration/`). Landed = LANDS or PARTLY. Distinct defects (rounds 9+): landed objections grouped by root defect by blind clusterers (`rounds/calibration/clusterer-round9.md`); a defect's severity is its members' highest; two clusterers per round, shown A / B (round 9: three calibration runs).

|round|ledger|objections|vantages|LANDS|PARTLY|FAILS|landed high|landed medium|distinct defects high|distinct defects medium|seed accuracy (all / accepted)|invalid seeds rejected|judge agreement (kappa)|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|1|v0|80|8|42|38|0|38|42|–|–|0.87 / 0.93|0.95|0.71 (0.43)|
|2|v1|88|8|33|40|15|26|45|–|–|0.75 / 0.90|0.87|0.77 (0.64)|
|3|v2|80|8|23|48|9|18|49|–|–|0.93 / 0.95|1.00|0.80 (0.65)|
|4|v3|80|8|24|46|10|19|47|–|–|0.78 / 0.92|0.90|0.78 (0.60)|
|5|v4|80|8|19|47|14|9|54|–|–|0.80 / 0.94|0.87|0.78 (0.60)|
|6|v5|80|8|22|47|11|9|55|–|–|0.89 / 0.92|1.00|0.81 (0.67)|
|7|v6r|150|17|44|66|40|6|94|–|–|0.91 / 0.94|1.00|0.84 (0.75)|
|8|v7|140|16|47|57|36|19|69|–|–|0.73 / 0.91|0.84|0.85 (0.77)|
|9|v9|156|17|28|68|60|15|68|7 / 7 / 7|47 / 44 / 43|0.85 / 0.96|0.92|0.82 (0.71)|
|10|v10|154|17|33|55|66|14|53|7 / 7|40 / 39|0.89 / 0.92|1.00|0.80 (0.69)|
|11|v11|154|17|27|58|69|19|51|7 / 7|39 / 39|0.89 / 0.94|0.97|0.81 (0.70)|
|12|v12|149|17|13|50|86|4|45|3 / 3|38 / 39|0.81 / 0.91|0.91|0.78 (0.60)|
|13|v13|136|15|12|46|78|3|42|3 / 3|34 / 33|0.76 / 0.92|0.85|0.82 (0.66)|
|14|v14|150|17|7|54|89|3|40|1 / 1|33 / 33|0.85 / 0.94|0.95|0.79 (0.60)|
|15|v15|148|17|11|47|90|3|44|3 / 3|37 / 37|0.79 / 0.89|0.95|0.84 (0.71)|
|16|v16|152|17|15|35|102|5|32|4 / 4|20 / 20|0.91 / 0.95|1.00|0.80 (0.62)|
|17|v17|154|17|13|40|101|3|38|2 / 2|27 / 27|0.84 / 0.95|0.87|0.86 (0.73)|
|18|v18|144|16|13|44|87|7|37|5 / 5|27 / 27|0.96 / 0.97|1.00|0.82 (0.68)|
|19|v19|146|16|14|48|84|7|46|6 / 6|34 / 34|0.83 / 0.91|1.00|0.84 (0.70)|
|20|v20|153|17|12|40|101|3|36|2 / 2|29 / 29|0.91 / 0.92|1.00|0.81 (0.64)|
|21|v21|146|16|10|44|92|0|48|0 / 0|41 / 41|0.82 / 0.93|0.89|0.81 (0.64)|
|22|v21|145|16|14|38|93|2|39|2 / 2|30 / 30|0.90 / 0.95|1.00|0.78 (0.59)|

Ledger size (view read by attackers and judges): v6r 66 KB, v8 97 KB (125 statements), v9 66 KB (62 statements, after consolidation and five support audits, `rounds/10-consolidate-v8/`), v10 66 KB (64 statements), v16 64 KB (60 statements: 12 theorems, 13 premises, 8 values; 191 spec rows in `spec-rows.md`).

- Protocol v1 judges ruled FAILS on 6 of 488; on the v6 seed set they rejected 67 % of known-invalid objections. Under v2, 59 of 488 fail; 18 repairs made for failed objections were reverted (`rounds/calibration/report.md`).
- Stop rule not met after the six-round cap (rounds 10-15). Distinct high defects fell from 7 to 1 (round 14) and 3 (round 15); distinct medium defects stayed between 33 and 40 per round, against the rule's 3.
- Rounds 10+ repair per defect and narrow overclaims to what the mechanism gives; a needed mechanism becomes a spec row. The size budget held in every round; detail moved to spec rows instead (45 rows after round 9, 191 after round 15).
- Round 10's repair carries the owner's base-grant decision (D1a in `decisions.md`); round 11's carries a hand edit: the duplicate top-level bet block was deleted, since the repairer edits only statements.
- No statement but the attention pillar carries SUPERLINEAR. tm6 and ds7 carry it against a gated design (gate decisions per contract grow with work per contract, pm1, at a fixed answer rate, pm19); against the unguarded arm no premise delivers it. The bet is stated apart (`bet` in the ledger) with its measurement (ds13) and a dated falsifier.
- Rounds 18-21 (stop rule M1, cap 21): distinct high defects 5, 6, 2, 0; M1 not met at the cap. Round 22, run past the cap at the owner's request on the unchanged v21, found 2 (repaired: v22). The red-team vantage, then its loophole substitute, was refused by the provider from round 18 on (16 vantages in rounds 18, 19, 21, 22).
- v23 (owner decision D23, applied by hand, not attacked yet): attention is the first pillar. New premise pm19 (answer rate); tm6 and ds7 rewritten (no run state waits on a person, no demand during a run, work left continues); va6, tm10 (crash settled by the harness), va8, tm5, df3, df5, tm11, tm12, ds6, ds8 aligned; the spec rows D23 lists retired or rewritten, sr216-sr219 added.
- Round 9: the minimalist ran (its round-8 output had failed JSON parsing; `scripts/v2/lib6.py` recovers objection objects from the raw reply); the red-team vantage is run as loophole analysis, since the provider refused the red-team prompt three times.
