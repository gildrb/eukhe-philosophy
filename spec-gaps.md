# Spec gaps

Against ledger v8 and Eukhe at origin/main 70cd7886a: `spec/README.md` (75 requirements, 12 pillars), `spec/PILLARS.md` and the planned `spec/{security,record,orchestration,contract}/SPEC.md` (C1-C14, T1-T12, O1-O14, W1-W23). Columns as in `build-plan.md`; order = order in which to close the gap.

Id collision: orchestration numbers its requirements `O1..O14` (`spec/orchestration/SPEC.md`), exactly-once numbers its own `O1..O9` (`spec/README.md`). The ledger writes orchestration as `OR1..OR14`, which no spec file uses; de11 cites `O4`, de07 cites `O4` and `OR11`. `spec/PILLARS.md:17-19` leaves the letters to be settled when the pillar lands; renaming orchestration (e.g. `Q`) before any law names them removes the ambiguity.

## (a) Requirements with tests and no law

Whole requirement gated by tests only:

|id|follows from|scaling|state today|law or measured|needs first|size|risk to current users|order|
|---|---|---|---|---|---|---|---|---|
|V6 judge sees evidence only|de03 (th25c)|LINEAR|built; tests `a_judge_reads_the_evidence_and_never_the_workers_words`, `the_intent_judge_reads_the_users_messages_and_never_the_workers` (`crates/eukhe-core/src/durable/acceptance/tests.rs`)|law once the choice of what a judge request holds moves into the core: `judge_input_excludes_worker`|none|S|none|1|
|V12 parent sets a child's checks|de03|LINEAR|built; test `a_parent_sets_its_childs_checks_and_reads_its_verdict` (`children/tests.rs`)|law: `child_label_reaches_parent_as_evidence`|none|S|none|2|
|V8 verdicts durable and visible|de04|LINEAR|built; tests `the_verdict_its_checks_and_evidence_are_recorded_and_watched`, `a_later_effect_of_the_worker_makes_the_result_unverified_again`|law with de10 (verdict is a decision entry); storage stays a test|de10|S|none|3|
|O9 Rust owners keep the journal|de11|LINEAR|built; tests `crash_recovery_e2e::*` (kill -9 per lifecycle point)|measured (Rust IO)|none|none|none|keep|
|V11 current intent from the user's messages|de03|LINEAR|built; tests and real runs|measured (a model decides)|none|none|none|keep|
|H9 prompt budget|pc01|FALLS|built; test `a_default_root_request_stays_within_the_prompt_budget` (`crates/eukhe-core/src/durable/prompt/budget_tests.rs`)|measured (Rust assembly)|none|none|none|keep|
|H11 cache prefix kept|pc01|FALLS|built; test `a_compaction_keeps_the_system_prompt_and_tools_leading_the_request` (`crates/eukhe-durable/src/harness/tests/compaction/automatic.rs`)|measured (Rust assembly)|none|none|none|keep|

Part of a requirement without a law:

|id|follows from|scaling|state today|law or measured|needs first|size|risk to current users|order|
|---|---|---|---|---|---|---|---|---|
|B12 goal and autonomous limits|none cites it|none|8 tests; laws cover side requests only|retire under de28: the budget is always set|de28|S|autonomous bounds change|4|
|M2 interactive never waits behind background|de13, pc02|LINEAR|row cites "compactor laws, admission laws", no named law|law: name `admission_background_yields` and the compactor law that states it|none|S|none|5|
|A3 message never dropped|de13|LINEAR|holds by the type `Landing`; anchor `kin_land_table_example` only|law under orchestration O7|de13|S|none|6|
|H1 each call settles once|de11|LINEAR|journal law `stream_settles_once`, not the gate (row: E5 cannot be stated about the gate)|law over gate plus journal|none|S|none|7|
|B2, B3, B5, B8, B10, B11 Rust parts|de01, de31d, de11|LINEAR|laws for the ledger; tests for duration cut (B2), failure charging (B3), crash e2e (B5), agent surface (B8), stop at granted time (B10), shared child (B11)|measured (Rust IO); B3 failure charging can be a law once the charge rule is a core entry|none|S|none|8|
|L1 argument parsing, L7 storage|de17, pc03, de11|CONSTANT|tests in `crates/eukhe-core/src/durable/loop_mode/{args.rs,tests.rs}`|measured (parsing, IO)|none|none|none|keep|
|daemon back-pressure|no requirement|none|`crates/eukhe-daemon/src/backpressure.rs`, Rust only|law under orchestration O3|de13|M|none|9|

