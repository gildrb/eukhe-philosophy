# Method

Procedure and exact prompts. `scripts/rounds.py` holds the code that produced every round; the prompts below are generated from it (`python3 scripts/rounds.py --print-prompts`).

## Calls

- Every reviewer is a fresh, stateless model call with no tools and no history (a strong model; the same model for every role). It sees only what its prompt contains.
- Attackers see the ledger view (statements with id, tag, text, deps, motivation, derivation, skeleton, falsifier, scaling, spec, status) and the spec index. Never the prose, the owner's opinion, earlier rounds or verdicts.
- Judges see the same ledger view, the spec index and one objection, without its author or role.

## Round

1. Run every attacker role in parallel (`ROLES`), plus any objections from `sources/` mapped to statement ids.
2. Run two judges per objection. When their rulings differ, a third judge rules; the majority stands, and three different rulings give PARTLY. Severity: the median of the severities given with the final ruling.
3. Run two blind term audits (`TERM_PROMPT`); the count of ambiguous terms is the metric.
4. Repair the ledger: every LANDS or PARTLY objection gets a repair, recorded in the statement's `src` as `R<round>:<objection id>`; `repairs.md` maps every objection to the statements that carry its repair. A new value is an AXIOM and goes to `decisions.md`.
5. Compute the graph metrics (`graph_metrics`): theorems or designs without deps, designs without spec or with status gap, dependency cycles, spec pillars no statement cites, premises without falsifier.
6. Write `rounds/NN-attack-vK/` (objections.json, verdicts.json, term-audit.json, repairs.md, ledger-vK+1.yaml, metrics.json) and commit `round N: ...`.

## Stop rule

Two consecutive rounds with no landed objection above low severity, or six attack rounds.

## Generative phase

Nine vantages (`VANTAGES`) each derive up to seven dimensions whose value rises with capability. The candidates are merged by hand into `CANDIDATES`; each gets one blind refuter and two blind judges (KEEP, SHARPEN, MERGE, REJECT). Survivors enter the ledger and are attacked like every other statement.

## Before committing `proposed/`

```
scripts/check_names.sh
```

It fails on any personal, company or other product name in `proposed/`, `ledger/ledger.md` and `frontier.md`, and lists every use of Bend for review: Bend appears only where the text states what Eukhe is built with.

## Prompts
