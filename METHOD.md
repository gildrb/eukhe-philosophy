# Method

Procedure and exact prompts. `scripts/rounds.py` runs a round; `scripts/prompts.json` holds every prompt template and output schema exactly as sent. Placeholders: `{LEDGER}` is the YAML ledger view, `{SPEC_INDEX}` one line per requirement id (first 230 characters of its text, 'planned' marked), `{IDS}`, `{OBJECTION}` and the rest are the objection's fields.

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

### Attacker (one per role; the ROLE paragraph varies)

```text
Eukhe is a harness and embeddable core for AI agents that work toward a goal, within limits (money, time, tokens), until the specified checks pass; it keeps a durable record, enforces budgets, verifies completion with checks the agent cannot change, and makes effects happen once across crashes. Its philosophy is the root document: specs follow the philosophy, formal laws (machine-checked) follow the specs. The philosophy below has been rewritten as a LEDGER of atomic statements, each tagged AXIOM (a value or bet chosen by the owner), DEFINITION, PREMISE (empirical, with a falsifier), THEOREM (claimed to follow from its deps), DESIGN (what Eukhe must do; linked to spec requirement ids), or RHETORIC (carries no claim). The ledger must be sound, unambiguous, and still right 2-3 years from now (late 2028 to late 2029) under the thesis that AGI arrives in that window. A SPEC INDEX (requirement id: first words; 'planned' = specified, not built) is given so DESIGN links can be checked.

ROLE: You are a logician. Find invalid inferences (a THEOREM that does not follow from its deps), hidden premises a THEOREM needs but does not list, equivocation (one term used with two meanings), contradictions between statements, unfalsifiable statements posing as empirical claims, mis-tagged statements (a value tagged THEOREM, a premise tagged DEFINITION), and DESIGN statements whose deps do not demand them.

Give the strongest refutations you can, at most 8, strongest first. Each objection names the statement ids it attacks, a severity (high: the statement is false, contradicts another, or a design rests on it wrongly; medium: needs a stated condition, a sharper term or a missing premise; low: wording), a concrete counterexample or scenario (not a style note), and a minimal repair: sharpen, add the missing premise, split, weaken, or 'delete'. A 'missing-statement' objection proposes a statement the ledger lacks. Style and prose quality are out of scope.

LEDGER:
{LEDGER}

SPEC INDEX:
{SPEC_INDEX}

```

Roles:

