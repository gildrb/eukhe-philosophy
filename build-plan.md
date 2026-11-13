# Build plan

Against ledger v9 (`ledger/ledger.yaml`: 13 DESIGN, 1 PRACTICE) and Eukhe at origin/main 42358c341. Between 70cd7886a (the commit the v8 plan checked, `/tmp/phil2/eukhe`) and 42358c341 the only change is one documentation commit, so every state below carries over from the v8 plan's checks in the code; v8 rows map to v9 designs through `rounds/10-consolidate-v8/map.md`. Design details that left the ledger are listed under "Spec rows to write".

Columns:
- follows from: the design's `deps` (theorems and values).
- scaling: ledger label. No design is SUPERLINEAR (no premise delivers it; the bet is measured by ds13).
- law or measured: law = a proven law about the core's decisions can state it; measured = only a tested or measured property.
- needs first: designs that must hold before this one's claim is true.
- size: S < 300 lines, M < 2000, L more.

## Designs

|id|follows from|scaling|state today|law or measured|needs first|size|risk to current users|order|
|---|---|---|---|---|---|---|---|---|
|ds1 budgets|tm2, tm3, tm11, va4|LINEAR|partly built: worst-case reservation of model requests, settle, carve, tree deadline, final-answer reserve (B1-B11; `crates/eukhe-budget/src/{ledger.rs,worst.rs}`, `laws/budget.bend`); missing: account ledger above task trees (B4), check reserves (judge requests metered, not reserved: `crates/eukhe-core/src/durable/budget/paths_tests.rs:50`), a harness report needing no model request (`budget/notices.rs:217-224`), declared worst case per tool (a tool call reserves one call: `budget/tools.rs:1-5,41-47`), refusal without one, release only by usage report or authoritative answer, overrun repayment order (sr09)|law (reservation, release, repayment); measured (provider over-reports)|ds2|M|work stops earlier to leave check room; tools without a declared worst case are refused in runs with money set|3|
|ds2 contract acceptance (D1 = 1f)|va8, tm2, tm6, ds1|CONSTANT|missing, contradicted: a dimension without a limit is unlimited (B1; `crates/eukhe-cli/src/args.rs:203`, `crates/eukhe-budget/src/amounts.rs:80`); no setter, profile, shipped default, account ceiling or floor (`designs/default-limits.md`)|law (`contract_fills_unset_from_profile`, `limit_names_setter`, `below_floor_spends_nothing`, `account_bounds_all_runs`, `limit_ignores_agent_text`)|ds1 (account ledger)|M|runs without flags take the shipped profile instead of unlimited and stop at its numbers; report and status show "shipped default, not set by you"|2|
|ds3 checks and label|tm3, tm4, tm8, va2|LINEAR|partly built: owner-set checks judged on the final state, labels verified/failed/unverified (V1-V12; `bend/verify.bend`, `laws/verify.bend`); checks run in the live session directory (`acceptance/evidence.rs:295`), no disposable copy, no network denial, no per-digest return bound; hand-over is the live workspace (`acceptance/workspace.rs:118-146`); no qualifiers (V4 against df8); held-out checks spec only (V13); no closure for proof checks; false-accept rates and process review spec only (V14, V15)|law (label, qualifiers, reach, closure); measured (check strength, rates)|label slice: none; hermetic run: ds10|L|today's "verified" becomes "checks passed, unconfined" until confinement holds|1 (label), 12 (rest)|
|ds4 report|tm1, tm2, tm3, tm6, tm8, tm9|LINEAR|partly built: verdicts and evidence durable (V8), reported total = sum of settled spends (B9), per-model usage; missing: size bound, witnessed/asserted split, counts equal to the record, limit sources, overhead line|law (counts equal record, size bound, source split)|ds5 (record), ds12|M|long final answers move behind references in headless output|9|
|ds5 record, once, loops|tm2, tm3, tm7, tm9, tm10, va4|LINEAR|partly built: intent journal, at-most-once launch, honest unknowns (O1-O9, D1-D5; `bend/once.bend`, `laws/once.bend`), commit log and tree replay (`bend/log.bend`, `laws/tree.bend`), loops and autoresearch with laws (L1-L10, X1, X2); contradicted: O7 resends a keyed effect up to `retry.maxResends` (`bend/once.bend:35`) with no declared deduplication contract, against va6 (sr01); missing: decisions as entries, hash chain, anchors, attribution, redaction, replay (T1-T12 spec only), the autonomous loop's spec and laws|law|ds10 (tamper evidence against programs), ds11 (autonomous spec)|L|after a crash, a request whose provider declares no deduplication is reported interrupted instead of resent; `main.jsonl` format change|4 (O7), 8 (record)|
|ds6 authority and stop|tm1, tm2, tm7, tm8, tm10, tm11|LINEAR|partly built: approval gate over every runner (A2), path classes, spawn admission (R1), no credential in a child's environment (R2), loop stop (L5), task abort cascade, process-group kill of journaled children (`kernel/orphan_journal.rs:111`); missing: one policy, grants and irreversible allowance defaulting to the shipped grants per kind of run (D1a, sr51: interactive keeps today's unasked set, unattended kinds get model requests and in-scope reads and writes only), attenuation, revocation (C1-C5, C8, C11, C12, C14), subtree stop (OR11), teardown of billed resources, open list at stop and at end|law (one policy, shipped default grants recorded with their source, attenuation, stop allows no new effect); measured (untracked processes)|ds2|L|interactive sessions keep today's unasked set; scheduled, loop and autoresearch runs lose program runs outside a snapshot until granted; MCP servers, hooks and extensions need grants|6|
|ds7 attention and liveness|tm5, tm6|LINEAR|partly built: questions go to the first attached client, headless = denial (C10 part; `bend/approvals.bend`, `laws/approvals/*`); contradicted: the phone gateway answers yes to unprotected steps (`approvals_gateway_runs_unprotected`), against tm6; provider quota park with cause and one-shot wake (`models/park.rs:26-59`); missing: count and size bounds per run and account, harness facts first, digests re-checked at launch (sr14), commitment bound (sr06), park causes and bounds (sr04), notices on a declared path, orchestration rules (OR1-OR14)|law|ds5, ds13, ds2|M|gateway sessions stop running unprotected steps; long runs pause at the allowance|11|
|ds8 irreversible allowance|tm8, va2|LINEAR|missing: no effect class from declared kind and target (only a preview regex, `bend/preview_shapes.bend:113`); the only snapshot is the copy-on-write workspace (`bend/sandbox.bend`)|law (allowance accounting, cumulative cap); measured (classification)|ds6, ds10, ds9|M|pushes, deletes and network sends outside a snapshot stop unless granted|13|
|ds9 data|va7, va8, tm4, tm7, tm11|LINEAR|partly built: outbound scrubber (H7, off by default), no credential to a child (R2); missing: marks, private default, marked sends, release counts (C6, C7, C13 spec only)|law (marks, sends); measured (covert channels)|ds6, ds10|L|a context that read private data reaches a remote model only through a grant for that mark|14|
|ds10 confinement and isolation|tm1, tm4, tm7, tm8, va1|LINEAR|spec only: C9; no sandbox mechanism in crates, bend or laws (searched `landlock`, `seatbelt`, `bwrap`, `seccomp`, `sandbox-exec`: 0 hits); protected path class and check files (V5) built; store, record and ledger out of reach planned (C11, T11)|measured (enforcement per mechanism); law (grant-to-profile mapping, the unconfined grant)|ds6|L|programs lose access the user has (network, home, caches); platforms without a mechanism need an explicit unconfined grant|7|
|ds11 core and laws|tm1, tm9, tm12, va1, pm10, pm15|CONSTANT|partly built: laws for durable, once, budgets, verified, loop (`PROOF.bend`, `LAWS.bend`, `scripts/check_laws_wired.py`); security, record, orchestration, SDK pillars spec only; `--autonomous`/`--goal` without spec; two placements with two APIs; no core version in the report; no overhead measurement (`bench/` reports cost and tool calls only)|process rule (gate); law (negotiation, history); measured (overhead, release matrix)|none|L|one SDK interface breaks every in-process embedder that uses re-exported engine types|5 (autonomous spec), 16 (SDK window, overhead)|
|ds12 objections|tm2, tm3, tm6, tm7, tm8, tm9|LINEAR|missing: no objection or assumption channel (searched `objection`: 0 hits)|law (verbatim with author, amends nothing, counted)|ds5 (record), ds4|S|one more tool schema under the prompt budget (H9)|15|
|ds13 decisions with cause|tm12, pm13, tm9|CONSTANT|missing: input origins exist (`crates/eukhe-types/src/input_origin.rs:14`); approval answers are transient frames (`crates/eukhe-daemon/src/shell_approval.rs`); no cause recorded; no comparison arm|law (recorded with cause); measured (terms of M, pm13)|ds5 (record)|M|none|10|

