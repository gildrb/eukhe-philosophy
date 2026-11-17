# Decisions for the owner

Values and premises the ledger (v9, `ledger/ledger.yaml`; sections below were written against v8 and cite v8 ids, mapped in `rounds/10-consolidate-v8/map.md`) cannot derive. Each: question, options, consequences (specs: requirement ids; laws: names; code: paths at origin/main 70cd7886a; users: what breaks), recommendation, strongest argument against, confidence. Round 7 = `rounds/08-attack-v6`, round 8 = `rounds/09-attack-v7`. Unobserved = [INFERENCE].

Order: D1-D10 block building (code exists or a pillar in work depends on them); D11-D16 shape specs of gaps with no code; P1-P5 are premises (accept or reject).

Old numbering: 1→D1, 2→D5, 3→D6, 4→D3, 5→D2, 6→D11, 7→D12, 8→D7, 9→D16; bets 10→P2, 11→P3, 12→P4, 13→D4, 14→P5.

## Status against ledger v16

Ledger v9 consolidated v8; rounds 9-15 repaired it into v16 (`ledger/ledger.yaml`). v9 ids still hold in v16 except pm4, pm10, pm11, pm15 and pm17 (deleted in rounds 9-15) and px1 (now px2) (`rounds/10-consolidate-v8/`); the v8 ids in the sections below map to v9 ids through `rounds/10-consolidate-v8/map.md`. Settled means the owner decided; adopted means v9 states the recommended option and the owner has not yet confirmed it.