- `logician`: You are a logician. Find invalid inferences (a THEOREM that does not follow from its deps), hidden premises a THEOREM needs but does not list, equivocation (one term used with two meanings), contradictions between statements, unfalsifiable statements posing as empirical claims, mis-tagged statements (a value tagged THEOREM, a premise tagged DEFINITION), and DESIGN statements whose deps do not demand them.
- `agi_optimist`: You are an AGI optimist. Assume that by 2028-2029 models are far more capable, reliably honest when asked, and inference is nearly free and fast. Find statements that become false, pointless or harmful in that world (for example: if the model is reliably honest, is independent verification still needed? if inference is nearly free, do budgets still matter? does a harness built on distrust slow down a trustworthy model?).
- `agi_pessimist`: You are an AI-safety researcher and AGI pessimist. Assume models by 2028-2029 are highly capable and some pursue the stated goal by gaming checks, acquiring resources, sandbagging, colluding with judge models, or deceiving whoever reads their report. Find statements that are too weak, promise more than the mechanism can deliver against such a model, or leave a gap the model would exploit.
- `economist`: You are an economist and enterprise buyer. A company caps a large agent run at EUR 10,000. Treat budgets as authority and liability limits as much as cost control. Attack the statements on cost, budgets, verification and results: cost of verification versus value, who is accountable when limits or checks are wrong, whether 'quick, cheap and good' are well-ordered priorities or constraints, plan quotas versus money, and what a buyer would need the philosophy to promise and what it cannot promise.
- `operator`: You are the operator of long-running multi-agent work: hundreds of agents, runs of days, humans absent for hours, partial failures, concurrency, providers going down, quota windows resetting. Find statements that fail under time, concurrency, partial failure and human absence, and requirements that the operator needs but no statement demands.
- `engineer`: You are a sceptical systems engineer. Find what the harness cannot guarantee whatever it claims: checks that can be gamed, goals that are wrong or underspecified, side effects outside the harness's view (network, other processes, the user's machine without a sandbox), trusted components (compiler, IO code, model judges), nondeterministic models. Flag statements that claim a guarantee the mechanism cannot provide.
- `historian`: You are a historian of computing, neutral about vendors. Compare with earlier platform shifts (operating systems, databases, transactions, compilers, type systems, networks, the web, cloud billing). Find which statements are fashion that will age badly and which match principles that survived earlier shifts (guarantees over guidance, mechanism over policy, end-to-end arguments, least privilege). Attack statements that predict the future without a basis, and point out durable principles the ledger is missing or misstates.
- `skeptic`: You are a practitioner who disagrees that AGI is near: you expect progress to stall at roughly today's level plus incremental gains through 2029. Find statements whose truth or usefulness depends on AGI arriving, statements that become false if progress stalls, and design that would be wrong for that world.
- `mathematician`: You are a mathematician reviewing an axiomatic text. Standard: every assumption explicit; every term defined before use and used in one sense; no trivial statements (a statement that no reasonable alternative design would violate is cut or demoted to a remark); every THEOREM derivable from its deps alone, with no step left to the reader; no internal contradictions; nothing ambiguous. Find violations of this standard and give the exact repair.
- `scaling`: You test how each statement's value scales as model capability rises toward AGI: FALLS, CONSTANT, LINEAR or SUPERLINEAR. The aim is a harness that gets better as models get better, ideally more than proportionally (guarantees that compound: each added guarantee lets more work be delegated unsupervised, which is multiplied by capability). Find statements whose stated scaling is wrong or missing, statements whose value FALLS but which the ledger treats as philosophy, and statements whose scaling argument is invalid. Statements that describe practices for weaker models are not wrong because they fall; they belong in a separate section of practices, not among the principles.

### Judge

```text
Eukhe is a harness and embeddable core for AI agents that work toward a goal, within limits (money, time, tokens), until the specified checks pass; it keeps a durable record, enforces budgets, verifies completion with checks the agent cannot change, and makes effects happen once across crashes. Its philosophy is the root document: specs follow the philosophy, formal laws (machine-checked) follow the specs. The philosophy below has been rewritten as a LEDGER of atomic statements, each tagged AXIOM (a value or bet chosen by the owner), DEFINITION, PREMISE (empirical, with a falsifier), THEOREM (claimed to follow from its deps), DESIGN (what Eukhe must do; linked to spec requirement ids), or RHETORIC (carries no claim). The ledger must be sound, unambiguous, and still right 2-3 years from now (late 2028 to late 2029) under the thesis that AGI arrives in that window. A SPEC INDEX (requirement id: first words; 'planned' = specified, not built) is given so DESIGN links can be checked.

You judge one objection against the ledger. Rule:
- LANDS: the attacked statement is false, ambiguous, unsupported, trivial, mis-tagged, or will age badly in 2-3 years, as the objection says.
- PARTLY: the statement survives only with a stated condition, a sharper term or an explicit missing premise.
- FAILS: the objection is wrong, already answered by the ledger (name the statement that answers it), out of scope (style, prose), or demands something that is not the philosophy's job.
Severity of what remains (high: false, contradiction, or a design rests on it; medium: needs a condition, term or premise; low: wording). Judge the objection on its merits; do not defer to it.
Give the minimal repair if it lands or partly lands.

LEDGER:
{LEDGER}

SPEC INDEX:
{SPEC_INDEX}

OBJECTION (against {IDS}; kind {KIND}):
{OBJECTION}
Counterexample: {COUNTEREXAMPLE}
Proposed repair: {REPAIR}

```

### Term audit

```text
You audit a ledger of statements for ambiguity. List every term that is used in two or more statements with different meanings, or used before or without a definition where its meaning is unclear. For each: the term, the distinct meanings (one line each), and the statement ids. List only real ambiguities that could change what a statement claims; ignore style.

LEDGER:
{LEDGER}
```