## Practice

|id|follows from|scaling|state today|law or measured|needs first|size|risk|order|
|---|---|---|---|---|---|---|---|---|
|px1 guidance, context, retries, routing|tm1, tm2, tm5, pm14, va6|FALLS (elicitation), CONSTANT (context)|built: argument repair, quirks as data, context management (H2, H5, H8, H9, H11, A1, M1-M4), retries inside the budget (V7, L1-L4); missing: measurement per elicitation and a removal rule, cheaper-first routing rule (sr23); retries of keyed effects must follow va6 (see ds5, O7)|law (invariants); measured (benefit)|ds11 (overhead measurement)|M|prompts change when an elicitation is dropped|P|

## Order

1. ds3 label slice: today's "verified" claims more than df8 allows; one rule plus V4, V10 and `verify_label_is_spec`.
2. ds2 contract acceptance: owner's decision D1 = 1f; every limit claim needs every dimension valued, never unlimited and never zero by omission.
3. ds1 budgets: the floor of ds2 counts one judging of every check, the final answer and the report; the harness report removes the provider from the exhaustion path; declared worst case per tool.
4. ds5 once, O7 only: S change to va6 (sr01); a regression against the ledger today.
5. ds11 autonomous spec: `--autonomous`/`--goal` get a spec and laws; ds2 retires their separate built-in caps.
6. ds6 policy core: one policy, empty default, attenuation, revocation; the vocabulary confinement maps to.
7. ds10 confinement and isolation: the scope of every guarantee against programs (tm1); lifts the "unconfined" qualifier.
8. ds5 record: decisions as entries, hash chain, anchors, replay; after 7, since tamper evidence against programs needs isolation.
9. ds4 report: size bound, witnessed/asserted split, counts equal to the record.
10. ds13 decisions with cause: the instrument of the bet; needs the record.
11. ds7 attention and liveness: allowance, removal of the gateway's yes, park causes, notices.
12. ds3 rest: hermetic runs, held-out checks, proof closure, measured false-accept rates; needs 7.
13. ds8 irreversible allowance: needs grants, snapshots and marks.
14. ds9 data marks and marked sends.
15. ds12 objections, once the record holds them.
16. ds11 rest: SDK window (sr19), overhead measured per release.

