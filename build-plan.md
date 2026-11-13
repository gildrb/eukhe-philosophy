# Build plan

Against ledger v9 (`ledger/ledger.yaml`: 13 DESIGN, 1 PRACTICE) and Eukhe at origin/main 42358c341. Between 70cd7886a (the commit the v8 plan checked, `/tmp/phil2/eukhe`) and 42358c341 the only change is one documentation commit, so every state below carries over from the v8 plan's checks in the code; v8 rows map to v9 designs through `rounds/10-consolidate-v8/map.md`. Design details that left the ledger are listed under "Spec rows to write". Rounds 10-15 (ledger v10 to v16) kept the 13 design consequences above (ds8 now also counts each program run reaching outside the work scope, and every unconfined one, as one irreversible effect, a lower bound); the owner's base-grant decision D1a changes ds6 (shipped default grants per kind of run, sr51). px1 is px2 in v16. Spec rows sr34-sr196 come from rounds 9-15; their folder is assigned from the ledger statements they rest on.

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
|sr34|Agent messages and wait cycles|tm5, va6, tm10|`spec/orchestration`, `spec/once`|
|sr35|Fair admission to uncarved resources|tm5, pm9, tm2|`spec/orchestration`, `spec/budget`|
|sr36|Marks at rest and on harness outputs|tm11, va7, ds9|`spec/orchestration`, `spec/security`|
|sr37|Measuring the bet|bet, ds13, tm12, pm1|`spec/harness (measurement)`|
|sr38|Two-ledger reservations and release paths|tm2, va6, tm10|`spec/budget`, `spec/once`|
|sr39|Periods and windows|tm2, df5, df6|`spec/budget`, `spec/README.md (Trust)`|
|sr40|Billing hosts and teardown reserves|tm8, ds1, ds6|`spec/security`, `spec/budget`|
|sr41|Escape-rate measurement|ds10, df9|`spec/security`|
|sr42|Shipped defaults dated|va8, ds2, ds13|`spec/budget`, `spec/harness (measurement)`|
|sr43|Work state wording|df4, df12|`spec/verified`, `spec/security`|
|sr44|Run reserves held first|moved from the ledger (ds1)|`spec/budget`|
|sr45|Irreversible value caps|moved from the ledger (tm8)|`spec/security`|
|sr46|Limits below the floor; delegate-set limits|moved from the ledger (ds2)|`spec/budget`|
|sr47|Open items at stop or end|moved from ds6|`spec/security`|
|sr48|Check false-accept and process review measurement|moved from ds3|`spec/verified`|
|sr49|Decision causes|moved from ds13|`spec/harness (measurement)`|
|sr50|Marks on emitted data|moved from ds9|`spec/security`|
|sr52|Bet registration, price and arm bias|bet, tm12, ds13, df11, pm12|`spec/harness (measurement)`|
|sr53|Settlement answers (replaces sr38's last sentence)|va6, tm2, tm10, sr33|`spec/once`, `spec/budget`|
|sr54|Billing hosts without a declared worst case (replaces the unbounded branches of sr10 and sr40)|va4, tm2, tm8, ds8|`spec/budget`, `spec/security`|
|sr55|Approval binding (replaces sr14)|tm6, ds7, va1|`spec/orchestration`|
|sr56|Check reserves|tm4, tm8, ds1, sr44|`spec/verified`, `spec/security`|
|sr57|Unverified clock after restart (replaces sr33's 'if unchecked' clause)|tm5, tm2, ds5, sr04, sr05|`spec/orchestration`, `spec/budget`|
|sr58|Marks on stateful provider responses|tm11, va4, df6|`spec/orchestration`, `spec/budget`|
|sr59|Price table default|va8, df5, ds2|`spec/budget`|
|sr60|Default review|va8, ds2, sr42|`spec/budget`|
|sr61|Decision causes split (refines sr49)|tm12, ds13, sr49|`spec/harness (measurement)`|
|sr62|Delegate appointments|moved from df1|`spec/contract`, `spec/budget`|
|sr63|Held-out content and providers|moved from tm4|`spec/verified`|
|sr64|Read-only target declarations|moved from tm8|`spec/security`|
|sr65|Allowance kinds|moved from df5|`spec/budget`|
|sr66|Unobserved scope and overlapping runs|moved from tm8|`spec/security`|
|sr67|Replay inputs|moved from ds5|`spec/record`, `spec/README.md (Trust)`|
|sr67a|Unverified-clock pointer|moved from ds5|`spec/record`|
|sr68|Demand layout|moved from ds7|`spec/orchestration`|
|sr69|Bet outcomes, arm distinguishability, cap bias and power (refines sr37, sr52)|bet, tm12, df7, ds13|`spec/harness (measurement)`|
|sr70|Refusal-caused decisions and incident counting (refines sr49, sr61)|tm12, pm12, tm6|`spec/harness (measurement)`, `spec/orchestration`|
|sr71|Account allowances are uncarved shared resources (refines sr35)|tm5, tm6, tm4, tm8|`spec/orchestration`, `spec/verified`|
|sr72|Order of principal-channel inputs|df1, df3, sr62|`spec/contract`|
|sr73|Shipped default reach while unconfined, and observation declaration (refines sr51, sr54)|va8, tm8, tm1, df9|`spec/budget`, `spec/security`|
|sr74|Approval binds file contents (refines sr55)|tm6, tm7, ds7|`spec/orchestration`, `spec/security`|
|sr75|Held-out returns over the digest's lifetime (replaces sr63's 'and period' and sr08's last sentence)|tm4|`spec/verified`, `spec/budget`|
|sr76|sr38's last sentence deleted|va6, tm2, sr53|`spec/once`, `spec/budget`|
|sr77|Clock-unverified park bounds (refines sr57)|tm5, sr33|`spec/orchestration`|
|sr78|Marked files at hand-over|tm11, ds4, va4|`spec/orchestration`, `spec/record`|
|sr79|Record space for ending held first|tm5, tm7, tm9|`spec/orchestration`, `spec/security`|
|sr80|Label qualifiers|moved from df8|`spec/record`, `spec/verified`|
|sr81|Report contents|moved from ds4|`spec/record`|
|sr82|pm3 testability|moved from pm3's falsifier|`spec/verified`|
|sr83|Direct grants and stop races|moved from tm7|`spec/security`|
|sr84|Acknowledgement resetting unobserved commitment|moved from tm6|`spec/orchestration`|
|sr85|Irreversible value cap not replenished|moved from tm8|`spec/security`|
|sr86|Bound-reached notice|moved from tm6|`spec/orchestration`|
|sr87|Gaming audits (replaces sr82)|pm3, tm4|`spec/verified`|
|sr88|Delegate weighting registered|tm12, bet, va1|`spec/harness (measurement)`|
|sr89|Elapsed time across restarts (replaces sr77)|tm2, tm5, sr57|`spec/budget`, `spec/orchestration`|
|sr90|Quota exhaustion billing|df5, tm2, sr29, sr54|`spec/budget`|
|sr91|Report facts without isolation (refines sr18, sr78)|va3, df8, tm1|`spec/record`, `spec/security`|
|sr92|Marks from unconfined program runs (refines sr36, sr78)|tm11, va4|`spec/orchestration`, `spec/budget`|
|sr93|Summary floor|tm6, va3|`spec/orchestration`, `spec/record`|
|sr94|Unpriced served model|tm2, df5, sr07|`spec/budget`|
|sr95|Answer window|tm6, va8, sr33|`spec/orchestration`, `spec/budget`|
|sr96|Instrument recall and population (refines sr41, sr48, sr80)|df7, tm4, df9|`spec/harness (measurement)`, `spec/verified`|
|sr97|Snapshot past late launches (refines sr32)|df12, tm8, tm10|`spec/security`, `spec/once`|
|sr98|In-process host tools (refines sr19)|df6, df9|`spec/README.md (Trust)`, `spec/security`|
|sr99|Commitment counted from record position (replaces sr84)|tm6|`spec/orchestration`|
|sr100|Interactive default: observation and program-run count (refines sr73, sr51)|va8, tm8|`spec/budget`, `spec/security`|
|sr101|Storage loss (refines sr02)|tm5, tm7, df6|`spec/orchestration`, `spec/security`|
|sr102|Acceptance binding|df11, tm9, df12|`spec/harness (measurement)`, `spec/record`|
|sr103|Trusted-base list contents|moved from df6|`spec/README.md (Trust)`|
|sr104|Bet outcomes|bet|`spec/harness (measurement)`|
|sr105|Measured property fields|moved from df7|`spec/harness (measurement)`|
|sr106|Scoring generations and commitment measures|moved from pm1 and pm16|`spec/harness (measurement)`|
|sr107|Elicitation falsifier: recalibrated set|moved from pm14's falsifier|`spec/harness`|
|sr108|Record nesting and ending space|Moved from ds5 (budget); realises tm9, tm11 and tm7.|`spec/record`, `spec/orchestration`|
|sr109|Report states what 'verified' means|Moved from ds4 (budget); realises tm3.|`spec/record`, `spec/verified`|
|sr110|Checks whose verdict process runs worker code (refines sr48, sr80)|tm4, va5, pm3|`spec/verified`|
|sr111|Incidence difference between arms|tm12, pm12|`spec/harness (measurement)`|
|sr112|Unconfined check worker code (replaces sr56's 'counted apart' clause)|tm4, tm8, va4, va8|`spec/verified`, `spec/security`|
|sr113|Unconfined program runs draw on the count only (refines sr45, sr51, sr73)|tm8, va8, tm2|`spec/security`, `spec/budget`|
|sr114|Competence measures over time|df11, pm1, bet|`spec/harness (measurement)`|
|sr115|Wrong-program sets for good laws|df10, tm4|`spec/verified`|
|sr116|Time-billed resources without a live harness (refines sr10)|tm2, tm5|`spec/budget`, `spec/orchestration`|
|sr117|Conversion at reservation (refines sr07)|tm2, df5|`spec/budget`|
|sr118|Gaming audits and distinguishability (refines sr87)|pm3, tm4|`spec/verified`|
|sr119|Escape disclosures (replaces sr17)|df9, df8, tm3, ds10|`spec/security`, `spec/record`|
|sr120|Interactive marks while unconfined (refines sr51, sr92)|va8, tm11, va4|`spec/budget`, `spec/orchestration`|
|sr121|Scope by real location|tm8, df2|`spec/security`, `spec/contract`|
|sr122|Distinguishability as measured bias (refines sr69)|bet, tm12|`spec/harness (measurement)`|
|sr123|Account wording|df5, ds1|`spec/budget`|
|sr124|Record retention and export|tm9, va8, va3|`spec/record`, `spec/budget`|
|sr125|Owner wording (refines sr101)|df6, ds3|`spec/README.md (Trust)`, `spec/verified`|
|sr126|Operator declarations|df3|`spec/contract`|
|sr128|Trusted-base parts in detail|moved from df6|`spec/README.md (Trust)`|
|sr129|Check environments|moved from df4|`spec/verified`|
|sr130|Term setter field|moved from df3|`spec/contract`|
|sr131|Overrun paths|moved from the ledger (tm2)|`spec/budget`, `spec/orchestration`|
|sr132|Account ceiling|moved from the ledger (ds2)|`spec/budget`|
|sr133|Unattended default irreversible cap and program runs|moved from va8 (budget)|`spec/budget`|
|sr134|Relayed facts in the report|moved from ds4 (budget)|`spec/record`|
|sr135|What a judge sees|moved from tm4 (budget)|`spec/verified`, `spec/security`|
|sr136|Escape rates include proof closures|moved from ds10 (budget)|`spec/security`|
|sr137|Law checks optional if pm18 fails|moved from pm18's falsifier (budget)|`spec/verified`|
|sr138|Supervisor endings after storage loss|moved from tm9 (budget)|`spec/record`|
|sr139|Value cap scope (refines sr45)|tm8, tm2, ds8|`spec/security`, `spec/budget`|
|sr140|Act on what was ruled (refines sr55, sr74, sr121)|df6, tm8, ds7|`spec/README.md (Trust)`, `spec/security`|
|sr141|Resubmission after interruption (refines sr01)|va6, tm10|`spec/once`, `spec/orchestration`|
|sr142|Software delegate trust (refines sr128)|df6, va2, va5|`spec/README.md (Trust)`, `spec/contract`|
|sr143|Law-check fallback trigger (refines sr137)|pm18, ds3|`spec/verified`|
|sr144|One class per incident (refines sr70)|tm12, tm5, pm12|`spec/harness (measurement)`, `spec/orchestration`|
|sr145|Repeated judgings of nondeterministic checks (refines sr80)|df8, tm3, va3|`spec/record`, `spec/verified`|
|sr146|Acceptance version (refines sr102)|df8, df11, tm9|`spec/record`, `spec/harness (measurement)`|
|sr147|Invoice reconciliation (refines sr131)|tm2, df5, df8|`spec/budget`, `spec/record`|
|sr148|Hold release paths|tm2, tm11, va6|`spec/budget`, `spec/orchestration`|
|sr149|Store space (refines sr35, sr79)|tm5, pm9, df12|`spec/orchestration`, `spec/security`|
|sr150|Bet per configuration class|bet, tm12|`spec/harness (measurement)`|
|sr151|Delegate decisions without isolation|df1, df9, df11|`spec/contract`, `spec/security`|
|sr152|Gaming audits (replaces sr87's inclusion clause and sr118)|pm3|`spec/verified`|
|sr153|Non-interactive kinds wording|ds2, va8|`spec/budget`|
|sr154|Agent-submitted effect kinds|moved from the ledger (df2), budget|`spec/contract`|
|sr155|Interface declaration contents|moved from the ledger (df3), budget|`spec/contract`|
|sr156|Ends of a run that are judging points|moved from the ledger (df4), budget|`spec/verified`|
|sr157|Recording delegate decisions|moved from the ledger (df1), budget|`spec/contract`|
|sr158|Kinds of witnessed fact|moved from the ledger (df8), budget|`spec/record`|
|sr159|Core version per effect|moved from ds11|`spec/README.md (Trust)`|
|sr160|Filled time and count bounds|moved from va8|`spec/budget`|
|sr161|Listed mechanism kinds|moved from df9|`spec/security`|
|sr162|Competence token-budget cap|moved from df11|`spec/harness (measurement)`|
|sr163|Objection form|moved from ds12|`spec/orchestration`|
|sr164|In-flight settlement at stop or end|moved from ds6|`spec/security`|
|sr165|One transmission per launch|tm10, va6, df6|`spec/once`, `spec/README.md (Trust)`|
|sr166|Work measure|df11, pm1, tm12|`spec/harness (measurement)`|
|sr167|Law-check proposal (replaces sr137 and sr143)|ds3, pm18|`spec/verified`|
|sr168|Owner loss defined; in-process ledgers (refines sr02)|tm5, tm7, df6|`spec/orchestration`, `spec/security`|
|sr169|Zero allowances (refines sr160)|va8, df5|`spec/budget`|
|sr170|Trusted declarations (refines sr128, sr103)|df6, va6, sr64, sr126|`spec/README.md (Trust)`, `spec/once`|
|sr171|Irreversible units|tm8, sr155|`spec/security`|
|sr172|Stop voids unconfined check grants (refines sr112)|tm7, tm4|`spec/security`, `spec/verified`|
|sr173|Measurement spend and power|ds13, va2|`spec/harness (measurement)`, `spec/contract`|
|sr174|Check environment build inputs (refines sr129)|tm4, df4|`spec/verified`|
|sr175|Shown free of worker code (refines sr110)|tm4, va3|`spec/verified`, `spec/record`|
|sr176|Retention tied to acceptance (refines sr124)|df12, tm8, tm9, va8|`spec/security`, `spec/record`|
|sr177|Wording fixes (snapshot, kinds)|df12, df11, ds2|`spec/security`, `spec/harness (measurement)`|
|sr178|Conversion at reservation (refines sr117)|tm2, sr147|`spec/budget`|
|sr179|Pre-loss notice (refines sr91, sr151)|va3, df8, df9, ds10|`spec/record`, `spec/security`|
|sr180|Filled-declaration writes (refines sr100)|tm8|`spec/security`|
|sr181|Principal-set marks need principal-set grants (refines sr120)|va4, ds9, ds2|`spec/budget`, `spec/security`|
|sr182|Repeated judgings of any nondeterministic check (refines sr145)|df8, tm3|`spec/record`, `spec/verified`|
|sr183|B1 restated|tm2, ds1|`spec/budget`|
|sr184|Quota states and shared quota (refines sr90, sr08)|tm2, va8|`spec/budget`|
|sr185|Recall on the worker's own strategies (refines sr96, sr105)|pm3, bet|`spec/verified`, `spec/harness (measurement)`|
|sr186|Law conditions in the label (refines sr80)|tm4, df10, sr115|`spec/verified`|
|sr187|Weighted M decides (refines sr88)|bet, tm12|`spec/harness (measurement)`|
|sr188|Per-arm q and S_N (refines sr111)|tm12, bet|`spec/harness (measurement)`|
|sr189|Floor additions and acceptance scope (refines sr93, sr102)|tm6, ds4, df11|`spec/orchestration`, `spec/record`|
|sr190|Trusted-base items in detail (from df6)|moved from the ledger (df6)|`spec/README.md (Trust)`|
|sr191|Check copy and fixed inputs (from tm4)|moved from the ledger (tm4)|`spec/verified`|
|sr192|What a limit is not (from tm2)|moved from the ledger (tm2)|`spec/budget`|
|sr193|Objection types|moved from ds12|`spec/orchestration`|
|sr194|Runs counted for judgings (from tm3)|tm3|`spec/verified`|
|sr195|Irreversible count unit and value-cap scope (from tm8)|tm8|`spec/security`|
|sr196|Mark carriers (from tm11)|tm11|`spec/orchestration`|

Spec gaps (requirements with tests but no law, requirements with no basis, pillars with no statement): `spec-gaps.md`, written against v8.