## (b) Requirements no ledger statement cites

Ledger `spec` fields of all 125 statements against the 138 requirement ids above (orchestration taken as `OR*`).

|id|follows from|scaling|state today|law or measured|needs first|size|risk to current users|order|
|---|---|---|---|---|---|---|---|---|
|B12 goal and autonomous limits are not the budget|none; de28 retires it|none|built, tests (see (a))|replace by de28's budget|de28|S|autonomous runs bounded by the budget|1|
|H4 stale edit lands only where unique|none; fits th10 (effects correct once)|none|built, laws `rebase_*`|law exists|none|none|none|cite under de11|
|H10 edit never overwrites unread bytes|none; fits th10|none|built, laws `doc_publish_*`|law exists|none|none|none|cite under de11|
|H3 versioned calls lifted to current|none; fits th09 (record readable across versions) and de16 (W9)|none|built, laws `call_lift_*`|law exists|none|none|none|cite under de10|
|D6 agent-stopped job never wakes the session|none; fits th21 (every wait has an exit)|none|built, laws `job_notice_*`|law exists|none|none|none|cite under de23|
|H6 Directors at a candidate stop|none; fits th04 (what counts as the answer)|none|built, laws in `laws/stop.bend`, `laws/stop/`|law exists|none|none|none|cite under de03|

The ledger also cites `pillar:durable`, `pillar:once`, `pillar:budgets`, `pillar:verified`, `pillar:loop` (de15), which are pillar names, not requirement ids.

## (c) Pillars with no statement

|id|follows from|scaling|state today|law or measured|needs first|size|risk to current users|order|
|---|---|---|---|---|---|---|---|---|
|settings|none|none|built: `spec/settings/{config,config_rules}.bend`, laws config (55), cvar (83); no requirement ids (`spec/README.md:35`)|law exists|none|none|none|none: product engineering|
|theme|none|none|built: `spec/theme/*.bend`, laws theme (42), theme_model (18), color (49); no requirement ids (`spec/README.md:36`)|law exists|none|none|none|none: product engineering|
|autonomous loop (`--autonomous`, `--goal`)|de15, de17|CONSTANT|no pillar, no spec, no law (`spec/README.md:10`); bounds are B12 tests|law|de28|M|bounds move to the budget|1|

Every other pillar is cited: durable, once (de11), rlm (de06, de12, de13), harness (pc01, de11, de12), memory (pc02), agents (de06, de13), autoresearch and loop (de17), verified (de03, de04, de05), budgets (de01, de22, de31d), security (de06, de12, de20, de21), record (de10), orchestration (de13, de23), contract (de16).

## (d) Ledger statements with no spec requirement

Designs and practices whose `spec` is empty, and theorems no spec-bearing design realises.

