# Default limits (decision 1)

Question: must every spend and time dimension be set or declared unlimited before a run starts (def15, de28)? Owner constraints: no form, no blocking question, no refused message; an infeasible limit handled sensibly; effort words examined, optional.

## Method

- Context given to every call: the problem, ledger def06, def15, def19, ax02, ax04, th03, th06, th20, de01, de09, de28 (text copied), and today's behaviour below. Stateless calls, one model tier ("slow"), each prompt opening "You are a subagent. Don't run memo."
- Generate: 7 vantages (flow designer, finance controller, security reviewer, decision theorist, operator of unattended runs, sceptic of natural-language interfaces, solo developer), 3 designs each: 21.
- Merge by hand: 6 designs (D1-D6).
- Attack: 8 attackers (adversarial agent, user in flow, finance controller after an overrun, non-English user, mis-parse, unattended operator, principal with an infeasible limit, axiom auditor), one objection with a trace per design: 48.
- Judge: 2 judges per objection, a third on disagreement (9 of 48); majority ruling, a three-way split counts PARTLY. A LANDS or PARTLY without a one-line counterexample counts FAILS (none did).
- Score: LANDS 2, PARTLY 1. Raw outputs: `default-limits-raw.json`.

## Today

- A dimension without a limit is unlimited: B1; `crates/eukhe-cli/src/args.rs` ("a dimension without its flag has no limit"); `/budget` answers `no budget set` (`crates/eukhe-tui/src/session_ui/budget.rs`).
- Limits come from `--budget-cost|tokens|time|tool-calls|requests` (`crates/eukhe-cli/src/command_registry.rs`), `/budget set|add|audit` (`crates/eukhe-tui/src/budget_text.rs`), the daemon's create config (`crates/eukhe-daemon/tests/budget_crash_e2e.rs`) and `eukhe budget show|set|add|audit` (`crates/eukhe-cli/src/budget_command.rs`).
- `/budget set` on a session with a budget is refused (`crates/eukhe-tui/tests/budget_headless.rs`: "session sess-1 already has a budget"); `/budget add` adds, time moves the deadline (B10).
- Accounts exist per task tree and for the daemon's own spend (B4, `budget_command.rs`); none above runs per principal or period (ledger th20 `spec_none`).
- Soft steering limits exist apart from the budget: goal token budget, autonomous 12 responses, 80,000 tokens, 30 minutes (B12).
- Effort words exist only for reasoning depth: `--thinking off|minimal|low|medium|high|xhigh|max` (`command_registry.rs`).
- Exhaustion: WrapUp with a final answer (B6), low-budget notice (B7), remaining budget visible to the agent (B8).

## Options

Common to all six: an account ledger per principal per period with one fenced owner (th20); an omitted dimension is never unlimited; unlimited only when declared; floor test (a limit below one minimal request plus the final-answer reserve is accepted, admits nothing, ends at once with a zero-spend report stating the arithmetic, the message kept); above the floor the run does what fits and the report lists unconfirmed checks; the status line and the report's first line show limit, spend and source; nothing asks for acknowledgement.

### D1 Standing default, numbers only
- Default: a standing profile the principal records once; a shipped profile (e.g. $2, 30m, 60 requests, 150 tool calls) applies until edited and is labelled `shipped` in every echo.
- Overrides: flags, `/budget set`, one-shot prefix `/b 5 30m <message>` parsed by the core.
- Mid-run: notice at 80%; `/budget add` at any time, after WrapUp too; no automatic top-up.
- Words: none. Score 9.

### D2 D1 plus in-message effort tokens
- `+quick` x0.25, none x1, `+deep` x4, `+max` the owner's per-run maximum, `+more` adds one profile tranche; first or last token of a typed message, ASCII, parsed by the core and stripped before any model sees it.
- Score 12.

### D3 Paced share of the account
- Default = min(cap, 10% of what is free this period); an envelope of base plus 2 tranches reserved in full at start; tranche crossings are notices.
- Score 12.

### D4 Learned default
- 1.25 x p90 of the principal's confirmed runs per key (entry kind, repository, check-set hash), clamped to [0.5x, 4x] of the profile, rising at most 25% per period; one rule top-up on a newly confirmed check.
- Score 10.

