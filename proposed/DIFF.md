# proposed/PHILOSOPHY.md: ledger v8 text against the v6 candidate

Size: 8998 bytes (v6 candidate: 13241). Conditions cut from the text stay in the ledger under the ids cited beside each passage.

## Traceability

|Passage|Cited in text|Rests also on (uncited)|
|---|---|---|
|Definitions|def01, def19a, def02, def03, def04, def07, def19, def05, def06, def06a, def14, de20, de21, def08, def09, def10a, def29a, def12, def11|def14a, def25a, def21b, de29b, def12a|
|Values 1-7|ax01, ax02, ax03, ax04, ax06, pr17, ax07, ax09|def07a, ax04a; ax05 and ax08 are rules of the ledger itself|
|Bets 1-9|pr01, pr18, pr02a, pr02c, pr02b, pr03a, pr03b, pr04, pr06, pr05, pr10, pr07, pr08, pr09, pr19, pr13, pr16, pr14, pr15, pr11a, pr11b, pr11c|falsifiers with dates in each id|
|1 Scope|th19, th02|de20, de21, def29a, def21b, de29b, pr15, de16|
|2 Multiplier|th12, pr14, de27|def20|
|3 Limits|th03, de28, def15, de01, de22, th20|de31d, th29c, th11|
|4 Sound report|th04, th18, def10|th17, de04|
|5 Checks|th05, th24c, th25c, th14|de03, de05, de30, def13, def16, def17|
|6 Attention|th06, de09, de25, th21|de23, de33d, de31a|
|7 Authority|th07, th11|de06, de07, de13|
|8 Irreversible|th08, th26c, th28c|th27c, de08|
|9 Data|de12|ax09, th25c|
|10 Record|th09, th10|ax07, de10, de11, th17, th23, def14a|
|11 Wrong goal|th15, de14||
|12 Core|th16, th13, de15|de16, de17, de19, de24|
|Scaling|def20, pr01, scaling field of each id||
|Practices|def18, pc01, pc02, pc03, pc05, de18, pr12||

## Changed

- Structure: Definitions, Assumptions (values; bets), Statements each with *Does:*; ledger ids inline. Why: each claim traceable; conditions live once, in the ledger.
- Size cut from 13 KB to 9 KB. Why: conditions moved to the ledger by id instead of restated.
- Definitions added: core, worker, confinement, isolation, trusted base as its own term, decision apart from attention (def11). Why: used before definition, or used in two senses (round 8 HOS121, DIM139).
- Agent acts on model outputs (was "a producer's outputs"). Why: def02 v8.
- Competence at fixed wall-clock time, best over token budgets (was fixed tokens and time). Why: def12 v8 (round 8 AGI011, HIS054).
- Label: precedence failed, unverified, "checks passed" with qualifiers, verified (was a first-match list with one qualifier). Why: def10a, def29a.
- Allowance and gaming dropped as defined terms. Why: each now used once, in plain words, with its id (th26c, de09; def13).
- Value 4 shortened; the limit-trade sentence moves to ax04a. Why: ax04 split in v8.
- Value 5 joins ax06 and pr17. Why: pr17 is an axiom in v8 (owner question pr17 open).
- Bets: each cites its id, where its dated falsifier is; adds pr10, pr14, pr15, pr16, pr19; gaming bet states the 0.1% floor. Why: assumption needs a refutation test by reference.
- Multiplier now statement 2, formula on one display line, each symbol defined once; condition includes a0 and a1. Why: th12, pr14 v8 (round 8 LOG004, FOR092).
- Dropped "M rises with competence while..." and "if competence stalls, M stays above 1". Why: th12 v8 makes the rise measured, no premise gives it; added M < 1/ρ (MAT069).
- k defined as "decisions setting terms". Why: k is undefined in ledger v8; reading taken from de27's trigger "a term set at acceptance" and pr14's falsifier [INFERENCE]; ledger gap to close.
- Scope now statement 1, with status (no confinement, isolation partial). Why: precondition of every other guarantee; status stated as plainly as features.
- Limits per decision 1: each dimension names its setter; unset is zero, listed in the report; standing profile applies only once a person adopts it; floor rule. Was: accepted only when every dimension set or declared unlimited. Why: de28, def15 v8.
- Dropped "added budget resumes it". Why: not in ledger v8.
- Report lists drafter and acceptor of each check (was acceptor, drafter where observed). Why: def07, def10 v8.
- Checks: network, return-time and judge-model details move to th05, th24c, th25c, def09. Why: size.
- Attention: parks end within a bound except one awaiting the principal under unlimited time. Why: th21 v8.
- Authority: grants start at none. Why: de06 v8 absorbed it from de28.
- "Guarantees compose" removed as a statement: carving in 7, marks in 9. Why: one fact once.
- Data is its own statement, private by default. Why: ax09, de12 v8 (owner question nv02d open).
- Record and no-blind-repeats merged into 10; supervisor moves to th23. Why: th23 partial; size.
- Wrong goal: "never accepts a different goal" replaced by objections recorded, amending nothing. Why: th15 v8 (round 8 DIM140).
- Core: "a law no wrong program fails is not written" dropped. Why: def16 makes goodness measured on a mutant set.
- "Weak and strong models" table replaced by Scaling classes per def20 with each class's driver. Why: owner asked for SUPERLINEAR, LINEAR, CONSTANT and of what.
- SUPERLINEAR: none. Why: round 8 relabelled de06, de11, de13, de20, de21, th14 LINEAR; no premise meets def20.
- Practices: FALLS elicitation; CONSTANT context, retries, routing. Why: pc04, pc06 deleted in v8; pc03 relabelled.
- Not in the text: loop invariants (de17), deterministic harness (de19), measured overhead (de24), compatibility window (de16). Why: size; behind statement 12's ids.
- Open owner questions moved out of the text: ax01a, nv01d, nv02d, nv03d (rounds/09-attack-v7/repairs.md).