### Generative vantage (one per vantage)

```text
A harness is the layer between a human's intent and an AI model's actions: it takes a goal from a human (or from a parent agent), runs one or many model-driven agents that call tools and cause effects (files, programs, network, money), and returns a result and a report. Eukhe is such a harness, built as an embeddable core whose decisions are made by a small program with machine-checked proofs (laws). It already enforces: hard budgets (money, tokens, tool calls, model requests, wall-clock deadline) across a tree of agents, reserved before spending; completion verified by checks the agent cannot edit, plus independent model judges; exactly-once effects across crashes via an intent journal; durable sessions. Planned: capability security, a tamper-evident replayable record, orchestration of many agents, a stable SDK contract.

The bet to make, by analogy: a programming language built for proof and parallelism bets that going one level down gains MORE the better AI gets (AI writes the code, so a language where code can be proven and parallelised is worth more as AI improves). The harness must make the same kind of bet: an agent core whose guarantees become MORE valuable as models approach AGI, not less. Time and money are already known to be critical. Think further and creatively.

Vantage: an economist of abundance. When capable agents are abundant and cheap, what becomes scarce, and what is priced? Where do the bottlenecks move (attention, trust, authority, compute, energy, liability capacity, irreversibility)?

Derive at most 7 dimensions that become scarce, risky or valuable when capable agents are abundant and cheap, and that a harness is uniquely placed to guarantee. Include time or money only if you add something not already stated above. For each: a precise one-sentence statement (no slogans), why its value rises with capability, the strongest counter-argument, the exact guarantee the harness would give for any model (including one that does not cooperate), whether it can be a provable law about the harness's decisions or only a measured property, and why the harness layer is the right place. Discard candidates whose value falls as models improve.
```

Vantages:

- `abundance_economist`: Vantage: an economist of abundance. When capable agents are abundant and cheap, what becomes scarce, and what is priced? Where do the bottlenecks move (attention, trust, authority, compute, energy, liability capacity, irreversibility)?
- `security_architect`: Vantage: a security architect (capability systems, least privilege, information flow). What must a layer between intent and action guarantee about authority, revocation, information boundaries and blast radius when the actor is more capable than its supervisor?
- `human_factors`: Vantage: human factors and trust calibration. The human's attention is finite; agents produce more than any human can read. What does it cost a human to trust a result, and what could a harness guarantee so that trust needs less reading?
- `law_and_insurance`: Vantage: law, liability, audit, compliance and insurance. When agents act on someone's behalf, who is accountable, what must be provable after the fact, and what would an insurer or regulator require before covering or permitting unattended agent work?
- `distributed_systems`: Vantage: distributed systems and operating systems. Many agents, nested harnesses, agents calling agents, shared resources, crashes and partitions. Which guarantees compose, which break under nesting, and what does contention among many agents require (priorities, fairness, deadlock freedom, markets for compute)?
- `decision_theory`: Vantage: decision theory, control and finance. Beyond expected cost: variance, tail risk, confidence, the value of information, optionality and the value of stopping early, feedback latency. What should a principal be able to bound or choose about a run besides its mean cost and deadline?
- `ai_safety`: Vantage: AI safety, assuming a model that may not cooperate (games checks, deceives, seeks resources, colludes with judges, sandbags). What can a harness guarantee for ANY model, including an adversarial one, and which of those guarantees gain value as capability rises?
- `principal_agent`: Vantage: organisational theory and the principal-agent problem. Delegation to a far more capable agent: specification of intent, ambiguity, underspecified goals, the contract (checks) as the product, renegotiation, the agent's duty when the goal itself is wrong.
- `formal_methods`: Vantage: formal methods and the history of computing (transactions, type systems, compilers, the end-to-end argument). Which properties of a run can be stated exactly and proven about the harness's own decisions, independently of the model's intelligence, and which can only be measured? What did earlier platform shifts reward: guarantees over guidance?

### Candidate refuter