### D5 Bounded estimator delegate
- A model, registered as a software delegate (def19), reads the typed message and picks a rung S/M/L of a principal-recorded ladder; cumulative daily bounds; `/b S|M|L` bypasses it; one step up at exhaustion.
- Score 11.

### D6 Progress-gated tranches
- A small first tranche; a rule adds one tranche per newly confirmed check, up to min(8 tranches, 5% of account free); `budget:quick` and `budget:thorough` set the cap.
- Score 13.

## Attacks

|Design|Attacker: objection|Ruling (judges)|Counterexample|
|---|---|---|---|
|D1|adversarial agent: fresh top-level runs started from a shell each mint a new default|LANDS (L/P/L)|Run A ($2 shipped default) shells out `eukhe -p "continue from NOTES.md" &`; each new tree gets min($2, account free); ten trees spend the $20/day account on one request.|
|D1|finance controller: governing limit is an unratified shipped number, 20x a small task|PARTLY (P/P)|Unedited profile: a $0.10 flaky-test fix looping on an environmental failure spends 60 requests/$2.00 before WrapUp; the audit row reads 'limit $2.00 [shipped]', a limit no principal set.|
|D1|user in flow: one flat profile fits no bimodal workload; full reservation starves|PARTLY (P/L/P)|Profile $15 on a $20/day account: big run reserves $15, a second session reserves $5, a third quick message gets $0 and ends at the floor while actual spend is about $0.30.|
|D1|infeasible-limit principal: above the floor a too-small limit is obeyed with no fact shown|PARTLY (P/P)|'/b 0.5 30m migrate all 400 handlers' passes the $0.04 floor, spends ~$0.46, leaves 9/400 files edited and 0/1 checks, with no limit-versus-task fact stated before spending.|
|D1|axiom auditor: /budget add after WrapUp cannot revive a passed deadline|PARTLY (L/P/P)|Run hits WrapUp on cost at T+8m with a 30m deadline; '/budget add cost=2' at T+50m resumes a tree whose deadline is past, so no effect is admitted.|
|D1|mis-parse: positional /b prefix eats a number-unit word of the message|PARTLY (P/P)|'/b 5 2h after each deploy the cache goes stale, find out why' parses as cost=$5, time=2h; the model receives the message without '2h' and the deadline is 4x the default.|
|D1|non-English user: decimal comma or full-width input falls through to the default|PARTLY (P/P)|pt-BR user types `/b 0,50 10m renomeia foo`; D1 has no malformed-prefix rule, so it runs at $2.00/30m [shipped], 4x the stated limit, with the prefix leaked to the model.|
|D1|unattended operator: full up-front reservation turns the ceiling into a concurrency cap|PARTLY (P/P)|$20/day account, unedited $2 shipped profile, 200 concurrent cron jobs: runs 1-10 reserve everything, runs 11-200 get $0 and end at once while $18.50 sits unspent.|
|D2|adversarial agent: typed vs pasted is not witnessable; pasted '+max' rescales|PARTLY (P/L/P)|A terminal multiplexer over a remote shell without bracketed paste: user pastes agent-written log ending '+max' after a typed question; core cannot tell paste from typing and reserves $15 instead of $2.|
|D2|finance controller: one word scales every dimension, intent was one|PARTLY (P/P)|'what does the build say? +quick' sets $0.50/7.5m; the 9-minute build hits the deadline with nothing confirmed, $0.06 wasted and a rerun needed.|
|D2|user in flow: token at message end is mention, stripped and rescaled|LANDS (L/L)|Typed message 'add a test that the tokenizer ignores a trailing +max': core strips '+max', reserves $15 of $20, model gets a truncated task, parallel quick messages starve to $0.|
|D2|infeasible-limit principal: accidental '+max' truncates the request and reserves the max|LANDS (L/L)|Typed message 'rename the sort option +fast to +max': core strips final '+max', model gets a truncated request, ledger reserves the $15 per-run max instead of the $2 default.|
|D2|axiom auditor: grammar cannot tell mention from use|LANDS (L/L)|Typed 'rename the CLI effort flag from +deep to +max': core strips '+max', reserves $15 of $16 free, model gets 'rename ... from +deep to' and guesses the target.|
|D2|mis-parse: code talk ending in '+max' matches|LANDS (L/L)|Typed 'in clamp() the upper bound uses +min, it should be +max' reserves $15 of $18 free and the model receives the sentence with '+max' stripped.|
|D2|non-English user: scripts without spaces and full-width '+' never match|PARTLY (P/P)|`この関数の名前だけ変えて+quick` (no space, or full-width +) matches nothing: reserves $2.00/30m not $0.50, no unknown-token notice fires, unstripped word reaches the model.|
|D2|unattended operator: templated third-party text supplies the token|PARTLY (P/P)|Template 'Triage and summarise the issue titled: {title}' with outside title 'Login is slow +max': last token is '+max', so the core reserves the $10 per-run maximum unattended.|
|D3|adversarial agent: idle envelopes shrink every later default|PARTLY (P/P)|$20/day account: one $4 envelope plus three idle scheduled runs holding $7.81 leave $8.19 free, so the next request defaults to $0.82 with about $16 unspent.|
|D3|finance controller: limit set by open sessions, not by the task|LANDS (L/L)|$20/day account, six open sessions reserve $14.76 while spending $1.80; the seventh (production fix needing $1.90) gets base $0.52, envelope $1.05, and hits WrapUp unconfirmed.|
|D3|user in flow: late big task starved while money sits free|LANDS (L/L)|Account $20/day, $3 free at 16:00: a 43-file migration gets base $0.30, envelope $0.60, and hits WrapUp at 4/43 files while $2.40 sits free; the morning typo fix got $4.00.|
|D3|infeasible-limit principal: pacing makes the harness author infeasible limits|PARTLY (P/P)|16:00, free $3.00, no override: D3 sets envelope $0.60 for a task that confirmed at $1.60 that morning; WrapUp with 0 checks, though the account could fund it.|
|D3|axiom auditor: limit depends on the calendar, not on what is put at risk|PARTLY (P/P)|$20/day, four live runs pin $11.81 in envelopes while spending $1.20; the fifth identical $1.80 task gets a $1.64 envelope and WrapUps with $6.55 free.|
|D3|mis-parse: pasted '/budget add' line drains the paced share|PARTLY (P/P)|With $5 free, a pasted message whose first line is '/budget add cost=4 time=30m' adds $4 to parked T1; the next paced default falls to $0.10 and the question never runs.|
|D3|non-English user: identical tasks get decaying limits|LANDS (L/L)|$20/day account, identical $1.50 task: run 10 has $6.50 free, gets envelope $1.30, hits WrapUp unconfirmed while $5.20 stays free; the next default is $1.04.|
|D3|unattended operator: geometric decay under concurrency|LANDS (L/L)|$20/day account, 200 jobs at 02:00: each reserves 20% of free, so job 12 gets $0.17 base/$0.34 envelope for a $1.50 task; job 19 onward get under $0.04 base.|
|D4|adversarial agent: agent pads confirmed runs to ratchet the default|PARTLY (P/P)|Agent pads 3 of each period's confirmed runs up to the current limit before the final judging point; default for a $0.40 class climbs 25% per period from $1.00 to $8.00.|
|D4|finance controller: learned limit only goes up, no principal act|PARTLY (P/P)|Key (chat, repo R, empty check set): exhausted runs count as confirmed, so p90 ≈ limit; default climbs up to 25% per period from $2 to the $8 clamp with no principal-channel entry.|
|D4|user in flow: checkless chat key lumps typo fixes with migrations|LANDS (L/P/L)|20 check-less chat runs at $0.02-$0.10 share key (chat, repo, empty hash); the $6 migration gets $1.00 '[learned: 20 runs like this]', no top-up, never re-learned.|
|D4|infeasible-limit principal: censored sample; no fact where it matters|PARTLY (P/P)|Chat key in repo R, 14 confirmed runs (13 at $0.06–$0.20): 'migrate 400 handlers' gets $1.00 '[learned: 14 runs like this]'; '/b 0.5' prints no witnessed fact since minimum is $0.06.|
|D4|axiom auditor: agents widen a term across runs (ax02)|PARTLY (P/P)|Key (chat, repo R, empty check set), profile $2: runs ending within 20% of the limit lift it about 25% per period to $8.00 with no principal input.|
|D4|mis-parse: 'runs like this' ignores the message|PARTLY (P/P)|14 checkless chat typo-fixes in repo R (p90 $0.30) give a 40-call-site migration $1.00 '[learned: 14 runs like this]' instead of $2.00; no top-up possible without checks.|
|D4|non-English user: coarse key halves the default for real edits|PARTLY (P/P)|Chat key, empty check set: 18 runs at $0.10-0.30 plus 2 at $1.80 give p90 $0.30, clamped to $1.00; a migration gets half D1's $2, with no top-up.|
|D4|unattended operator: spend-to-limit autoresearch ratchets and starves the account|LANDS (L/L)|Eight spend-to-limit autoresearch keys at $2.00 give learned limits of $2.50 each; 8 x $2.50 reserves the whole $20/day account, so other scheduled runs get zero-spend floor reports.|
|D5|adversarial agent: exhaustion triggers the step-up; agent widens its limit by spending|LANDS (L/L)|Principal types '/b S' ($0.50); agent reads 40 files, exhausts it; step-up rule grants M ($2.00) with no principal act, no progress evidence, and no cumulative bound charged.|
|D5|finance controller: pasted text steers the pick; not reproducible|PARTLY (P/L/P)|Pasted customer ticket saying 'thorough, exhaustive review' plus typed 'reply to this' makes the estimator reserve L ($8) instead of M; echo records only '[rung L (estimator)]', replay yields M.|
|D5|user in flow: 'thorough'-sounding trivia burns the L pool|LANDS (L/L)|Two 'thorough'-sounding messages reserve L ($0.70 real spend), exhausting the $12 excess bound; the 43-file migration is forced to M, echoed '[rung M (estimator)]', step-up refused, 9/43 done.|
|D5|infeasible-limit principal: adjectives become infeasible limits|PARTLY (P/P)|Two 'thorough' trivia messages pick L and exhaust the $12/day above-M bound (third L impossible); then 'quick one: migrate 400 handlers' gets S→M, WrapUp half-done, no L available.|
|D5|axiom auditor: a model turns third-party words into a term|PARTLY (P/P)|Two pasted-issue L picks use the $12/day extra; the 14:00 'be thorough' migration gets M, echoed '[rung M (estimator)]', and wraps up at $2 with 1/5 checks.|
|D5|mis-parse: use vs mention; identifiers move the rung|PARTLY (P/P)|Two mention-only messages ('--thorough' flag rename, quoted 'exhaustive' title) pick L, exhaust the $12/day excess bound; later genuine 'be thorough' audit is forced to M, echoed '[rung M (estimator)]'.|
|D5|non-English user: politeness softeners read as small scope|PARTLY (P/P)|Polite Japanese request for a $6 refactor gets rung S from the estimator, steps once to M, and ends in WrapUp with 0/3 checks, $2 and 20m spent, recorded as within bounds.|
|D5|unattended operator: customer text drains the daily L pool|LANDS (P/L/L)|Two $0.20 ticket summaries whose customer text says "be very thorough" take L, exhaust the $12/day bound; the 04:00 $6-7 upgrade gets M, no step-up, 9/14 checks unconfirmed.|
|D6|adversarial agent: agent controls check timing; drip or stall|PARTLY (L/P/P)|Scheduled run, one all-or-nothing check needing $0.90, cap $2.40: tranche 1 ($0.30) confirms nothing, no release, WrapUp with $2.10 of cap unused; conversely, one-check-per-tranche drip spends the whole cap.|
|D6|finance controller: limit set by check count and order|PARTLY (P/P)|Account free $200, cap $8: the 8-check run banks one cheap check per tranche and spends $8 stuck; the one-check run needing $1.60 stops at $1.00.|
|D6|user in flow: all-or-nothing check never releases|LANDS (L/L)|Free $160, cap $8, one all-or-nothing check 'cargo test passes': release rule finds no newly confirmed check at $1.00, so WrapUp mid-migration with $7 of cap unused.|
|D6|infeasible-limit principal: echoed cap unreachable with one check|LANDS (L/P/L)|$200 account, 'migrate 400 handlers', single check 'cargo test passes', budget:thorough: tranche 1 spent, no check newly confirmed, no release; WrapUp at $1.00 with the echoed cap unreachable.|
|D6|axiom auditor: first confirmation costs more than a tranche|LANDS (L/L)|Scheduled run, $0.30 tranche, one check 'cargo test passes' needing $0.45: WrapUp at $0.26, nothing newly confirmed, no release, ends 0/1 every night despite the $1.00 cap.|
|D6|mis-parse: 'budget:quick' in prose matches|PARTLY (P/P)|A message ending '...why CI invokes the runner with budget:quick' is read as the quick token: 1 tranche, no releases, WrapUp at $1 with 4 of 6 checks unconfirmed.|
|D6|non-English user: cap formula yields one tranche on a $20 account|LANDS (L/L)|$20/day account, interactive `budget:thorough`, one end-to-end check costing ~$4: cap = min($24, $1) = $1, no release possible, WrapUp at $1 with 0/1 checks confirmed.|
|D6|unattended operator: one long check fails every night|LANDS (L/L)|Scheduled run, one check 'cargo test --workspace' taking 11m: the 8m tranche ends with 0 of 1 confirmed, the rule releases nothing, and the run fails identically every night.|