|id|follows from|scaling|state today|law or measured|needs first|size|risk to current users|order|
|---|---|---|---|---|---|---|---|---|
|de08 irreversible allowance|th08, th26c, th28c, de12|LINEAR|missing (`build-plan.md`)|law|de06, de20, de12|M|unasked pushes and sends stop|5|
|th26c, th28c allowance and unconfined runs|th26c: th08, th20, ax04, ax06, ax08, def03; th28c: th19, th26c, ax03, ax06|LINEAR|missing; realised only by de08|law|de08|with de08|with de08|5|
|th27c billed resources|th26c, def03, ax03, ax08|LINEAR|missing: searched `teardown\|billed` (child and kernel teardown only)|law (reserve max or rate to deadline; teardown or open list)|de31d, de07|M|tools starting billed resources need a declared lifetime cost|6|
|th29c leases above a run|th10, th20, pr09, def06, def07, def14|LINEAR|partly: B5 charges open reservations in full at restart; no lease|law|de31d|M|none|2|
|th24c held-out returns one bit|pr03a, ax08, th19, th20, def08|LINEAR|V13 planned, cited by de03 but th24c is in no design's deps|law (`heldout_return_one_bit`)|de21|S|none|3|
|th25c judge sees only evidence; marked sends|pr17, def08, def14, ax09, th11, th19|LINEAR|V6 built for the judge's input (tests); marks on judge and check sends missing|law (`judge_input_excludes_worker`)|de12 for marks|S|none|1|
|de25 bounded unobserved commitment|th06, th08, th03, th20, def15, de27|CONSTANT|missing|law|de04, de08, de28|M|unattended runs park at the bound|7|
|de27 decisions with trigger|th12, pr14, de10|CONSTANT|missing|law (recorded); measured (th12)|de10|M|none|4|
|th12 multiplier M|pr18, pr16, pr14, pr10, th24c, th14, def16, def19|CONSTANT|unmeasured; realised only by de27|measured; arithmetic, no law (a law would restate algebra no wrong core fails)|de27|none|none|with de27|
|de14 objections|th15, th09|LINEAR|missing|law|de10|S|one more tool|8|
|th15 wrong goal|pr06, th02, th03, th07, th26c, th04, ax02, def15, ax08|LINEAR|realised only by de14|law via de14|de14|with de14|with de14|8|
|de31a notices|def19, def19a, def09, ax03|CONSTANT|missing|law; measured (delivery)|de10|M|outbound path needed|9|
|th23 supervisor detects owner loss|pr08, th10, th20, def14, def19, ax08, pr16|LINEAR|daemon supervisor exists (`crates/eukhe-daemon/src/supervisor/{liveness.rs,responsiveness.rs,worker_lifecycle.rs}`), no requirement bounds detection|law (detection bound, fenced takeover)|de10|M|none|10|
|th17 breach found by replay|ax01, ax02, th02, th04, th09, def14|CONSTANT|record and replay spec only (T4, T6)|law via T4, T6|de10|with de10|none|11|
|th19 scope of every guarantee|def03, def08, def14, ax06, ax03, pr15, pr17|CONSTANT|no requirement makes the summary state mechanism, unconfined requests, breaches; C9 covers confinement only|law (summary states the scope facts)|de20, de21|S|summary gains scope lines|12|
|de29b escapes after issue|def21b, th09|CONSTANT|missing|law|de10|S|none|13|
|de24 overhead|ax04, ax05|CONSTANT|missing|measured|de10|M|none|14|
|de18 routing|ax04, ax02, th18|CONSTANT|partly built (pins, failover)|law (opt-in); measured|de04|M|none for unopted contracts|15|
|th18 judgings per check in the summary|th04, ax03, pr04, th24c, th09, def09|CONSTANT|realised only by de18; no requirement makes the summary state judgings per check|law (summary counts equal record)|de04, de10|S|none|15|
|pc05 elicitation|pr12, def18, th13|FALLS|partly built; cites none though H2, H5, B8 apply|measured|de24|M|none|16|

## Laws worth writing

Each rejects a named wrong program; where the wrong program is today's spec row, the row changes with the law.

