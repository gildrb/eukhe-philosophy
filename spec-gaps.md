# Spec gaps

Against ledger v6 and Eukhe at e7196f6 (`spec/README.md`, `spec/PILLARS.md`, `spec/{security,record,orchestration,contract}/SPEC.md`). Ranked by how much of the ledger rests on each.

## 1. Statements with no spec, or only part of one

|Rank|Statement|What is missing|Rests on it|
|---|---|---|---|
|1|de20 confinement|C9 planned; today no sandbox|th19, th22: the scope of every guarantee against programs|
|2|de21 isolation of the harness|C11, T11 planned; only protected check files and verdict slots are built (V1, V5)|th05, th09, th19, def19 (the principal channel)|
|3|de03 run label|V4 labels `verified` on verdicts alone; def10 requires "checks passed, unconfined" while confinement is absent, the confirming kinds, and the judging count|ax03, th04: today's `verified` claims more than the ledger allows|
|4|de04 bounded summary, witnessed facts apart from assertions|no requirement on summary size or on the witnessed/asserted split|th04, th06, th12 (lowers acceptance attention)|
|5|de08 irreversible allowance|no requirement; no tool declares read-only operations|th08, th15|
|6|de09 attention allowance|C10 asks without a bound; approvals are not bound to a digest of the effect|th06, th12 (the h term)|
|7|de28 contract acceptance|B1: "a dimension without a limit is unlimited"; the ledger refuses unset dimensions|th03 (f), th15|
|8|de22 check reserve|B6 reserves only the final answer; no check caps; no time reserve before the deadline|ax04 (3), th04|
|9|de30 law checks with fixed closure|any command can be a check; nothing fixes a law's statement, definitions, axioms and binding|th12 (moves content gaming to the bounded class), th14|
|10|th20 limits above a run|B4 shares one account within a session tree only|de02, th11|
|11|th23 owner liveness|the supervisor restarts workers; no requirement bounds detection|th21|
|12|de25 bounded unobserved commitment|no requirement|th06|
|13|de14 objection outcome|no requirement|th15|
|14|de02 renewable limits|B1 has no renewable dimension|th03|
|15|de27 measuring th12's terms|no requirement|th12, pr14 (the bet is unmeasured today)|
|16|de07 tree stop with inventory|L5 stops a loop; OR11 planned|th07|
|17|de12 sensitivity marks|H7 scrubber built; C6, C7 planned|ax09, th11|
|18|de23 parks|D4, L9 partial; no notice bound|th21|
|19|de24, de26, de29 measured overheads, practices, invoice reconciliation|no requirement|ax05, th17|
|20|de19 reproducibility|toolchain pinning has no requirement|th09|

## 2. Specs with no statement that demands them

- Pillars **settings** and **theme**: product engineering; no principle demands them, and none should.
- Requirements no statement cites: D6 (job notices), H3 (versioned tool calls), H4 and H10 (edits never overwrite unread bytes), H6 (when a reply ends a run), B12 (the goal's and autonomous run's own limits). H4 and H10 are correctness of effects and could be cited under th10; B12 exists because two older limit mechanisms coexist with budgets, which ax04 and de28 would retire.
- The autonomous mode (`--autonomous`, `--goal`) has no spec (spec/README.md); ax04 (3) and th15 apply to it.

## 3. Requirements with no law

Built, gated by tests only (the gate is Rust):

|Requirement|Rests on it|
|---|---|
|V6 a judge reads evidence, never the worker's words|th05: the judge half of check independence|
|V8 verdicts and evidence durable and visible|th04, th09|
|V11 intent judge from the user's messages|th15|
|V12 a parent sets its child's checks|ax02 (delegated terms), th11|
|O9 the Rust owners keep the journal|th10: every crash claim beyond the core|
|H9 prompt budget, H11 cache prefix|practices only|

Planned, laws proposed and none written: V13-V15 (held-out checks, process review, process label), all of C1-C14, T1-T12, OR1-OR14, W1-W23. Most weight first: OR10 and OR9 (every wait has an exit, no deadlock: th21), T4, T8, T9, T11 (tamper evidence, the tree, audit, record out of reach: th09, th17), C9 and C11 (confinement, the policy protects itself: th19, th22), OR12 and OR14 (control never queued, restart: th07, th23), W21 (one owner per session: th10).

## Laws worth writing from the ledger

A law is worth writing when some wrong program fails it. Candidates the ledger implies:

- `label_unconfined`: a run with every check confirmed and confinement not in force is never labelled `verified` (wrong program: today's V4).
- `contract_refuses_unset`: acceptance refuses an unset spend or time dimension, state unchanged.
- `heldout_return_one_bit`: the value a held-out check returns to the worker is a function of confirmed/not confirmed alone (wrong program: returning the refuted/undecided distinction or evidence).
- `irreversible_allowance_bound`: no effect classified irreversible is allowed once its class's count or currency cap is reached; an effect without a declared read-only operation reaching outside the snapshot is classified irreversible.
- `approval_binds_digest`: an approval allows only the effect whose digest it carries, once.
- `relaunch_needs_key_window`: a recorded state-changing effect is relaunched only under a declared key inside its window, or after a declared authoritative "did not take hold".

th12 is arithmetic about expected decisions; encoding it as a Bend law would restate algebra that no wrong core fails. Not recommended.