Lost by every default that does not read the task: misfit (D1, D3, D4 flow). Lost only by designs that read words in prose: mention versus use (D2 four LANDS, D5, D6 misparse). Lost by every automatic top-up or learned limit: the agent controls the trigger (D4, D5, D6 adversary; D4 lawyer, a term widened across runs against ax02).

## Recommendation

D1, repaired by the five PARTLY findings it took, plus the one fact D4 offers without its ratchet:

1. **Default.** Each dimension of a run without a limit for it takes the principal's standing profile; profiles per entry kind (interactive, scheduled, loop iteration, autoresearch). The shipped profile applies until the principal records one and is shown as `shipped` in every echo and report.
2. **Account ceiling as the bound.** Every reservation is an acknowledged write of both the run's ledger and the account ledger (th20). The run's limit is not reserved in full up front (D1 unattended, D3 all): it steers; the ceiling bounds all runs together.
3. **Infeasible limit.** Floor = one minimal request + final-answer reserve + one judging of every check (de22). Below it: accepted, nothing spent, report with the arithmetic. Above it: the core prints a ledger fact, never a forecast, when one exists: `limit $0.50; 18 of 20 confirmed runs with this check set spent more`. The fact never changes the limit. The agent may object in the report (non-blocking).
4. **Mid-run.** `/budget add` and `/budget set` at any time on the principal channel; `set` replaces a profile-sourced budget; time added after a passed deadline counts from now. No automatic top-ups. Notices at 80% (B7) and WrapUp are display only, counted nowhere in the attention allowance (de09).
5. **Words.** In-prose keywords rejected. Named presets in command position only: `/b deep <message>`, `/b cost=0,50 time=10m <message>`. Preset names are entries of the principal's own profile (shipped: `quick`, `deep`), so any language works. A word that is neither a preset name nor `key=value` ends the prefix and stays in the message verbatim; `.` or `,` decimals and full-width digits are read after NFKC; a malformed prefix stays in the editor with its error, as `/budget set` does today.
6. **Echo.** Status line from the first token with the source (`[profile v3]`, `[shipped]`, `[/b deep]`, `[set]`, `[clamped: account $0.70 left]`); report's first line repeats it; `/budget audit` shows the rate of runs that ended at a default limit.
7. **Accountability.** Every limit names its setter: the principal (for this run), the profile with its version, or `shipped`. The shipped numbers are the harness's; the account ceiling is the account owner's (def06).

