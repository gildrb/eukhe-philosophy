# eukhe-philosophy

Working repository for Eukhe's PHILOSOPHY.md. The philosophy is kept as a ledger of numbered statements (definitions, axioms, premises, theorems, design consequences, practices), attacked in rounds by blind reviewers and repaired until the attacks stop landing. Specs follow the philosophy; laws follow the specs. Nothing here ships until the owner moves it into Eukhe.

## Aim

Eukhe gets more valuable as models get more capable, ideally more than proportionally: each guarantee lets more work be delegated without a human present, and that work is multiplied by capability. Every statement carries how its value scales with capability: FALLS, CONSTANT, LINEAR or SUPERLINEAR, with the argument. Statements that fall are practices for current models and stay out of the principles.

## Layout

- `ledger/ledger.yaml`, `ledger/ledger.md`: the current ledger.
- `rounds/NN-<phase>/`: one directory per phase: objections, verdicts, repairs, term audit, `metrics.json`.
- `frontier.md`: what becomes scarce or valuable when capable agents are abundant, beyond time and money.
- `proposed/PHILOSOPHY.md`: candidate text written from the ledger.
- `decisions.md`: axioms and bets only the owner decides.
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

Stop rule: two consecutive rounds with no landed objection above low severity, or six attack rounds.

## Another round

`METHOD.md` lists the prompts and the order of calls. Every round writes `rounds/NN-attack-vK/` and a new `ledger/ledger.yaml`.

## Metric curve

See `rounds/*/metrics.json`; the table is in `ledger/ledger.md`.