- `label_qualifies_unconfined` (de03, def10a): every check confirmed and a program run unconfined gives 'checks passed, unconfined', never `verified`. Rejects today's V4 `label`.
- `label_refuted_first` (def10a): one refuted and one undecided check give `failed`. Rejects a label that tests undecided before refuted (MAT077).
- `acceptance_unset_is_zero` (de28, def15): an unset dimension has limit 0 and setter `unset`; nothing is admitted. Rejects today's B1 (unset = unlimited).
- `limit_names_setter` (de28): every dimension carries one of run, profile digest with its adopter, declared unlimited, unset. Rejects a program that drops the source.
- `below_floor_spends_nothing` (de28): below one minimal request plus final-answer and check reserves, no reservation is granted and the report is produced. Rejects a program that sends one request.
- `limit_ignores_agent_text` (de28): two contracts differing only in agent-authored entries get equal limits. Rejects an estimator or a learned limit.
- `check_reserve_kept` (de22): after any grant, one judging of every check and the final answer stay fundable in amount and time. Rejects today's B6 gate, which keeps the final answer only.
- `exhaustion_report_needs_no_request` (de22): at exhaustion or the deadline the core emits the report with no model request admitted. Rejects a program that waits on the agent's final answer.
- `effect_without_worst_case_refused` (de31d): an effect whose contract declares no worst case in a set dimension is refused. Rejects today's tool gate, which reserves one call whatever the tool spends.
- `lapse_releases_only_unlaunched` (de31d, th29c): a lapsed lease frees only reservations with no recorded start. Rejects release of every reservation at lapse (OPE035).
- `resend_needs_honoured_key_in_window` (de11, ax07): a recorded state-changing effect is launched again only under a key its contract declares honoured, inside its window. Rejects today's O7 (`Keyed{cap}`, no window).
- `approval_binds_digests` (de09): an approval allows only the effect whose kind, target and digests it carries, once; a changed digest at launch asks again. Rejects an approval that allows any later effect of the same kind.
- `no_answer_never_yes` (de09): with no answer or no principal, the decision is the declared default (wait or refuse). Rejects today's `approvals_gateway_runs_unprotected`.
- `demands_within_allowance` (de09): demands per run and account never pass the attention allowance. Rejects C10's unbounded asking.
- `heldout_return_one_bit` (th24c): what a held-out check returns to the worker is a function of confirmed or not alone. Rejects returning refuted versus undecided, or evidence.
- `irreversible_within_allowance` (de08, th26c): no effect classified irreversible is admitted once its class's count or value cap is reached; an undeclared effect reaching outside the snapshot is classified irreversible. Rejects a counter that skips undeclared effects.
- `mark_never_drops` (de12): everything an agent emits carries at least the join of the marks it read; unmarked in-scope data is private. Rejects a summary or child prompt sent unmarked.
- `objection_amends_nothing` (de14): an objection changes no term of the contract. Rejects a program that rewrites the goal on an objection.
- `park_ends_by_deadline` (de33d): every park ends no later than the deadline minus the time reserves, except one awaiting the principal in an unlimited-time run. Rejects today's provider park (up to 7 days past any deadline).
- `stop_settles_every_effect` (de07): after a stop each effect of the subtree is done, not started or interrupted. Rejects an abort that leaves a started effect with no end.
- `commitment_bound_parks` (de25): spend and irreversible effects since the last acknowledged summary never pass the run and account bounds; at the bound the run parks. Rejects a program that counts from run start.
- `summary_counts_equal_record` (de04, th18): every count in the summary equals the count of matching record entries. Rejects a summary computed from agent claims.
- `escape_flag_keeps_label` (de29b): a later escape appends a flag and changes no issued label. Rejects relabelling.
- `law_check_closure_fixed` (de30): an admitted law check's statement, definitions, axioms and binding are fixed by digest at acceptance. Rejects a proof check whose imports can change after acceptance.

Spec rows these laws change: B1, B6, B10 (time added after a passed deadline counts from now, `designs/default-limits.md`), V4, V10 (decision 2), V15 (label string), O7, C10, B12.