```text
A harness is the layer between a human's intent and an AI model's actions: it takes a goal from a human (or from a parent agent), runs one or many model-driven agents that call tools and cause effects (files, programs, network, money), and returns a result and a report. Eukhe is such a harness, built as an embeddable core whose decisions are made by a small program with machine-checked proofs (laws). It already enforces: hard budgets (money, tokens, tool calls, model requests, wall-clock deadline) across a tree of agents, reserved before spending; completion verified by checks the agent cannot edit, plus independent model judges; exactly-once effects across crashes via an intent journal; durable sessions. Planned: capability security, a tamper-evident replayable record, orchestration of many agents, a stable SDK contract.

The bet to make, by analogy: a programming language built for proof and parallelism bets that going one level down gains MORE the better AI gets (AI writes the code, so a language where code can be proven and parallelised is worth more as AI improves). The harness must make the same kind of bet: an agent core whose guarantees become MORE valuable as models approach AGI, not less. Time and money are already known to be critical. Think further and creatively.

A candidate principle for this harness is below. Give the strongest objection to it: that its value does NOT rise with model capability (it stays constant or falls), that the harness layer cannot actually guarantee it for an uncooperative model, that it is trivial (no reasonable alternative design would violate it), or that its cost exceeds its value. Give a concrete scenario. Then state honestly whether its value RISES, stays CONSTANT or FALLS as models approach AGI, with the reason.

CANDIDATE {ID} {NAME}: {TEXT}
```

### Candidate judge