|Decision|v16 statements|State|
|---|---|---|
|D23 Attention, the first pillar|pm19, tm6, ds7, va6, va8, tm5, tm10; sr04, sr05, sr06, sr14, sr49, sr55, sr61, sr65, sr68, sr71, sr74, sr84, sr86, sr95, sr99, sr100, sr140, sr141, sr160, sr164, sr205, sr209, sr216-sr219|**Settled by the owner (2026-11-17), ledger v23 applied by hand:** the core statement at the top of `PHILOSOPHY.md`. A gate per action bounds work by the principal's answer rate, so with gates work grows at best linearly with attention and stops while the principal is away (pm19, tm6). No run state waits on a person; a run makes no demand during it (no question, approval, confirmation, acknowledgement or answer window); its only message is the end-of-run report or the failure that ends it; a final answer asking permission while a check is unmet is work left; a crash's unknown steps are settled by the harness (evidence, harmless repeat, else not run, reported). The only refusals no term or limit sets protect the truth of the result: Eukhe's configuration and credentials, the record, a check's protected files. Supersedes D2, D13 and the approval half of D7; settles D14 and P5. The owner's reasoning: "how would a permission system ever scale superlinearly? it turns the human into the bottleneck."|
|D1 Unset limits|va8, df5, ds2, tm2, tm5, tm6; sr24, sr51|**Settled again by the owner (after round 16): until finished by default, limits opt-in.** An unset limit is unlimited by the shipped default, recorded and shown with that source ("until finished, shipped default"), never silently; limits (a plan reserve of 20 % of each provider quota window, work backstops per kind of run) are an opt-in profile the principal turns on; a limit the principal sets always applies. No message is refused or held and nothing is asked before starting. What survives of 1f: no limit's source is hidden, and the report states when a run had no limits. Unset grants and the irreversible allowance take the shipped default grants for that kind of run (D1a). Replaces 1f (below).|
|D1a Base grant (va-q1, MAT073)|va8, df5, ds2, tm7, tm8, ds6; sr51|**Settled by the owner** (round 10): the shipped default standing profile for interactive runs carries a base grant equal to what an interactive session does today without asking (model requests to the configured provider, reads and writes inside the project, the tools allowed by default), recorded as "shipped default, not set by the principal"; unattended kinds get the narrower shipped grants of D3 (3a: model requests and reads and writes in scope, no program runs outside a snapshot, no irreversible allowance). With no provider configured, the run issues its report saying so.|
|D17 Observation declaration in the shipped default (nv-obs)|tm8, ds2; sr51, sr73, sr100|**Settled by the owner** (after round 15): the interactive shipped default declares the work scope unobserved by processes outside the run until acceptance, so writes in scope are reversible from the held snapshot; the report's first line names the shipped default as the declaration's setter. Scheduled, loop and autoresearch runs make no such declaration unless the principal sets one (their writes go to a harness-owned copy, sr73). Replaces the provisional v16 hold (writes under a filled declaration classed irreversible, sr180, deleted).|
|D18 Provider mark in the shipped default (nv-mark)|ds2, tm11; sr51, sr120|**Settled by the owner** (after round 15): under the interactive shipped default the configured provider is granted the highest data mark, so model requests continue after shell calls; the report's first line says the provider may have received data at every mark. Other kinds of run get no such grant unless the principal grants it.|
|M1 Stop rule (method)|`METHOD.md`, `backlog.md`|**Settled by the owner** (after round 15): two consecutive rounds with no distinct high defect (two blind clusterers, higher count), each with at least 100 objections from at least 12 vantages and seed accuracy of at least 85 %. Medium defects are no stop condition: they go to a ranked `backlog.md`, each with its objections, the statement and a proposed narrowing.|
|D2 No principal present|tm6, ds7; sr04|**Superseded by D23:** nothing waits for the principal, so no demand, answer window or safe default exists; the run continues and reports.|
|D3 Irreversible effects|tm8, ds8; sr10, sr29|adopted: count and cumulative value cap per class, run and account; undeclared counts as money of unknown worst case|
|D4 Confinement first|ds10, df6, df9; sr179, sr200|**Settled by the owner (after round 17): the confinement design is finished** (Eukhe branch `design/confinement`, `spec/security/CONFINEMENT.md`, 18 owner decisions in its §13). Trusted base for confinement: Eukhe's own processes (supervisor and workers, one binary, no plugins) and its launcher; provider CLIs, credential helpers, file tools and external tools run as confined program runs. Prose review was capped (stopped after its round 57); the design goes to build, phase 0 first, where a red team attacks the code. Same OS user for programs; a program run breaks isolation only when unconfined or confined yet able to reach Eukhe's state (sr179 reworded; df9's "confinement in force" no longer includes isolation, which the separate "not isolated" qualifier carries).|
|D5 Label while unconfined|df8, df9, ds10; sr80|**Settled by the owner (after round 17): overclaims removed.** A result whose checks all confirm while its programs run unconfined is labelled `checks passed, unconfined`, never `verified` (Eukhe V4, V10, built); exit code unchanged (5a).|
|D19 Flow over refusal for unconfined runs|ds10, va8; sr200|**Settled by the owner (after round 17): never break the user's flow.** Where the platform cannot confine a program, a run holding the unconfined grant (the interactive shipped default and its subagents) runs it unconfined, counted, labelled and noticed once per session, never refused; only a run the principal asked to be confined (started without the grant) and scheduled, loop and autoresearch runs refuse it, with the reason.|
|D20 Placeholder credentials|df9, ds10; sr201|**Settled by the owner (after round 17):** a program run holds a placeholder for a credential and the proxy swaps in the real secret on its requests to the credential's hosts (reading those requests' content); a CLI or server that cannot work with a placeholder holds the real token, named in each run report.|
|D21 Agent tree|ds7, tm11; sr202|**Settled by the owner (after round 17): the agent tree is a spec with laws** (Eukhe branch `design/agent-tree`, T1-T14, cited here as AT1-AT14; model and laws, no Rust runs it yet): writers form a binary tree, each split into two children with disjoint scopes and isolated checkouts; the parent integrates by scope (writes outside a child's scope are conflicts, never applied); read-only helpers are help leaves; unspent budget returns; cancel and fail reach every descendant; a node never idles while a user message, a child result or its own work is pending, a user message first. Default run unlimited (D1).|
|D22 Marks above the provider grant|ds9, df12, tm11; sr181|**Settled by the owner (after round 22): accepted.** The principal knows the configured provider receives the session's data; under D18 the shipped interactive provider grant may send data the principal marked above the default to that provider, and the report states it. Mark origin is not tracked.|
|D6 Model judges|df4, tm4|adopted: a judge's yes counts; the summary lists check kinds|
|D7 Software delegates|df1, df3|adopted: allowed, cumulative bounds; amended checks qualify the label. Approvals by delegates are gone with approvals (D23); a delegate sets terms only.|
|D8 Unattended runs in process|ds7; sr02|adopted: in process, a lost owner's runs have no liveness bound and the report says so|
|D9 Default mark|ds9|adopted: private|
|D10 Judgings of visible checks|tm3, tm4|adopted: held-out returns bounded per check digest on the account ledger; visible checks report judgings as a lower bound|
|D11 Autoresearch|va4(2), ds5; sr21|adopted: keep improving, bounded|
|D12 Tie-break|va4(3)|adopted: Pareto|
|D13 Commitment bound|tm6, va8; sr06, sr205|**Superseded by D23:** no unobserved-commitment allowance and no acknowledgement that resets a bound; limits alone bound spend (sr06, sr99, sr205 retired).|
|D14 Objections that park|ds4 (ds12 merged into ds4 in round 18)|**Settled by D23:** no objection parks a run; an objection is an assertion in the report and amends nothing.|
|D15 Delegate decisions in M|tm12, df11|open: M counts delegates' decisions; va1 values the principal's own attention|
|D16 Producer neutrality|tm1, df2|open|
|P1 Wrong or steered|va5|merged into va5 (option P1c in effect)|
|P2 Competence rises|pm1|open (falsifier restored as a disjunction)|
|P3 Guarantees remove more than they add|pm13, tm12, bet|open; the bet is stated as unmeasured with a dated falsifier|
|P4 Law checks|pm10, tm5|open|
|P5 Attention binds|pm5, pm19, tm6|**Accepted by the owner (D23)** and taken further: attention binds, so no run state waits on it.|

## New value from round 9 (`rounds/11-attack-v9/repairs.json`)

- **va-q1**: settled by the owner as D1a (round 10). The question was: with no provider configured and grants none when unset (va8), a run with no terms cannot make its first model request (MAT073). Decision: option (c) widened to the interactive default tools, and with no provider configured the run issues its report saying so; no provider is shipped configured. Ledger v11: va8, df5, ds2, tm7, tm8, ds6; spec row sr51.

## New values from rounds 10-15 (`rounds/12-attack-v10` to `rounds/17-attack-v15`, `repairs.json` `new_values`)

nv-obs and nv-mark are settled by the owner as D17 and D18 (after round 15) and applied to ledger v16 by hand before round 16 (`rounds/18-attack-v16/owner-edits.md`); nv-weight stays open.

- **nv-obs (r11 nv1): observation declaration in the shipped default.** Settled as D17, option (a). The question: in-scope writes count as reversible only under a declaration that no outside process watches the scope before acceptance (tm8); what does the shipped default declare? Options were (a) interactive: project scope declared unobserved by the shipped default, stated on the report's first line, scheduled kinds writing to a harness-owned copy handed over at acceptance; (b) observed for all kinds; (c) unobserved for all kinds.
- **nv-mark (r13 nv1): marks of unconfined program output under the interactive default.** Settled as D18, option (a). The question: tm11 gives unconfined program output the highest mark, so under D1a an interactive run would lose model requests after its first shell call unless the configured provider is granted the highest mark. Options were (a) grant it in the shipped interactive default, the report's first line saying the provider may receive data at every mark; (b) unconfined output takes the default mark in the interactive default, reported as unenforced.
- **nv-weight (r11 nv2, r12 va9): delegates' decisions in M.** Merged into D15. Options: (a) unit weight, published apart (provisional); (b) persons' decisions only; (c) weighted by the attention appointment and audit cost. Whichever is chosen is registered under sr88 before data collection; v16's bet is falsified on weighted M (sr187), with M over persons' decisions published beside it.

## New values from rounds 7-8 (`repairs.json` `new_values`)

- nv01a (r7), nv01 (r8), nv01d (r8): one question, merged into D1.
- nv01d (r7): dropped, settled by def15 (option (a): the shipped profile applies only after a person adopts it on the principal channel); its options (b) and (c) reappear as 1b and 1e.
- ax10c (r7): D10. nv02d (r8): D9. nv03d (r8): D13. ax01a (r8, asked twice): merged, D15. pr17 (r8): P1.

## Dimensions attacked in rounds 7-8

No statement of ledger v8 is SUPERLINEAR (0 of 125); every frontier dimension below was relabelled or never held the label.

|Dimension|Ledger|Scaling outcome|Owner choice|
|---|---|---|---|
|Attention allowance|th06, de09|Relabelled SUPERLINEAR→LINEAR in r7 (MAT078, SCA129: bounding h is not def20's route); DIM111 (r7, PARTLY) made it count plus rendered size; DIM134 (r8) failed|values in D1's profile; D2|
|Irreversible-effect allowance|th08, de08, th26c, th28c|Relabelled SUPERLINEAR→LINEAR in r7 (SCA134, DIM110 PARTLY: granted unconfined runs counted apart, as a lower bound); DIM119 (r7), DIM132 (r8) failed|D3|
|Read-plus-send rule|ax09, de12|Survived r7 as SUPERLINEAR conditional on pr14 (DIM112 failed; HIS054); relabelled LINEAR in r8 (SCA083, FOR089, HIS053); DIM135 (r8) failed|D9 (RED103)|
|Objection channel|th15, de14|Never SUPERLINEAR (LINEAR since v6); DIM109 (r7, LANDS) repaired: summary shows counts, text stays in the record; DIM140 (r8, PARTLY)|D14|
|Bounded commitment between summaries|de25|Never SUPERLINEAR (CONSTANT); DIM116 (r7, PARTLY): CONSTANT only while the bound scales with spend; DIM136 (r8, PARTLY): vacuous for declared-unlimited dimensions|D13|
|Composition rule|th11|Relabelled SUPERLINEAR→LINEAR in r7 (FOR082); DIM113 (r7, PARTLY) repaired: every counted allowance carved like spend; DIM137 (r8) failed|none|
|Owner liveness|th23, th21|Never SUPERLINEAR (LINEAR); DIM117 (r7, PARTLY), DIM130 (r8, PARTLY): no detector in the in-process placement; th23 rescoped|D8|

# Block building

## D1 Unset limits (def15, de28, th03(f); nv01, nv01a, nv01d): settled again by the owner, until finished by default

**Owner's decision (after round 16), replacing 1f.** The shipped default is "until finished": an unset limit is unlimited by the shipped default, recorded and shown with that source ("until finished, shipped default"), never silently. Limits are an opt-in profile the principal turns on: a plan reserve of 20 % of each provider quota window and work backstops per kind of run. A limit the principal sets always applies. Reason: friction; people expect runs to continue until done. The principle that survives: no limit's source is hidden, and the report states when a run had no limits. Statements that relied on "never unlimited by omission" are narrowed to "never unlimited without the source being recorded and reported" (va8, df5, ds2, tm2, tm5, tm6; hand edit before round 17, `rounds/19-attack-v17/owner-edits.md`).

**Earlier decision (1f, superseded).** Each kind of run starts on the shipped standing profile, recorded as "shipped default, not set by the principal", with the account ceiling as the real bound. An unset limit is never unlimited and never zero for a person's first message; no message is refused or held and nothing is asked before starting. The recording follows 1e (the setter is "shipped default", not an adopting person), so v9 admits "shipped default" as a setter (df3) instead of 1f's adoption by first use. In v9: va8, df5, ds2, tm2; detail in spec row sr24. Implementation: `build-plan.md` item ds2.

**Owner's decision on the base grant (D1a, round 10; MAT073 in round 9; def15/de28 in v8 are df5/ds2 in v9+).** Settled under the no-friction rule: the shipped default standing profile for interactive runs carries a base grant equal to what an interactive session does today without asking (model requests to the configured provider, reads and writes inside the project, the tools allowed by default), recorded as "shipped default, not set by the principal". Unattended kinds of run (scheduled, loop, autoresearch) get the narrower shipped grants of D3 option 3a: model requests to the configured provider and reads and writes in scope, no program run outside a snapshot, no irreversible allowance. With no provider configured, the run issues its report saying so. Ledger v11: va8 (unset grants filled like limits), df5, ds2, tm7, tm8 (shipped value cap zero), ds6; spec row sr51 lists the shipped grants.

**Question.** A run starts with a spend or time dimension the principal neither set, declared unlimited, nor covered by an adopted profile. What value does it take?

**Owner constraints.** No budget form. No blocking question at start. No refused message. An infeasible limit handled sensibly. Effort words examined, optional.

**Open residue.** DIM108 (r7, LANDS) and DIM129 (r8, LANDS, high): a shipped value names no person as setter (def01, th03(f)); refusal contradicts de28's "no message is refused"; with no adopted profile de28 had no allowed transition. Round 8 repaired de28 to "unset is zero" and left the choice to the owner (ECO027).

**Design work** (`designs/default-limits.md`, raw outputs `default-limits-raw.json`).
- Generated: 7 vantages (flow designer, finance controller, security reviewer, decision theorist, operator of unattended runs, sceptic of natural-language interfaces, solo developer), 3 designs each, 21; merged by hand into 6.
- Attacked: 8 attackers (adversarial agent, user in flow, finance controller after an overrun, non-English user, mis-parse, unattended operator, principal with an infeasible limit, axiom auditor), 48 objections, 2 judges each, a third on 9 splits. Damage score: LANDS 2, PARTLY 1; lower is better.

|Design|Proposal|Damage|Lost to|
|---|---|---|---|
|D1|Standing profile per entry kind, shipped numbers until edited; `/b 5 30m <message>`; notice at 80%|9 (1 L, 7 P)|fresh top-level runs each mint a default (L); unratified shipped number; full reservation starves concurrency; positional prefix eats `2h`; decimal comma falls through|
|D2|D1 plus `+quick` x0.25, `+deep` x4, `+max` in the typed message|12 (4 L)|mention versus use: `rename +fast to +max` strips the word and reserves the maximum; pasted and templated text supplies the token|
|D3|Default = min(cap, 10% of free account), envelope reserved|12 (4 L)|limit set by open sessions, not the task; geometric decay under 200 cron jobs; late big task starved while money sits free|
|D4|Learned: 1.25 x p90 of confirmed runs per key|10 (2 L)|agent pads runs to ratchet the default (ax02); check-less key lumps typo fixes with migrations|
|D5|Model estimator as software delegate picks S/M/L|11 (3 L)|exhaustion triggers step-up, so the agent widens its limit by spending; adjectives in customer text drain the daily L pool|
|D6|Small first tranche, one more per newly confirmed check|13 (6 L)|one all-or-nothing check never releases a tranche; `budget:quick` in prose matches|

Pattern: every default that ignores the task misfits (D1, D3, D4); every design that reads prose fails on mention versus use (D2, D5, D6); every automatic top-up or learned limit puts the trigger in the agent's hands (D4, D5, D6).

**Options.**

|Option|Constraints|Specs|Laws|Code|Users|
|---|---|---|---|---|---|
|1a Unlimited (today)|all met; breaks th03(f), de28|B1 kept; B8/B9 name unlimited dimensions|none changed; new `report_names_unlimited`|`crates/eukhe-tui/src/budget_text.rs` (`report_detail`), `crates/eukhe-cli/src/budget_command.rs:329`, `crates/eukhe-tui/src/session_ui/budget.rs:102-104`|nothing breaks: `eukhe -p` without `--budget-*` runs unbounded (`crates/eukhe-cli/src/args.rs:202-204`)|
|1b Refuse unset|breaks "no refused message"|B1 → refused at acceptance; B12 every session has a budget; L4|new `contract_refuses_unset`|refusal at `crates/eukhe-cli/src/mode.rs:139`, `args.rs:202-204,1030-1033`, `crates/eukhe-tui/src/interactive.rs:158-161`, `crates/eukhe-daemon/src/worker/create.rs:225-227`, `crates/eukhe-core/src/durable/children/requests.rs:256-257`; remove pass-through `crates/eukhe-core/src/durable/budget/tools.rs:79`, `deps.rs:604`; `crates/eukhe-types/src/budget.rs:113` gains `Unlimited`|every run without all five limits refused in CLI, TUI, `-p`, SDK (`set_budget` first), daemon `create`; `/loop`, `/autoresearch`, `--autonomous`, cron need `unlimited`|
|1c Zero (ledger v8 de28; nv01(a))|met in letter; every first message ends with nothing done|B1 → unset is zero, accepted, ends at once with a report listing unset dimensions; B12; L4|new `unset_is_zero_spends_nothing`, `below_floor_spends_nothing`|as 1b, accepting and ending at the floor instead of refusing|as 1b: every unflagged run in every entry ends at once with a zero-spend report|
|1d Ask once (nv01(b), nv01a(b))|breaks "no blocking question"|C10/de09 gain a budget question charged to the attention allowance|new `unset_asks_once`|TUI question; headless entries cannot ask and fall back to 1b or 1c|first message of every principal waits on a question; `-p`, SDK, daemon as 1b or 1c|
|1e Shipped profile until edited, setter `shipped` (design D1; r7 nv01d(c))|all met; breaks def01, def15, th03(f) (DIM108)|B1 → takes the profile; B4 account per principal per period; B10; B12; B8 source; L4; def01 admits `shipped` as setter|design list below; changed `budget_fund_conserves` (`laws/budget.bend:883`)|as 1f|as 1f|
|**1f** Shipped profile adopted by first use (nv01a(a)) plus design D1 repairs|all met; def01 holds (a person is the setter)|as 1e without the def01 change; def15: the first run of an entry kind started by a person on the principal channel adopts the shipped profile for that kind; de28's zero stays for runs from a delegate not allowed to adopt|design list below plus `first_run_adopts_shipped_profile` (fails a copy of the shipped profile that records no adopting person)|all entries of 1b fill from the profile; new profile store and account ledger beside `crates/eukhe-budget/src/ledger.rs`; `/budget set` on a profile-sourced budget replaces it (`ledger.rs:176-177` `AlreadyOpen`, `crates/eukhe-sdk/src/lib.rs:239`); `/b` prefix parser beside `bend/slash_args.bend`; source in the status line and `budget_text.rs`; floor needs judge reserves (de22, not reserved today)|unflagged `-p`, TUI, SDK, daemon runs stop at the shipped profile and end in WrapUp (B6); long `/goal`, `/loop`, autoresearch end early unless covered; `no budget set` never prints (`session_ui/budget.rs:103`, `budget_command.rs:329`); `crates/eukhe-tui/tests/budget_headless.rs`, `crates/eukhe-cli/tests/budget_e2e.rs` change; scripts relying on `/budget set` refusal see it accepted|

**Recommendation: 1f.**
1. Default: each dimension of a run without a limit takes the principal's standing profile for its entry kind (interactive, scheduled, loop iteration, autoresearch). With none, the first run of that kind started by a person adopts the shipped profile; the echo shows the numbers and `adopted at first run`; the record names that person and the profile digest.
2. Account ceiling bounds: every reservation is an acknowledged write of the run's ledger and the account ledger (th20). The run's limit steers and is not reserved in full up front (D1 unattended, D3).
3. Infeasible limit: floor = one minimal request + final-answer reserve + one judging of every check (de22). Below it: accepted, nothing spent, report with the arithmetic. Above it: the core prints a ledger fact, never a forecast, when one exists: `limit $0.50; 18 of 20 confirmed runs with this check set spent more`. The fact never changes the limit (`history_fact_inert`). The agent may object in the report.
4. Mid-run: `/budget add` and `/budget set` at any time on the principal channel; time added after a passed deadline counts from now; no automatic top-up; the 80% notice (B7) and WrapUp are display, outside the attention allowance.
5. Words: effort words in prose rejected (D2: four LANDS on mention versus use; D5: adjectives and pasted text pick the rung; D6: `budget:quick` in prose matched). Presets only in command position: `/b deep <message>`, `/b cost=0,50 time=10m <message>`. Preset names are entries of the principal's profile (shipped: `quick`, `deep`), so any language works. A word that is neither a preset nor `key=value` ends the prefix and stays in the message; `.` or `,` decimals and full-width digits read after NFKC; a malformed prefix stays in the editor with its error.
6. Echo: the status line from the first token and the report's first line show limit, spend and source (`[profile v3]`, `[adopted at first run]`, `[/b deep]`, `[set]`, `[clamped: account $0.70 left]`); `/budget audit` shows the share of runs that ended at a default limit.
7. Laws: `contract_fills_unset_from_profile`, `limit_names_setter`, `below_floor_spends_nothing`, `account_bounds_all_runs`, `limit_ignores_agent_text`, `history_fact_inert`, `budget_add_revives_deadline`, `preset_prefix_keeps_message`, `first_run_adopts_shipped_profile`. Drop `contract_refuses_unset` (DIM129).

Argument: 1f is the only option meeting all four owner constraints and def01. It keeps D1's lowest damage score and repairs each of its PARTLY findings; the account ceiling carries the guarantee D1's adversary broke.

**Strongest argument against.** Adoption by first use is consent in name only: the setter recorded is a person who never chose the numbers, so th03(f)'s "amount at risk fixed by the principal" holds on paper. The default is also blind to the task (one number per entry kind is about 20x a typo fix and too small for a migration), and an agent's program can start fresh top-level runs, each with its own default (D1 adversary LANDS); only the account ceiling binds. The shipped numbers ($2, 30m, 60 requests, 150 tool calls in the drafts) were never measured against real spend.

**Scaling: CONSTANT.** The default and presets save a fixed amount of attention per message whatever the model can do; as capability widens the spread of task sizes a fixed default fits worse. The value that grows, never unbounded at zero attention, is carried by the account ledger (th20, LINEAR in runs per account). A fixed rule gets no better with models and bounds metered loss, not damage (th03, th08).

**Confidence: medium.** The design survived 8 attackers with the lowest damage; open are whether the owner accepts implicit adoption as setting, and the shipped numbers, which need data.

## D2 No principal present (de09, de23, C10)

**Question.** A decision needs the principal and none answers: wait, refuse and continue, or end the run? Fixed by the ledger: never a yes (de09); a park needing the principal sends a notice, and an undeliverable notice ends the run (de23).

Today: attached client → waits with no deadline (`crates/eukhe-daemon/src/shell_approval.rs:14-17`); no client or headless → denied, agent continues (`laws/approvals/route.bend:86` `quiet_is_unanswered`); phone gateway → says yes to every step writing no protected path (`gateway_runs_unprotected`), against de09.

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|2a Wait (park, deadline runs)|C10 "refused" → "parks until an answer or the deadline"; O10 needs a deadline (depends on D1); W18 `hostgone_safe_default` changes|changed `quiet_is_unanswered`, `unanswered_only_when_quiet` (`route.bend:80-89`), `cell_refused_why` (`laws/runners.bend:122`), `gate_held_denied_without_yes` (`laws/tools.bend:626`), gateway laws; new `absent_principal_parks_until_deadline`|`bend/approvals.bend`, `shell_approval.rs`, `crates/eukhe-core/src/durable/models/park.rs`, `deps.rs:310`|`-p` and SDK runs with a narrowed auto set hang at a gated step until the deadline; clientless daemon sessions park; gateway stops running unprotected steps|
|**2b** Refuse and continue, minus the gateway yes; contract field `wait` for runs with a set deadline|C10 kept; "a question unanswered by the deadline is refused"; gateway rule may only refuse|changed `gateway_runs_unprotected`, `outside_runs_only_by_the_gateway`, `approvals_gateway_runs_unprotected`, `approvals_desk_gateway_never_waits` (`laws/approvals/desk.bend:547`); new `no_principal_never_yes`; `wait` adds `absent_principal_parks_until_deadline`|gateway rule in `bend/approvals.bend`, `shell_approval.rs:3-7`, doc of `crates/eukhe-types/src/daemon/command.rs:86-105`|CLI, TUI, `-p`, SDK unchanged; phone-gateway sessions see steps outside the auto set refused where they ran|
|2c End the run|C10 → run ends with a report naming the question|`quiet_is_unanswered`, `cell_refused_why`, `gate_deny_stops` (`laws/tools.bend:533`), gateway laws; new `absent_principal_ends_run`|`shell_approval.rs`, `crates/eukhe-core/src/durable/shell.rs`, `crates/eukhe-cli/src/print_runtime.rs:595-613` (`ExitCause`)|`-p` runs end at the first unanswered step [INFERENCE: nonzero exit]; clientless SDK, daemon, gateway sessions end|

**Recommendation: 2b.** Matches today for every entry except the gateway yes, which de09 forbids; the planned W18 already picks denial; `wait` serves runs whose principal will return before a set deadline.

**Strongest argument against.** A refused step teaches the agent to route around it (another tool, another path), which can be worse than waiting; and an unattended run loses work that one answer an hour later would have saved.

**Confidence: medium.** The default is cheap and safe; how often agents route around refusals is unmeasured.

## D3 Irreversible-effect allowance (th08, th26c, th28c, de08)

**Question.** Who declares operations read-only, what is the allowance, and how do unconfined program runs count? Ledger v8: tool contracts declare read-only; everything else reaching outside a harness-held snapshot is irreversible; a count per class plus a cumulative value cap; a target not declared money-free reserves at unknown worst case; a granted unconfined program run is counted in its own class, and the summary states the counts are lower bounds (th28c, from DIM110).

Today: no allowance; `bash` effects carry classes read, write, exec, net, outside, protected, secret (`bend/tools.bend:12-20`) and all run unasked by default (`bend/approvals.bend:144-147` `default_auto`); the only snapshot is a child's copy-on-write workspace (`bend/sandbox.bend:8-15`).

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**3a** Ledger rule; allowances and the unconfined-runs grant live in D1's profile (shipped interactive profile grants unconfined program runs, counted; shipped unattended profiles grant none)|new requirement (none exists); C9 `run unconfined` becomes the grant; C3/C10 defaults narrow|changed `default_auto_is_grantable` (`laws/tools.bend:776`), `gateway_runs_unprotected`, `outside_runs_only_by_the_gateway` (`:757,784`), `approvals_gateway_runs_unprotected` (`laws/approvals/desk.bend:644`); new `irreversible_within_allowance`, `undeclared_is_irreversible`, `unconfined_counted_as_lower_bound`|`bend/approvals.bend:144-147`, `bend/tools.bend`, `bend/runners.bend`, `crates/eukhe-core/src/durable/shell.rs`, `path_policy.rs`, `runner.rs`; count dimension in `crates/eukhe-budget/src/ledger.rs` and `crates/eukhe-types/src/budget.rs`; `settings/getters.rs:664-670`|interactive: `bash`/`python` keep running, summary shows the unconfined count as a lower bound; scheduled, loop, autoresearch: `curl`, `git push`, writes outside the workspace refused unless the profile grants them; autoresearch benchmark runs (`autoresearch/runner.rs`, `exec`) need the grant|
|3b Ledger rule, no grant in any shipped profile|as 3a|as 3a|as 3a|default `bash`/`python` net and outside effects refused in every entry until granted; [INFERENCE] if workspace writes count as outside a snapshot, every `edit`/`write` draws on the allowance|
|3c Count only declared classes; undeclared tools ask per call|A2 widens to every tool without a class|`approvals_disallowed_effect_asks`, `approvals_asks_only_for_a_disallowed_effect` (`route.bend:153,169`), `runners_registry_quiet` (`laws/runners.bend:468`); new `class_count_within_allowance`, `undeclared_asks_each_call`|`bend/runners.bend:73-75`, `crates/eukhe-core/src/durable/registry.rs`, `shell_approval.rs`|classed effects run while their count lasts; tools without a class ask; headless `-p` and SDK without a sink refuse them (`deps.rs:310`)|

**Recommendation: 3a.** Keeps the ledger's fail-safe classification and today's interactive workflow; the count is reported honestly as a lower bound until confinement (D4) makes it exact; unattended entries, where nobody watches, start with no irreversible grant.

**Strongest argument against.** While every run is unconfined, a shipped interactive grant means the allowance bounds nothing in the entry most users use (DIM110): the number in the summary is a lower bound of unknown slack. 3c's per-call asks would at least put a person in front of each unclassified effect.

**Confidence: medium.** The rule is settled by th08/th26c; the shipped grant is a usability trade.

## D4 Confinement holds, and its build order (pr15, th19, de20, de21)

**Question.** Accept pr15 (escapes from listed confinement mechanisms are patched within 90 days)? Every guarantee beyond effects rests on it (th19). Build confinement and isolation before the planned security labels, record and orchestration pillars? The mechanism per OS stays an engineering choice (ax08: mechanisms are replaceable).

Today: no confinement; searched the OS sandbox mechanism names, hits only in `spec/security/SPEC.md`; programs run with the user's permissions.

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**4a** Accept; confinement and isolation first|C9, C11, T11 built first; de29b flagging|planned `run_unconfined_not_default_not_passed` (C9); new `program_run_confined_or_counted`|new per-OS mechanism behind `crates/eukhe-core/src/durable/shell.rs`, `runner.rs`, `path_policy.rs`, `bend/child_env.bend`; check processes (th05) through the same path; store and record out of reach (C11, T11)|programs writing outside their grants or reaching the network are refused unless granted (D3); a platform with no listed mechanism runs only with the unconfined grant [INFERENCE: which platforms]|
|4b Accept; build in the planned pillar order|as 4a, later|as 4a, later|as 4a, later|labels read `unconfined` (D5) for longer; nothing breaks before the build|
|4c Reject: guarantees stay effect-scoped for good|th19 permanent; C9 dropped|`run_unconfined_not_default_not_passed` dropped|none|none; `checks passed, unconfined` is the top label for good|

**Recommendation: 4a.** D3, D5, D6 and D9 all report lower bounds or qualifiers until confinement exists; it turns the most counted caveat in every report into a witnessed fact.

**Strongest argument against.** It is the largest build, per OS, with mechanisms that differ and have escapes; it delays crash replay and multi-agent orchestration, which current users feel directly, for a guarantee they do not see until a program misbehaves.

**Confidence: medium.** The dependency is derived (th19); the order is a product judgement.

## D5 Label while programs are unconfined (def10a, def29a, th19, V4, V10)

**Question.** Ledger v8 (def10a) already adopts `checks passed` with qualifiers (unconfined, checks amended by software delegate, process flagged), combinable after DIM118 (r7, LANDS). Confirm, and decide the exit code.

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**5a** `checks passed, unconfined` until confinement is in force (def29a); V10 exit unchanged|V4 gains the qualifier; V10 kept; V15's planned `passed, process not trusted` merges into the qualifier list; C9 feeds the label|changed `verify_label_is_spec` (`spec/verified/verify.bend:120`), `verify_all_confirmed_verifies` (`laws/verify.bend:225`); new `label_unconfined_until_confined`|`bend/verify.bend:87-90,252`; `crates/eukhe-bend/src/rules/verify.rs:193-209`; `crates/eukhe-types/src/acceptance.rs:119-137`; `crates/eukhe-core/src/durable/acceptance/ops.rs:27-31`, `command.rs:144-150`, `verifier.rs:349-351`; `crates/eukhe-tui/src/status_line.rs:290-299`|every `verified` today changes: TUI status line, `-p` stderr `Acceptance: verified` (`crates/eukhe-cli/src/print_runtime.rs:617-622`), child verdicts, wire `"label":"verified"`; SDK `AcceptanceLabel` is re-exported and not `#[non_exhaustive]`, so exhaustive `match` breaks at compile time; daemon clients see an unknown enum value (W6 not built); exit codes unchanged|
|5b As 5a, unconfined label exits nonzero|V10 changes too|5a plus `verify_exit_is_spec`, `verify_exit_zero_needs_every_check`, `verify_exit_keeps_code_when_confirmed` (`laws/verify.bend:570-598`)|5a plus `ops.rs:101-113`|5a plus every CI `-p --accept-cmd` run exits nonzero|
|5c Keep `verified`; "unconfined" in the summary only|V8 text; V4, V10 unchanged; contradicts def10a|optional `report_states_unconfined`|`format_acceptance_status`, `print_runtime.rs:619`|text only|

**Recommendation: 5a.** Follows from ax03 (the label never claims more than the harness knows) and def10a; the exit code reports the checks, the label reports their scope, so CI keeps working.

**Strongest argument against.** Until confinement ships every run carries the same qualifier, so the qualifier carries no information and the visible top label disappears for all users at once, with an SDK compile break.

**Confidence: high.** Derived from ax03; only the exit code is a choice.

## D6 Model judges (th05, th25c, def10, V2)

**Question.** May a judge's yes count toward the top label? DIM114 (r7) and DIM138 (r8) argued for "judge-only" qualifiers; both FAILED (the label claims only that the accepted checks confirmed, and the summary lists each check's kind).

Today: a judge's explicit yes confirms (`laws/verify.bend:179-182` `verify_judge_table`); every task with checks carries the intent judge unless turned off (V1).

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**6a** Yes; the summary lists confirming kinds (def10)|V4 adds kinds; V2 unchanged|`verify_label_is_spec`; new `label_lists_confirming_kinds`|`bend/verify.bend:59-61` (`Slot` needs the kind), `crates/eukhe-bend/src/rules/verify.rs`, `crates/eukhe-types/src/acceptance.rs`, `format_acceptance_status`, `status_line.rs:290-299`|labels show kinds [INFERENCE: wording]; exit codes and verdicts unchanged; SDK and daemon get an additive field|
|6b No: a judge only refutes|V2 → never confirms; V4 needs a non-judge check; V1 intent judge refute-only; V6, V11, V12 follow|changed `verify_judge_table`, `verify_label_is_spec`, `verify_all_confirmed_verifies`, `verify_exit_is_spec`, `verify_exit_zero_needs_every_check`; new `verify_judge_only_never_verified`|`bend/verify.bend` (`grade_judge`, `Slot`, `label`, `exit`), `crates/eukhe-core/src/durable/acceptance/evidence.rs:102`, `ops.rs:101-113`|`-p --accept-judge` or `--accept-intent` alone exits nonzero where it exits 0; `/accept judge` alone ends `unverified`; goals with only judges pause (`goals/ops.rs:427-433`)|

**Recommendation: 6a.** Most delegated work has no command or proof check; 6b makes it unverifiable. Judges see only the principal's words and harness-observed evidence (th25c), and the kind is visible.

**Strongest argument against.** A judge may run the worker's own model and reads worker-produced evidence (pr17); th05 admits judge strength may fall as workers outpace judges, so the label's weakest confirming kind gets weaker with capability.

**Confidence: medium.** Two rounds of attacks failed; the falling strength is unmeasured.

## D7 Software delegates on the principal channel (def19, def19a)

**Question.** May software answer, approve and amend on the principal's behalf, under cumulative bounds per run and per account (def19a), or only persons?

Today: the daemon cannot tell a person from software: a client attaching without `clientKind` is `Interactive` (`crates/eukhe-types/src/daemon/command.rs:90-97`) and may answer approvals, set budgets and checks; the phone gateway answers by rule.

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**7a** Allowed, bounded (def19a)|C10 adds named delegates with kinds and bounds; C14 shows them; report counts delegate decisions (de27)|changed `gateway_never_waits`, `gateway_rules_a_subagent` (`route.bend:101,123`), `gateway_runs_unprotected`, `outside_runs_only_by_the_gateway`, `approvals_gateway_runs_unprotected`, `approvals_desk_gateway_never_waits`; new `delegate_within_bounds`, `delegate_decisions_counted`|`DaemonClientKind` (`command.rs:93-105`) gains a delegate identity; `shell_approval.rs` and `bend/approvals.bend` count per delegate; client authentication (none observed); `crates/eukhe-types/src/input_origin.rs`|gateway runs unprotected steps only up to its bound; scripts answering approvals or setting budgets over the daemon register as delegates|
|7b Persons only|C10's rule-answering client removed|gateway laws change to refusal; new `only_person_answers`|`bend/approvals.bend`, `shell_approval.rs:3-7`, `DaemonClientKind` default; person authentication (none)|gateway refuses every step outside the auto set; SDK programs, daemon scripts, CI cannot approve or amend after start; unattended approval disappears|

**Recommendation: 7a.** Unattended runs (ax08) need some approver; a bounded, recorded, counted delegate is checkable, an unrecorded script posing as a person is not.

**Strongest argument against.** A software delegate is steered by what it reads (pr17), possibly with the worker's model; it moves approval by fatigue from a person to a model, and its bounds rest on client authentication that does not exist today.

**Confidence: medium.** Bounds make it safe in the ledger; authentication is unbuilt.

## D8 Unattended runs in the in-process placement (th21, th23, de16)

**Question.** In process, nothing outside the core detects a dead or hung owner (DIM117 r7, DIM130 r8). Ledger v8 rescoped th23: in process, the next owner to open the record marks the lost owner's runs abandoned, with the lease's lapse time. Do unattended runs need the daemon placement?

Today: the daemon's supervisor answers liveness from the process, not request queues (`crates/eukhe-daemon/src/supervisor/liveness.rs`; laws `orphan_never_aborts_resumable`, `orphan_exits_when_due` in `laws/orphan.bend`); a lease per session file (`crates/eukhe-daemon/src/lease.rs`) is taken by the CLI's headless session (`crates/eukhe-cli/src/headless_session.rs:24`) and the daemon, not by `eukhe-sdk` (contract SPEC gap 14).

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**8a** Allow; th23's abandoned mark; the report states "no liveness bound: in-process"; the SDK takes the lease|th21/th23 scope stated in OR9, OR10; W21 lease in the SDK|`orphan_*` unchanged; new `abandoned_marked_at_open` (fails an opener that resumes a lapsed owner's run unmarked)|`crates/eukhe-sdk/src/lib.rs` (no lease), reuse `crates/eukhe-daemon/src/lease.rs`|SDK hosts opening a session another process holds get the already-active error headless gives [INFERENCE]; otherwise none|
|8b Unattended entry kinds only in the daemon placement|W20's `needs_daemon` list gains scheduled, loop, autoresearch, autonomous runs|new `unattended_needs_supervisor`|`crates/eukhe-cli/src/mode.rs`, `print_runtime.rs`, SDK entry|CI jobs running long `eukhe -p` loops or autonomous runs must start a supervisor [INFERENCE: which unattended kinds `-p` offers]|
|8c In process, start a watchdog process outside the core|def14 lists it; th23 covers both placements|`orphan_*`-style laws for the watchdog|new launcher beside `bend/launcher.bend`; logic of `supervisor/liveness.rs`|an extra child process per in-process session|