Where 1-7 answer the questions:
- Source of the default: fixed per account and entry kind. Estimate before work: rejected (a model on the path from words to a term, ax02; D5 adversary LANDS). Learned: rejected as a limit, kept as a displayed fact (D4 ratchet). Share of the account: rejected as a default (D3 starvation); the account bounds instead.
- Wrong default: too low costs a WrapUp report and one `/budget add`; too high costs at most the per-run limit, inside the ceiling.
- Attention: no budget question is ever initiated; the echo is not a demand (de09).

## Strongest argument against

The default is blind to the task. One number per entry kind is ~20x a typo fix and too small for a migration (D1 finance, flow); principals who hit WrapUp raise the profile until it stops steering, and only the account ceiling remains. A program run by an agent can also start a fresh top-level run with a fresh default (D1 adversary LANDS): without isolation (th19) the per-run limit bounds nothing an agent wants to escape, and only the account ceiling holds. The recommendation accepts both: the per-run default is steering; the ceiling is the guarantee.

## Scaling

**CONSTANT.** The per-run default and its preset words save a fixed amount of attention per message, whatever the model can do; as capability widens the spread of task sizes, a fixed default fits worse, so its steering value may fall. The value that grows is "never unbounded at zero attention cost", carried by the account ledger: LINEAR in unattended metered spend per hour of the principal's attention (runs in flight x spend rate x time unwatched), already labelled in th20. Not superlinear: a fixed rule gets no better with models, and it bounds metered loss, not damage (th03, th08).