## Spec rows to write

Every design detail that left the philosophy is a requirement to write in the Eukhe spec folder named; text in `spec-rows.md`.

|row|title|rests on|spec folder|
|---|---|---|---|
|sr01|Relaunch under a key|va6, tm10|`spec/once` (replaces O7's resend cap)|
|sr02|Owner loss and takeover|tm2, tm5, tm10|`spec/durable`, `spec/orchestration`|
|sr03|Summary items and size units|ds4|`spec/record`|
|sr04|Park bounds and escalation|ds7, tm6|`spec/orchestration`|
|sr05|Parked runs keep reserves|ds1, ds7|`spec/budget`|
|sr06|Unobserved-commitment bound|ds7|`spec/budget`|
|sr07|Price tables and currencies|ds1, tm2|`spec/budget`|
|sr08|Renewable limits|ds1|`spec/budget`|
|sr09|Overrun repayment|ds1|`spec/budget`|
|sr10|Resources billed over time|tm8, ds6, ds8|`spec/budget`, `spec/security`|
|sr11|Deadline reserves in the tree|ds1, tm11|`spec/budget`|
|sr12|Held-out disclosure and judge isolation|ds3, tm4|`spec/verified`|
|sr13|Network reads in checks|ds3, tm4|`spec/verified`|
|sr14|Approval binding|ds7|`spec/security` (C10)|
|sr15|Redaction|ds5, tm9|`spec/record`|
|sr16|Attribution of principal-channel decisions|ds5, tm9|`spec/record`|
|sr17|Escapes disclosed after a report|ds10, ds5|`spec/security`, `spec/record`|
|sr18|Confinement facts in the report|ds4, ds10|`spec/security`|
|sr19|Compatibility window|ds11, pm15|`spec/contract` (W rows)|
|sr20|Many agents|tm5, tm11|`spec/orchestration`|
|sr21|Loop and autoresearch invariants|ds5|`spec/loop`, `spec/autoresearch`|
|sr23|Model routing|px1|`spec/harness`|
|sr24|Limit entry and echo|ds2|`spec/budget`, TUI and CLI|
|sr28|Check provenance fields|ds3|`spec/verified`|
|sr29|Provider and tool admission|ds8, ds1|`spec/security`|
|sr30|Trusted-base list|ds11, df6|`spec/README.md` (Trust)|
|sr32|Snapshot and hand-over|ds3, tm8|`spec/verified`|
|sr33|Harness clock|df5, df6, ds1, ds7|`spec/durable`|
|sr51|Shipped default grants (D1a)|va8, df5, ds2, tm8|`spec/security`, `spec/budget`|

Spec gaps (requirements with tests but no law, requirements with no basis, pillars with no statement): `spec-gaps.md`, written against v8.