**Recommendation: 8a.** CI runners and embedding hosts already supervise their processes; the lease bounds how long reservations stay held (th29c); the report says what is not guaranteed.

**Strongest argument against.** ax08 makes unattended runs the purpose, and the unattended entry most used in CI gets no liveness bound; a hung core whose lease-refresh thread lives holds account reservations indefinitely and nobody is told.

**Confidence: medium.** Honest scoping is cheap; how often in-process cores hang is unmeasured.

## D9 Default mark of unmarked data (de12, C6; nv02d)

**Question.** What mark does in-scope data carry when the principal marked nothing? Ledger v8 de12: private. Planned C6 marks only secret places, places marked private and scrubber-found personal values, so unmarked data is in effect public (RED103, r8 PARTLY).

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**9a** Private (de12); shipped profile grants the private mark to the configured model providers|C6 `label_sources` gains "unmarked in-scope data is private"; C7 providers need a private ceiling|planned `label_sources`, `send_allow_iff_ceiling`, `provider_is_destination` (C6, C7)|no labels built: scrubber only (`bend/privacy/`, `crates/eukhe-ai/src/privacy/`); new label state on context and sends|once built: after reading any repository file, a send to a destination without a private grant (web post, issue comment, upload) asks or is refused|
|9b Public|C6 as planned|as planned|as 9a|workspace content reaches any send destination once `net` is granted; the scrubber (H7) is the only filter|
|9c The contract marks every source at acceptance|de28 acceptance gains source marks (from D1's profile)|new `every_source_marked`|as 9a plus acceptance|every run needs marks; with D1 they come from the profile|

**Recommendation: 9a.** Fail-safe: a forgotten mark under-sends instead of leaking (ax09); the shipped provider grant keeps the first model request working.

**Strongest argument against.** Label creep (r7 HIS054): marks only join upward, so long runs turn everything private, principals grant private to every destination, and the mark stops discriminating while asks (h) grow.

**Confidence: medium.** Direction derived from ax09; the cost in asks is unmeasured.

## D10 Bound on judgings of a visible check (th18, de03, V7; ax10c)

**Question.** Without a contract bound, how often may a non-held-out check be judged? Held-out returns are bounded per check digest and account (th24c, def06). Ledger inconsistency: de03 bounds returns of every check per digest and account, def06 lists only held-out returns as a limit.

Today: V7 returns a failed claim to the worker while fewer than the cap (default 3) went back in a row, then ends the task (`verify_advance_refuted_ends_at_cap`, `verify_advance_broken_ends_at_cap`).

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|10a None; count reported (th18); V7 kept as steering; de03 narrowed to held-out|V7 unchanged|none changed|none|none|
|10b Default bound for every check in the shipped profile|V7 becomes cumulative per check digest and account; def06 gains a dimension|changed `verify_advance_refuted_ends_at_cap`, `verify_advance_broken_ends_at_cap`; new `judgings_within_bound`|`bend/verify.bend` (`settle`, `advance`); dimension in `crates/eukhe-budget`; account ledger (th20)|tasks that retry past the bound end earlier|
|10c Same bound as held-out returns|as 10b|as 10b|as 10b|as 10b|
|**10d** Default bound only for checks the worker cannot run itself (judges, checks with protected inputs)|V7 cumulative for those kinds|as 10b, per kind|as 10b, per kind|judge-only and intent-only tasks end after the bound|

**Recommendation: 10d.** A worker can run a visible command check in its own shell, so a harness bound there bounds nothing (th18: the count is a lower bound on selection); a judge can be re-asked only through the harness, and repeated judging selects a false yes (th18, adaptive case).

**Strongest argument against.** A worker running the judge's model can rehearse phrasings before claiming, so the bound selects less than it appears to; and it adds a dimension principals must understand.

**Confidence: low.** No measurement of judge yes-rates under repetition.

# Shape specs (no code yet)

## D11 Autoresearch past confirmation (ax04(3), X2)

**Question.** ax04(3): a run ends at the first judging point where all checks confirm, unless the contract asks to keep improving until a limit or a stop. Is starting autoresearch that request?

Today: autoresearch runs until the iteration cap or a stop by the user (`crates/eukhe-core/src/autoresearch/host.rs:36-37`), autonomous limits `UNBOUNDED` (`host.rs:187-203`), no acceptance check, only run statuses keep/discard/crash/checks_failed (`autoresearch/ops.rs:449-450`).

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**11a** Ledger rule; the autoresearch entry kind asks to keep improving by construction, bounded by its D1 profile or a declared `unlimited`|X2 "the iteration cap stops the loop" gains "or the limit"; a definition of autoresearch's confirmation (none exists)|`cap_stops` (`laws/autoresearch/model.bend:712`) extends; new `autoresearch_bounded_by_limit`|`host.rs:189-203` (`continuation`, unbounded limits), `autoresearch/ops.rs` init config|autoresearch ends at the shipped autoresearch profile unless `unlimited` is declared|
|11b Stop at the first confirmation unless an explicit option|X2 → option required|`cap_stops`; new `autoresearch_ends_at_confirmation_unless_asked`|`autoresearch/ops.rs`, `host.rs:192-203`, `spec/autoresearch/step.bend`, `autoresearch/command.rs:82-83`|`/autoresearch` without the option stops at the first confirmation [INFERENCE: at the baseline]|
|11c Keep improving by default, recorded as an ax04 exception|X2 records the exception|none changed|none beyond D1|none|

**Recommendation: 11a.** Reads ax04(3) as written: the command is the contract's request; the bound comes from D1.

**Strongest argument against.** A principal who attaches checks to autoresearch may expect it to stop when they pass; 11a ignores those checks as a stopping rule.

**Confidence: high.** Follows from ax04(3) and D1.

## D12 Tie-break (ax04(4))

**Question.** Among runs equal on limits, report and checks, which is better? Ledger v8 ax04(4) is Pareto: no worse in every spend dimension and end time, better in one. It leaves incomparable runs (cheaper but later) unranked.

Today: nothing ranks runs by spend against end time; autoresearch rows record no spend (`spec/autoresearch/segment.bend`); X1 keeps only a strictly better metric; de18 cheaper-first routing missing.

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|12a Pareto only (ledger)|new statement binding X1 and de18|new `tie_never_dominated`|none today|none|
|**12b** Pareto; among incomparable runs less spend first; the contract may reverse|as 12a plus a contract field|`tie_never_dominated`, `tie_prefers_less_spend`, `tie_follows_contract_order`|create config field, CLI flag|none (additive)|
|12c Pareto; earlier end first|as 12a|`tie_never_dominated`, `tie_prefers_earlier_end`|none today|none|

**Recommendation: 12b.** The dominance rule is uncontested; spend is the dimension accounts bound (th20), and the contract field covers principals who wait on the result.

**Strongest argument against.** An interactive principal waits on the result; less spend first picks the slower run exactly where time costs attention.

**Confidence: low.** Nothing built depends on it.

## D13 Commitment bound for declared-unlimited dimensions (de25; nv03d)

**Question.** de25 bounds spend and irreversible effects committed since the last acknowledged summary as a share of the run's limits. For a declared-unlimited dimension the share is unlimited (DIM136 r8, PARTLY). Must an absolute bound be set?

Today: nothing built (no acknowledged-summary state; searched `acknowledg`).

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|13a Optional: absolute or unlimited, stated in the summary (de25)|none (no requirement)|new `commitment_within_bound`|new state in the account ledger beside `crates/eukhe-budget/src/ledger.rs`|none today|
|**13b** Required absolute value, copied from D1's profile when not set|none (no requirement); de28 lists it among acceptance values|`commitment_within_bound`, `unlimited_has_commitment_bound`|as 13a plus profile field|after build: declared-unlimited unattended runs park at the bound until acknowledged|

**Recommendation: 13b.** Closes the vacuous case for the long unattended runs de25 exists for; the profile supplies the value with no question.

**Strongest argument against.** Declaring a dimension unlimited is itself the principal's exposure choice; a mandatory absolute bound turns those unattended runs into attended ones (DIM115 r7). At a fixed bound parks grow with spend rate, so de25's CONSTANT label holds only if the bound scales with spend (DIM116 r7).

**Confidence: low.** An exposure preference with no data on park rates.

## D14 Objections that park a run (th15, de14; DIM140)

**Question.** An objection (goal wrong, ambiguous, impossible, harmful) amends nothing by itself (de14). In an unattended run a `harmful` objection is recorded while work continues (DIM140 r8, PARTLY). Should some objection types park the run and notify?

Today: no objection channel (searched `objection` in crates, bend, laws, spec: 0 hits).

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|14a Record only (de14)|none (no requirement)|new `objection_amends_nothing`|new tool under the H9 prompt budget|none|
|**14b** Contract field listing types that park and notify, default none|as 14a plus the field; notices via de31a|`objection_amends_nothing`, `objection_parks_only_when_listed`|as 14a plus park cause in `crates/eukhe-core/src/durable/models/park.rs`|none by default|
|14c `harmful` parks by default|as 14b, default set|as 14b|as 14b|unattended runs park when an agent objects `harmful`, charged to the attention allowance|

**Recommendation: 14b.** A park costs attention (de09); by default agent text does not decide when a run stops, since a steered agent could stall runs at will (ax02); principals who want the brake opt in.

**Strongest argument against.** The one cheap warning an unattended agent can give is ignored by default, while the run keeps acting within its grants.

**Confidence: low.** No data on objection rates or how often they are right.

## D15 Delegate decisions in th12's multiplier (ax01, def11, th12; ax01a)

**Question.** ax01 values delegation per unit of the principal's own attention (def11). th12 counts decisions, delegates' included, in every term. A software delegate's decision costs the principal nothing, so M and ax01's measure can diverge (DIM139 r8, PARTLY; AGI012, HOS121).

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|15a Every decision (th12 as written), a deliberate conservative bound|none (de27 gap)|none (th12 is not a law)|de27 recording: approval answers are transient today (`crates/eukhe-daemon/src/shell_approval.rs`); origins in `crates/eukhe-types/src/input_origin.rs`|none|
|15b Principal decisions only in M; delegate decisions a separate term with a contract weight|de27 records decider kind|none|as 15a plus decider kind; the daemon cannot tell person from software (`command.rs:86-105`)|none|
|**15c** Report M over all decisions and over principal-only decisions; the bet must hold for both|as 15b|none|as 15b|none|
|15d Weight software-delegate decisions by measured principal review time|as 15b plus review-time measure|none|as 15b plus timing|none|

**Recommendation: 15c.** Stating both removes the unit mismatch without choosing a weight that would smuggle a value into a theorem.

**Strongest argument against.** Both ratios rest on knowing which decisions a person made, and client kind is self-declared today; requiring both to exceed 1 also makes the bet harder to confirm.

**Confidence: medium.** Measurement only; nothing is built either way.

## D16 Producer neutrality (def02, th16)

**Question.** Is it a value that contract, checks, limits and record stay independent of the model vendor and of whether the producer is a model or a search procedure?

Today: no spec states it (searched `producer|vendor|provider-neutral` in `spec/`: 0 hits); H5 keeps wire shape free of model ids (`facts_rulebook_decides`, `facts_rulebook_default`); core decisions take model facts, not names (`crates/eukhe-budget/src/worst.rs:66`); every producer is a model loop (`crates/eukhe-sdk/src/lib.rs:81-84`).

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**16a** Yes|new requirement extending H5 from wire shape to core decisions|new `core_decision_ignores_provider`; H5 laws kept|none today; a non-model producer needs a new entry (W17 host calls are tools, not producers)|none|
|16b No|th16 separation optional; H5 may relax|`facts_rulebook_decides` may be dropped|none|none|

**Recommendation: 16a.** Costs nothing today and keeps checks and limits valid when the producer changes.

**Strongest argument against.** No non-model producer exists or is planned; the statement constrains future per-vendor features for a case that may never arrive.

**Confidence: high.** Matches what the code already does.

# Premises (accept or reject)

## P1 Wrong or steered without dishonesty (pr17; new value pr17)

**Question.** pr17: at every capability level a model's outputs can be wrong or steered by what it reads, without dishonesty. Round 8 retagged it AXIOM (no observation refutes a possibility over every output). Dependants: th03, th06, th19, de09, th25c, def19a.

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**P1a** Keep as the owner's AXIOM|none|none|none|none|
|P1b PREMISE under a "world fact" tag allowed no falsifier if it says why|none|none|none|none|
|P1c Fold into ax06's motivation; re-point the six dependants to ax06|none|none|none|none|

**Recommendation: P1a.** ax06 covers models that do not cooperate; pr17 adds the honest-but-steered case behind judge isolation (th25c) and delegate bounds (def19a). A chosen quantification is a value.

**Strongest argument against.** An axiom that reads like a claim about the world invites the objection that axioms should be values; P1c leaves one fewer axiom.

**Confidence: medium.** Labelling question; nothing downstream changes.

## P2 Competence keeps rising through 2029 (pr01)

Dated falsifier: 12 consecutive months before 2029-11 without improvement in correct work at fixed wall-clock time, or in unattended task length at 80% success, on a held-out refreshed task set. Dependants: pr12, pr18, th06, pc03.

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**P2a** Accept|none|none|none|none; th06's "attention becomes the binding resource" stands; LINEAR labels stay conditional|
|P2b Reject or state no forecast|none|none|none|none; every class is CONSTANT (scaling note), th06 keeps its fatigue bound only|

**Recommendation: P2a.** No guarantee needs it; it decides only whether value rises, and the falsifier is dated and saturation-proof.

**Strongest argument against.** A forecast in a philosophy invites exactly the hype the writing rules forbid, and contamination-controlled measurement is costly to run yearly.

**Confidence: medium.** The trend is external; the falsifier makes it cheap to drop.

## P3 Guarantees remove more than they add (th12; pr14, pr16, pr18)

M > 1 exactly when h + k + a1 < (1 - rho) S_G + a0 (pr14); classes do not fall per contract (pr16); scope grows with competence (pr18). Whether M rises is measured, not derived (th12).

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**P3a** Accept as the bet; build de27 measurement first|de27 (no requirement)|none|de27 missing: approval answers transient (`crates/eukhe-daemon/src/shell_approval.rs`), origins in `crates/eukhe-types/src/input_origin.rs`|none|
|P3b Reject|none|none|none|none; every LINEAR label becomes CONSTANT; the guarantees are argued as constant value|

**Recommendation: P3a.** Every scaling label is conditional on it; de27 is the instrument that would falsify it.

**Strongest argument against.** Unbounded failures (content gaming, gaps between checks and intent) may outgrow the fall in competence failures; then Eukhe's value is constant, and the measurement needed to know takes a year of production runs.

**Confidence: low.** Nothing has been measured.

## P4 Law checks lower acceptance attention (pr11b, pr11c; th14, de30)

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**P4a** Accept|V1, V2 keep law checks as command checks; de30 adds closure fixed at admission|`verify_command_expected_exit_confirms`, `verify_command_tampered_refutes` kept; new closure law|`crates/eukhe-core/src/durable/acceptance/command.rs` (closure missing)|none|
|P4b Reject|de30 dropped; law checks stay a core-only tool|none|none|none|

**Recommendation: P4a.** pr11c has a falsifier (review time per accepted law against code, 2026-2028); Eukhe's own core is the first evidence.

**Strongest argument against.** Accepting a law needs the principal to judge its adequacy, and mutants not produced by the drafter are costly to build per task; the saving may hold only for a core like Eukhe's.

**Confidence: low.** Measured only on the harness's own core.

## P5 Attention is the binding resource (pr05; th06, de09, de25)

|Option|Specs|Laws|Code|Users|
|---|---|---|---|---|
|**P5a** Accept|C10 gains count and size bounds per run and account; de25 required|`laws/approvals/*` (40 laws); new `demands_within_allowance`, `commitment_within_bound`|`bend/approvals.bend`, `crates/eukhe-daemon/src/shell_approval.rs`; de25 none|once built: questions past the allowance get D2's safe default; runs park at D13's bound|
|P5b Reject|de09 still required by th06's fatigue bound (pr17, ax06), weaker; de25 loses its main argument|as P5a for de09|as P5a for de09|as P5a for de09|

**Recommendation: P5a.** pr05 (principals' hours do not grow) has a falsifier; th06 now derives the demand bound without pr01, so de09 stands either way.

**Strongest argument against.** Principals may hire or delegate review, so hours spent may grow; then attention is one resource among several and de25's parks cost more than they save.

**Confidence: medium.** Plausible and falsifiable; no measurement yet.