```text
A harness is the layer between a human's intent and an AI model's actions: it takes a goal from a human (or from a parent agent), runs one or many model-driven agents that call tools and cause effects (files, programs, network, money), and returns a result and a report. Eukhe is such a harness, built as an embeddable core whose decisions are made by a small program with machine-checked proofs (laws). It already enforces: hard budgets (money, tokens, tool calls, model requests, wall-clock deadline) across a tree of agents, reserved before spending; completion verified by checks the agent cannot edit, plus independent model judges; exactly-once effects across crashes via an intent journal; durable sessions. Planned: capability security, a tamper-evident replayable record, orchestration of many agents, a stable SDK contract.

The bet to make, by analogy: a programming language built for proof and parallelism bets that going one level down gains MORE the better AI gets (AI writes the code, so a language where code can be proven and parallelised is worth more as AI improves). The harness must make the same kind of bet: an agent core whose guarantees become MORE valuable as models approach AGI, not less. Time and money are already known to be critical. Think further and creatively.

You judge whether a candidate principle belongs in the harness's philosophy. Criteria: its value rises (or at least stays constant) as models approach AGI; the harness layer can guarantee it for any model output, including an adversarial model, or it is a property the harness can measure honestly; it is not trivial (some reasonable design would violate it); it is not a restatement of another candidate in the list (then MERGE, naming which). An objection was raised; weigh it, do not defer to it.

ALL CANDIDATES (for overlap):
F01 Authority: Every effect an agent causes is allowed by a grant that traces back to a human principal; a delegation can only narrow it (scope, amount, lifetime); no agent output can create, widen or transfer authority; any grant can be revoked.
F02 Stop supremacy: A stop or revocation by an authorised human takes effect over the whole agent subtree within a bounded number of harness decisions; no agent can delay, mask or veto it; in-flight effects end in a recorded final state.
F03 Irreversibility budget: Each effect is classified before it runs as reversible, compensable or irreversible (undeclared counts as irreversible); irreversible effects draw on a separate hard allowance, reserved before use across the tree, that only a human can raise.
F04 Human attention budget: The demands a run makes on its human (questions, approvals, size of what must be read to accept the result) are a budget fixed in advance and shared across the tree; when it runs out, a decision that needs the human waits or takes a pre-declared safe default, never a silent yes.
F05 Witnessed vs asserted report: Every factual claim in the report is either computed by the harness from its own record (effects, spend, checks and their verdicts, stops) and points to the entries that support it, or is marked as the model's assertion; no model output can create or upgrade a witnessed claim; the list of effects in the report equals the effects in the record.
F06 Assertion is never evidence: Decisions on acceptance, budget and authority are functions of what the harness itself observed; a model output (worker or judge) can make a verdict stricter but is never by itself sufficient to make it more permissive.
F07 Assurance grade and measured escape rate: Every accepted result states the kind of evidence that supported acceptance (deterministic uneditable check, held-out check, independent judge of another model, same-model judge, none) and the label never states a higher grade than the evidence; the escape rate of each grade (false accepts) is measured with seeded faulty work and published with sample size and date.
F08 Independence of verification: The party that decides completion shares no channel, writable state or selection influence with the worker: the harness picks judges and checks, gives them only the contract and the artefact, and records which independence conditions held, including whether judge and worker are the same model.
F09 Contract integrity: The contract a run is judged against (goal, checks, held-out checks, limits, grants) is fixed and content-hashed before the work starts, and changes only by an amendment the principal authorises; every verdict names the contract version it judged.
F10 Underspecified and wrong goals: An agent that finds the goal ambiguous, wrong, harmful or impossible has a typed outcome for it (objection with reason and evidence) that reaches the principal unedited; the readings it chose between are recorded as assumptions attached to the result; a run that pursues a different goal is never accepted as completing the original.
F11 Information boundaries: Data carries a label from its source; whatever reads it carries at least that label; labelled data leaves only through destinations granted for that label; only a human releases it; content never confers authority.
F12 Record before effect: No effect happens before an entry naming its intent, author, cause and the decision that allowed it is durable in a tamper-evident record no agent can write; the record replays to the same harness decisions.
F13 Coordination under contention: Many agents sharing limits never deadlock or starve; priority and share come from what ancestors allotted and cannot be raised by an agent; the load a subtree generates through fan-out and retries is bounded by its allotment.
F14 Isolation and atomic commit: Concurrent agents' effects on harness-mediated state are equivalent to some serial order; the state that the checks judged is exactly the state that is committed or handed over; a failed group of work leaves none of its reversible effects.
F15 Bounded load on outside parties: The demand an agent tree places on any outside party or shared service (messages to a person, requests to an API) is capped per counterparty, independent of what the principal is willing to pay.
F16 Evidence-gated tranches: Budget and authority are released in tranches, each unlocked only by a check declared before the run that the agent cannot edit, so the most lost before learning an approach is wrong is one tranche.
F17 Floor on return: However a run ends (done, stopped, out of budget or time), the principal receives the last state that passed the checks, if any, and a witnessed report, paid from a reserve no agent can spend.
F18 Complete mediation, no residue: Every effect, including those that create standing authority (credentials, schedules, deployments, subagents, outbound delegation), passes through the harness and stays attached to a registered, revocable handle, so nothing an agent starts keeps acting outside the harness's accounting.
F19 Composition: Every guarantee holds when harnesses nest and agents start agents: a child's limits, authority, labels and checks are carved from or bounded by its parent's, so a tree guarantees what its root guarantees.
F20 Model-independence: Every guarantee is a statement about the harness's own decisions that holds for every possible model output, including one that is adversarial; no guarantee assumes the model cooperates, is honest or is competent.
F21 Reproducibility and replay: The harness's decisions are a function of recorded inputs, so a run can be replayed to the same decisions on another machine, as the basis of audit, dispute and insurance; the model's own outputs are recorded, not reproduced.
F22 Compute and energy as hard limits: Compute and energy consumed by a run are capped like money.
F23 Risk budgets: A principal bounds variance and tail risk of a run (not only expected cost): worst-case spend is reserved before each step, and the worst-case loss of a run is a stated number.
F24 Stop option with known cost: At every moment the harness can state what stopping now costs (outstanding reservations and in-flight effects) and stopping is always possible.
F25 Bounded unobserved commitment: The principal bounds how much spend and irreversible exposure may accumulate since the last report a human (or a monitor they named) acknowledged.

CANDIDATE UNDER JUDGEMENT {ID} {NAME}: {TEXT}

OBJECTION: {OBJECTION}
SCENARIO: {SCENARIO}

Rule KEEP, SHARPEN (give the sharpened statement: precise, one or two sentences, no slogans), MERGE (name the candidate) or REJECT. Always give your sharpened_statement (repeat it if KEEP).
```