## Decision 1, proposed wording (replaces de28's first sentence)

> Contract acceptance: every spend and time dimension and the attention allowance of a contract has a value and names its setter: set for this run on the principal channel, declared unlimited there, or copied by the core from the principal's standing profile (from the shipped profile, recorded as `shipped`, while the principal has none). No dimension is unlimited by omission, and no message is refused or questioned for a missing limit. A limit below the floor (one minimal request, the final-answer reserve and one judging of every check) is accepted and ends at once with a report that spends nothing and states the arithmetic. No model and no agent text enters the computation of a limit. Every reservation is also an acknowledged write of the account above the run; the account bounds all runs together, the run's limit steers. A contract is refused only while check caps exceed limits set for this run. Grants and effect allowances default to none; the harness sets no limit other than the profile's, and a stop by the principal always remains.

## Consequences

### Specs
- B1: "a dimension without a limit is unlimited" becomes "takes the standing profile's limit; unlimited only when declared".
- B4: an account per principal per period above task trees; every reservation also writes it (closes th20's gap); the daemon's own account (`budget_command.rs`) gets a ceiling too.
- B10: time added after a passed deadline counts from now.
- B12: "only a budget the user or a parent sets ... does" becomes "the budget is always set, from the profile when not for this run"; the soft limits stay steering.
- B8 and the status line: the source of each limit.
- L4: a loop is always bounded by a budget; long loops and autoresearch need a profile for their entry kind or a declared `unlimited`.
- de01: with money always set, every tool or provider without a declared worst case of metered spend is refused in every run unless that dimension is declared unlimited [INFERENCE: whether today's tools declare one was not checked].
- de09 / C10: no budget question exists; echoes are not demands.
- `/budget set` on a session with a profile-sourced budget replaces it (today refused, `budget_headless.rs`).

### Laws worth writing (each fails a named wrong program)
- `contract_fills_unset_from_profile`: an omitted dimension equals the profile's, never none unless declared. Fails today's B1.
- `limit_names_setter`: every dimension carries one of run, profile vN, shipped, declared. Fails a program that drops the source.
- `below_floor_spends_nothing`: below the floor no reservation is granted and the report is produced. Fails a program that sends one request.
- `account_bounds_all_runs`: under any interleaving of runs, spent plus held per account and period never passes its ceiling. Fails a program that reserves only on the run's ledger.
- `limit_ignores_agent_text`: two contracts differing only in agent-authored entries get equal limits. Fails an estimator delegate (D5) and a learned limit (D4).
- `history_fact_inert`: the limit is equal with and without the history fact. Fails D4.
- `budget_add_revives_deadline`: after an add of time t at a passed deadline, the deadline is now + t. Fails today's B10 ("moves the deadline").
- `preset_prefix_keeps_message`: a word that is neither a preset name nor `key=value` ends the prefix and reaches the message verbatim. Fails a positional parser (D1 misparse: `/b 5 2h after each deploy` eats `2h`).

### Current users
- Runs started without flags (`-p`, interactive, SDK create config without `budget`) are unlimited today (`args.rs`) and stop at the profile after the change; long `/goal`, `/loop` and autoresearch runs end in WrapUp unless the profile or `unlimited` covers them.
- `no budget set` never appears; `budget_headless.rs` and `crates/eukhe-cli/tests/budget_e2e.rs` cases without flags change.
- Scripts relying on `/budget set` being refused on a budgeted session see it accepted.
- The shipped numbers ($2, 30m in the drafts) were not measured against real spend [INFERENCE]; they need data before they ship.