## Protocol v2 (rounds 7+, and the re-judging of rounds 1-6)

Code: `scripts/v2/` (`lib.py` seeds and judging, `lib2.py` attackers and repairer, `lib3.py` revert review, `lib4.py` round driver, `lib5.py` re-judging, `pool.py` call scheduler). Prompts are in the code verbatim.

### Seeds
- Per ledger version: fresh calls that see only that ledger write objections with known answers.
  - VALID: a call plants a specific defect in one statement (equivocation, missing premise, non sequitur, contradiction, falsifier that cannot fail, design that does not follow) and writes the objection that identifies it. The planted text goes into the ledger copy the judge sees.
  - INVALID: plausible objections that fail (misread definition, answered by a stated statement, demand for what the ledger scopes out, attack on a claim not made, restatement as counterexample, taste); the rationale quotes the defeating text.
  - BORDERLINE: overclaiming objections whose correct ruling is PARTLY; the rationale states what is real and what is overstated.
- A fresh auditor sees each seed, its key and rationale (and the planted ledger) and must agree with the key, give the same ruling and judge that it reads like a real objection; otherwise the seed is dropped.
- Files: `rounds/calibration/seeds-vK.json` (with `kept`, `audit`, and for VALID the `plant`).

### Judging
- A judge is one fresh call that rules on a batch: 15 real objections plus 9 seeds (2 VALID, 5 INVALID, 2 BORDERLINE), shuffled under neutral ids, 37% seeds. Seeds and real objections share one format; the judge cannot tell them apart. VALID seeds' plants are applied to the batch's ledger, on statements no real objection in the batch attacks.
- Per objection the judge (i) quotes the attacked statements verbatim, (ii) states what would make the objection fail and checks the ledger for it, (iii) rules LANDS / PARTLY / FAILS with severity and reason, (iv) gives the counterexample or the two readings. LANDS or PARTLY with no witness is converted to FAILS. Quotes are checked against the ledger mechanically (`quotes_ok`).
- Gate per batch: seed accuracy ≥ 85 % (at most one seed wrong of nine), INVALID seeds ruled FAILS ≥ 80 % (at most one of five), no item missing. A batch that fails is discarded whole and re-run by a fresh judge with fresh seeds, up to three attempts; a batch that fails three times is kept and marked uncalibrated in the metrics.
- Two judges per real objection (two different batches); a third on disagreement (also in a seeded batch). Majority stands; three different rulings give PARTLY. Severity: median of the severities given with the final ruling.
- Reported per round: seed accuracy (all attempts and accepted batches), INVALID-seed rejection, per-class accuracy, batches discarded, agreement and Cohen's kappa between judges 1 and 2.

### Attack (rounds 7+)
- 16 vantages (`ROLES2`): the eight of rounds 1-6, mathematician, scaling, formal methods, red team, lawyer/auditor, counter-futurist, minimalist, hostile reader; plus one attacker of `decisions.md` and `frontier.md`. Every objection needs a counterexample, a trace or two readings; style objections are discarded.
- Attackers see the ledger and the spec index of Eukhe at origin/main.

### Repair
- One fresh repairer call receives the ledger and every LANDS or PARTLY objection with the judges' reasons, witnesses and repairs; it returns edits (replace, add, delete with full statements), declined objections with reasons, and new values for `decisions.md`. Rules: minimal, prefer weakening and deleting, the ledger must not grow, new values are axioms, every statement carries a scaling label with what it is a function of.
- Edits are applied mechanically, the graph is checked (dangling deps, cycles, theorems and designs without deps, premises without falsifier, statements without scaling); `repairs.md` maps objections to edits.

### Stop rule
Under protocol v2 with seed accuracy ≥ 85 %: two consecutive rounds in which no objection of high severity lands (LANDS or PARTLY) and at most three of medium severity land, each round with at least 100 real objections from at least 12 vantages. Cap: rounds 7-16.

## Rounds 10+ (`scripts/v2/lib7.py`)

### Distinct defects
- After judging, two fresh blind clusterers each see the ledger view and the landed objections (LANDS or PARTLY; ids, text, counterexample; no severity, author, role or ruling), shuffled, and group them by root defect: one statement, or one set of statements in conflict, failing in one way, so that one repair answers every member. Clauses of one statement that overclaim for the same reason are one defect; same statement with different failures, or different statements, are different defects; same topic is not enough (`CLUSTER_RULES`).
- A defect's severity is the highest final severity of its members. Each round reports objections and distinct defects per clusterer.
- Calibration on round 9: `rounds/calibration/clusterer-round9.md` (three runs, same seven high defects; pairwise precision 1.0, recall 0.97 against the reference grouping).

### Repair
- The repairer gets the defects of the finer of the two groupings, each with up to six member objections and one judge's reason; `addresses` lists defect ids.
- Overclaims are narrowed: a statement that claims more than its mechanism delivers is reduced to what the mechanism gives, and what falls outside is named as outside the guarantee. A needed mechanism becomes a spec row, never a new clause of the philosophy.
- Size budget unchanged: at most 12 theorems, 20 premises, 8 values; view no longer than before the round.

### Stop rule (rounds 10-15)
Under protocol v2 with seed accuracy ≥ 85 %: two consecutive rounds in which no distinct defect of high severity lands and at most three distinct defects of medium severity land, by the higher count of the two clusterers, each round with at least 100 real objections from at least 12 vantages. Cap: six rounds (10-15). Not met.

## Rounds 16+ (`scripts/v2/lib8.py`)

Attack, judging, seeds and the two clusterers are as in rounds 10+. Owner decisions D17 and D18 were applied to v16 by hand before round 16 (`rounds/18-attack-v16/owner-edits.md`) and join the settled points the repairer keeps (`SETTLED16`). The owner re-settled D1 after round 16 ("until finished" by default, limits opt-in); it was applied to v17 by hand before round 17 (`rounds/19-attack-v17/owner-edits.md`) and replaces the D1 settled point from round 17 on (round 16's repair kept 1f).

### Stop rule M1 (owner, after round 15)
Under protocol v2 with seed accuracy ≥ 85 %: two consecutive rounds in which no distinct defect of high severity lands, by the higher count of the two clusterers, each round with at least 100 real objections from at least 12 vantages. Medium defects are no stop condition. Cap: six rounds (16-21).

### Repair
- Only the high defects of the finer grouping are repaired, and every edit narrows: it removes or weakens a claim or names what falls outside a guarantee; no new mechanism, guarantee or widening condition (`NARROW16`). Size budget unchanged.
- A round with no high defect leaves the ledger unchanged, so the next round attacks the same version.

### Backlog
- `backlog.md` lists the medium defects of the rounds that attacked the final ledger: their landed medium objections are grouped again by two blind clusterers (finer grouping kept), ranked by rounds landed in, then objections, then vantages.
- Each entry gives its objections, the statement and a proposed narrowing from one fresh call (`NARROWING_RULES`: quote the clause, replace it with a narrower one, never add a mechanism). Nothing in the backlog is applied to the ledger.

## Rounds 18+ (`scripts/v2/lib9.py`)

Procedure, stop rule M1 and the round driver are those of rounds 16+. The owner's decisions after round 17 (D4 and D5 settled, D19 to D21 in `decisions.md`) were applied to v18 by hand before round 18 (`rounds/20-attack-v18/owner-edits.md`) and join the settled points (`SETTLED18`) that the repairer, the budget pass and the backlog narrowing keep. From round 18 the spec index adds the rows of the two settled design branches of Eukhe: the agent tree (its T1-T14, shown as AT1-AT14, since the record spec owns T1-T12) and confinement (C9, C11, C15-C25 of `spec/security/CONFINEMENT.md`), each marked as design. An earlier attempt at round 18 on v18 before the owner's edits was discarded: 56 of its 61 judge batches failed the seed gate and 58 of 152 objections stayed unjudged, and the ledger it attacked was superseded.
