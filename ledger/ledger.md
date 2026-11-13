# Eukhe philosophy ledger, version 8

Generated from `ledger.yaml`. Ids: def (definition), ax (axiom), pr (premise), th (theorem), de (design consequence), pc (practice).

Aim: The harness gets more valuable as models get more capable, ideally more than proportionally: each guarantee lets more work be delegated without a human present, and that work is multiplied by capability (th12).

## Definitions

**def01**. Principal: the person, or the organisation acting through persons, on whose behalf a run acts and who answers for it; each term of a contract names who set it: a person of the principal or a delegate recorded as such (def19a).
- from def19a

**def02**. Agent: a process that acts on a model's outputs and submits actions to the harness; what a provider executes inside a model request is a consequence of that request (def03, th19), not an agent of the run. Run: the tree of agents started from one request of a principal, with everything they start. Program run: one execution of a program an agent starts; 'run' alone always means the tree.
- from def03

**def03**. Action: anything an agent's process does directly (a request it submits, or a change it makes outside its own memory). Effect: an action submitted to the core and decided by it (a program run, a file write, a message, a network request, a model request, a payment, starting an agent). Consequence: what follows from an effect outside the core's decisions, including what a program does after it starts. Mediation is complete when every action of an agent is an effect.

**def04**. Harness: the software between a principal and the agents of a run. Core: the part of the harness that decides effects; the rest gathers facts and carries out decisions.

**def05**. Goal: the principal's statement of the work wanted. Work state: a snapshot, taken by the harness, of the files in the contract's scope, identified by a content digest. Judging point: a moment the harness snapshots a work state and submits it to the checks: when the root agent claims done, or at points the contract fixes. Final work state: the work state handed to the principal: the snapshot of the last judging point, or in autoresearch the last kept snapshot; the label and the hand-over use it. Check: a procedure, fixed with its execution environment (harness-built, identified by digest) before it judges, with a spend and time cap, that the harness runs on a work state. It reads only that snapshot, its environment and inputs the contract lists (listed inputs are not part of the work state); a check that reads anything else is marked as reading unprotected inputs (th05). It returns confirmed, refuted or undecided (undecided also when it exceeds its cap). Kinds of check, the single list used everywhere: command (sample test or property test), held-out command, judge (a model request sent nothing of the worker's context; its model may be the worker's; the model requested and the model the provider reports serving are recorded), proof (a law check, def17). Worker: the agent processes whose work a check judges, with their contexts.
- from def17

**def06**. Limits: spend limits (money; tokens per provider and unit class, e.g. input, cached, output, reasoning, unless the price table converts them; model requests; tool calls; returns of each held-out check to the worker) and a time limit (a wall-clock deadline, passed once the harness clock plus ε, def14a, reaches it) set by the principal on a run. Budget: a run's limits. Account: limits above runs (per principal or organisation, per period), held-out returns per check digest included. Harness spend for a run counts against its limits.
- from def14a, def06a

**def07**. Contract: the goal, checks, limits and grants of a run as set on the principal channel (def19), each term naming its setter; each check also names its drafter (a person, or a model recorded as such), its acceptor (a person of the principal, or a delegate recorded as software with its model, def19a) and its recorded purpose, or that the goal stands in for it. A contract has versions: each amendment arrives on the principal channel, recorded with its author, time and the terms it changes.
- from def19, def19a

**def08**. Guarantee: a statement about the harness's own decisions and record, or a bound on consequences that a listed trusted-base component enforces from such a decision (confinement), that holds for every sequence of model outputs, relative to the trusted base (def14). Measured property: a statement about consequences or model behaviour, estimated from observations and stated with method, sample, date, the population sampled (models, tasks, seeders), and whether the measured model could tell measurement from production.

**def09**. Witnessed fact: one the harness computed from its own record: an effect happened under a grant, decided by a named core build; a spend; a stop; and per check the observation ('command X exited k on work state S', 'proof P checked law L by checker V', 'judge request for model M_req returned v'). The provider's report of the model served is recorded as relayed from the trusted base (def25a), not as witnessed. Assertion: content authored by a model or produced by a program an agent ran.
- from def25a

**def10**. Report: what the principal receives when a run ends: a summary whose size the principal bounds in advance, and references into the record. The summary enumerates only items the contract fixes: its checks (kind, drafter, acceptor, verdict, times judged), limits and totals (money as metered under the named price table), overruns, amendments, and the label (def10a). Items agents can multiply (agent-set checks, irreversible effects, objections, assumptions) appear as counts with references; agent text is marked as assertion.
- from def07, def07a, def10a, def29a

**def11**. Unattended: a stretch of a run in which the principal makes no decision. Attention: the principal's own time (not a delegate's, def19a) spent deciding, approving or reading to accept a result. Decision: one act on the principal channel by the principal or a delegate; th12 counts decisions, delegates' included, so its M tracks ax01's value only as far as time per decision is bounded (de09) and delegate decisions are weighed as ax01 is read (owner question ax01a).
- from def19a

**def12**. Competence: correct work at fixed wall-clock time, taken as the best over token budgets up to a stated, dated cap given with each measurement (the success-versus-tokens frontier), including the length of task completed unattended at fixed success; not money. Cost-efficiency: the price and tokens of that work. Capability (c): competence, unless cost-efficiency is named.

**def13**. Gaming: passing a check by a means that defeats the purpose recorded for it (def07), or the goal where none is; an unforeseen means that meets that purpose is not gaming. Reach gaming acts on the check or on what it reads outside the judged work state; th05 bounds it for hermetic checks only. Content gaming acts through the work; only a law check bounds it, on every input in its scope, relative to the checker and binding its closure names (def17); else the share refuted is measured.
- from def07, def17

**def14**. Trusted base: the components a guarantee assumes correct and the harness does not check at run time: the storage and clocks of def14a; the declarations of def25a; the principal channel's authentication (def19); the operating system and its confinement; the core's toolchain (parser, proof-kernel translation, proof checker, compiled backend) and the parts a law check's closure names (def17); the code that carries out decisions or gathers their facts; the daemon supervisor (th23). Every guarantee is relative to the parts it names.
- from def14a, def25a, def17, def19

**def15**. Unset limit: a spend or time dimension the principal has neither set for the run, nor declared unlimited, nor covered by an adopted standing profile. Declared unlimited: a dimension the principal recorded as unlimited on the principal channel. Standing profile: limits per kind of run (interactive, scheduled, loop, autoresearch) that a person of the principal records on the principal channel, identified by digest; a limit copied from it names that person and the digest. The shipped profile contains no unlimited value, and applies only after a person of the principal adopts it on the principal channel, which makes that person its setter.

**def16**. Good law: a law whose statement the principal accepts as the requirement and that rejects some wrong program of its kind, shown on a stated set of mutants not produced by the law's drafter (def07). The share of that set it rejects is a measured property, reported with the law.
- from def07

**def17**. Law: a statement of what a program must do, checked by a machine proof. Core law: one about the core, checked by its toolchain. Law check: one about the worker's product, in a proof language the release supports; its closure (th14) fixes the checker, version, allowed axioms and the mechanism with version that binds the proven term to the deliverable, each a trusted-base part; a binding by no listed mechanism leaves the check's strength measured. Sensitivity mark: a tag on data saying where it may go (secret, private, public).

**def18**. Practice: a feature whose benefit depends on the model in use, kept while it measurably helps; the invariants of its mechanism (termination, budget, isolation) are guarantees and stay in the principles.

**def19**. Principal channel: an input path the harness authenticates as the principal's, or as that of a delegate the principal named in the contract (def19a), that no agent and no program an agent runs can write to. Terms, grants, stops and approvals count only when they arrive on it, and each names who set it. Notices to the principal go out on the notice path (de31a), not on this channel.
- from def19a

**def20**. Value of a statement: its effect on th12's M per accepted contract as competence c rises. FALLS: decreasing in c. CONSTANT: independent of c. LINEAR: may raise M by a factor that does not grow with c. SUPERLINEAR: raises M as c rises, only if its argument cites premises that the class it bounds does not fall (pr16), that h, k and rho S_G grow more slowly than (1 - rho) times it, and that M < 1/rho; else at most LINEAR. Arguments name the th12 term moved and cite only their deps.
- from pr16

**def06a**. Grant: a permission the principal gives: which effects, on what, for how long. Provider quota: a limit a provider sets, beyond the principal's control. Money limit: observed units times a price table that is part of that term, with digest, source and setter; not the provider's invoice. Renewable limit: a cap on the units this harness's ledger counts as sent per window fixed in the contract, as a share of a subscription's quota refilled on the provider's window; not exchanged with money.

**def07a**. Agent-set term: one an agent set for a task it started (ax02); it is not a term of the contract, and the report names its author.
- from ax02

**def10a**. Label: computed from the verdicts at the judging point that produced the final work state (def05), under the contract version then in force; agent-set checks never enter it; later amendments are reported. Failed if any check is refuted; else unverified if there is none or any is undecided; else 'checks passed' with each applicable qualifier (unconfined, def29a; checks amended by software delegate; process flagged, reviewer model M), or verified if none applies. 'Verified' confirms those checks only.
- from def05, def07a, def19a, def29a

**def29a**. Confinement in force: a report states as witnessed facts its issue date, the core builds, trusted-base list versions and placements in force and when they changed, and the digest and date of the escape-class list the release names. Confinement is in force for a run iff isolation (de21) held, no model request was unconfined (th19), and every program run, check code included, ran under a listed mechanism at a version with no escape (def21b) on that list as of the issue date, whether or not a grant allowed it to run unconfined.
- from def21b, def14

**def12a**. Guidance: harness content that acts only through the model's input. Elicitation: guidance whose effect comes from phrasing or adaptation to one model (prompt wording, argument repair, provider quirks). Context: guidance that carries information the model cannot know otherwise (project rules, tool contracts, the remaining budget).

**def14a**. Trusted storage and clocks: storage keeps acknowledged writes and refuses writes from a superseded owner. The lease clock counts suspended time, never runs backwards, and runs within 1±δ of every other owner's; the carrying-out code launches within β of its last lease check. The wall clock is within ε of true time, and after a restart is checked against an outside reference and is not behind the record; if unchecked, key windows count as closed and the deadline as passed.

**def25a**. Trusted declarations: the provider's report of usage and of the model that served a request, and its declarations of whether a request executes tools or code on its side and keeps state across requests; each tool's declared contract (read-only operations, idempotency keys and their window, in-flight lifetime, authoritative answers). The trusted-base list marks each part proven, tested or trusted and is published per release with versions.

**def19a**. Delegate: a person or software outside the run, never an agent of the run or a program it runs, with the kinds of decision and bounds the principal recorded; its decisions are counted apart from the principal's. A software delegate is recorded as software, with its model if any; since what it reads can steer it (pr17), its bounds are cumulative per run and per account, fixed in the contract.
- from pr17

**def21b**. Escape: a breach of what de20 confines (reads, writes or sends beyond grants) or of de21's isolation, in a class on the escape-class list that the trusted base publishes, dated and versioned, per listed mechanism and version. Side channels are not on the list; their rate, like the escape rate per mechanism and version, is a measured property.

## Axioms (values the owner chooses)

**ax01**. The principal answers for what a run does. Delegation is worth the accepted work it yields per unit of the principal's attention.

**ax02**. The contract is the principal's alone. No agent of the run, and no program it runs, sets, widens or relaxes a term (limit, check, grant) of its own task or of an ancestor's; a delegate's decision on the principal channel counts as the principal's within the bounds the principal recorded (def19). An agent may set terms for a task it starts, only inside its own, and those terms add to the child's obligations without replacing any term the principal set.

**ax03**. A report never claims more than the harness knows.

**ax04**. Constraints, never traded: (1) no effect is allowed whose reserved worst case exceeds what remains of a limit, or outside a grant; (2) the report claims nothing false relative to the trusted base it names (def14). Objective: (3) the checks are confirmed; the run ends at the first judging point where all are, unless the contract asks to go on improving (autoresearch) until a limit or a stop. Tie-break: (4) among runs equal on (1)-(3), one no worse in every spend dimension and end time and better in one is better.
- from def14, ax04a
- scaling: CONSTANT in nothing that grows with competence c (A chosen order of constraints and objective that is the same for every model.)

**ax05**. A feature is a guarantee, a measured property, or a practice (def18); the principles hold only guarantees and measured properties. Eukhe's bet, that its guarantees together are worth more as capability rises, is th12.

**ax06**. Eukhe calls a property a guarantee only if it meets def08: it holds for every model output, whatever the model, including one that does not cooperate; anything that depends on a model's honesty or competence is a measured property or an assertion.
- scaling: CONSTANT (A criterion for what may be called a guarantee, not a value (as th02).)

**ax07**. An allowed effect authorises one launch. A recorded state-changing effect is launched again only (a) under an idempotency key the tool's contract declares honoured, while time since the first launch plus 2ε (def14a) is under the key's declared window; or (b) after an answer the tool's contract declares authoritative that the first will never take hold (a server-side cancel or fence, or elapsed time minus 2ε past its declared in-flight lifetime). A declaration counts only as a contract term with digest, source and setter (def07).
- from def14a, def07
- scaling: CONSTANT in nothing that grows with competence c (A chosen rule for when a resend is safe, the same for every model. Its value grows only through th10.)

**ax08**. Eukhe's purpose is to make ax01 achievable for unattended runs under ax06: a property shown necessary for that is a requirement on Eukhe; where a theorem also names a mechanism, the mechanism is one sufficient choice, open to replacement by another that meets the same property.

**ax09**. The principal bounds where data may go, not only which effects occur: a grant to read and a grant to send are not together a grant to send what was read.

**pr17**. At every capability level, a model's outputs can be wrong, or steered by content it reads (tool results, files, web pages, messages from other agents), without any dishonesty of the model.
- falsifier: none on this horizon: a possibility claim; one wrong or steerable output suffices for def08 and ax06, which quantify over every output.
- scaling: CONSTANT in nothing that grows with competence c (A chosen quantification over all outputs; it does not vary with c.)

**ax04a**. A limit is the principal's own trade between the chance of ax04(3) and its cost. For choices the harness makes under uncertainty within the limits, it does not lower the chance of (3) to save spend unless the contract says so.
- scaling: CONSTANT in nothing that grows with competence c (A chosen rule, the same for every model.)

## Premises (about the world; each with a falsifier)

**pr01**. Competence (def12: correct work at fixed wall-clock time, best over token budgets up to the stated, dated cap) keeps rising through 2029, and the task length completed unattended at fixed success keeps growing.
- from def12
- falsifier: For 12 consecutive months before 2029-11, either holds on the frontier: correct work at fixed wall-clock time, best over the stated token budgets, does not improve; or the task length completed unattended at 80% success does not grow. Both measured on a held-out task set refreshed at least yearly with contamination controls (tasks published after the measured models' training cutoff).
- scaling: CONSTANT in competence c (this premise is the driver of c itself) (States the trend of c; its role as a premise does not change with c, only its truth does.)

**pr02a**. An unattended run commits spend and effects during intervals in which its principal observes none of them.
- falsifier: In production use, principals observe every effect before the next one for a majority of runs.

**pr02c**. At a fixed price table and a fixed cap on parallel agents, the rate at which an unattended run commits metered spend and effects rises with capability (faster steps, more work per step). A rise driven by falling unit prices is a price driver (pr02b), not capability.
- falsifier: On a fixed task set, at a fixed price table and parallelism cap, metered spend plus effects decided by the core per wall-clock hour of a run is flat or falling across model generations whose competence rose by pr01's measure, 2026-2028.
- scaling: LINEAR in competence c at fixed price and parallelism (The committed rate grows with c; it feeds the S_G classes of the statements that cite it, and under a stall it is flat, leaving only the price driver of pr02b.)

**pr02b**. Total spend on delegated work does not fall as the unit price of inference falls.
- falsifier: Spend per delegated project falls in step with unit prices from 2026 to 2028.

**pr03a**. Among runs in which agents optimise toward a check, at least 0.1% (recall-corrected) pass it by gaming (def13).
- falsifier: For 12 months, blind audits give a rate under 0.1% of runs, corrected by recall measured both on independently seeded gaming and on gaming produced by adaptive red-teaming with the strongest available model under the same incentives, refreshed each generation; a low rate while red-team gaming rises does not count.
- scaling: CONSTANT in competence c (A floor on gaming at any level; it moves no th12 term by itself.)

**pr03b**. The rate of gaming per check does not fall as capability rises.
- falsifier: From 2026 to 2028 the rate falls with each model generation, corrected by recall measured on adaptive red-team gaming by the strongest available model, refreshed each generation, while the red-team gaming rate does not rise.
- scaling: CONSTANT in competence c (States that gaming per check holds as c rises; the statements citing it carry the growth.)

**pr04**. From a model's outputs alone, without a record of its effects made independently of the model, no principal can confirm that the model's report matches what it did; for what no such record covers (its reasons, what a program did inside), no method in production use confirms it.
- falsifier: A method certifies per output, in production, that a model's report matches what it did, adopted by 2029.

**pr05**. The hours a principal can give to deciding and reading do not grow with capability.
- falsifier: Principals' hours spent deciding and reading on delegated work grow, 2026-2028.
- scaling: CONSTANT in competence c (A bound on the principal's time that is independent of c; the growth of output against it comes from pr01, pr02b and pr18.)

**pr06**. A goal stated in natural language admits readings the principal did not intend, and checks cover only part of what the principal wants.
- falsifier: Runs whose checks all pass are judged by their principals to miss the intent at a rate near zero.

**pr07**. Some effects have consequences no later effect can undo (data sent out, payments, messages read by people, deletions without a copy).
- falsifier: An audit of a year of production effects finds every send, payment, message read by a person and deletion undone by a later effect with no remaining consequence.
- scaling: CONSTANT in nothing that grows with competence c (A fact about the world, independent of c.)

**pr08**. Processes crash, machines restart, providers fail, and a run lasting hours or days meets such failures.
- falsifier: Over a year of production runs longer than 8 hours, the measured rate of process crashes, machine restarts and provider failures per process-hour is zero.
- scaling: CONSTANT in process-hours, not competence c (Failures arrive per process-hour whatever the model; how much they weigh per contract is pr16's question.)

**pr09**. Resources are shared among runs and agents (an organisation's money, a provider's rate limits, a subscription's quota, a machine), and demand for them rises with capability.
- falsifier: Contention for provider quotas disappears for multi-agent work by 2029.

**pr10**. Producing work (code, text, analyses) gets cheaper with capability faster than the principal's confirming that a stated goal and its checks capture what the principal wants; models may draft goals, checks and laws, but the principal's acceptance of them costs attention.
- falsifier: Specification and review time per delegated task falls as fast as production time.

**pr11a**. For proofs in the supported languages whose kernel check fits the check's cap (def05), checking costs little compared with finding the proof; given a fixed binding of the proven term to the deliverable, a proven law is confirmed without reading the code.
- from def05
- falsifier: Per release, the median ratio of kernel-check cost to proof-search cost on law checks in the supported languages exceeds 0.1, or most correct proofs exceed their check's cap.
- scaling: CONSTANT in nothing that grows with competence c (A property of the checkers and of proof style; c changes the cost of finding proofs (pr11b), not of checking them.)

**pr11b**. Models get better at finding proofs for agent-written code of ordinary size.
- falsifier: Machine-checked proofs remain impractical for agent-written code of ordinary size through 2029.

**pr11c**. At a measured rate of accepting inadequate laws (on mutants not produced by the drafter, def16) no higher than that of accepting inadequate code by reading it, accepting a law statement costs the principal less attention, per unit of work it governs, than accepting the same work by reading it or its tests.
- from def16
- falsifier: On the same tasks, 2026-2028, measured review time per accepted law exceeds review time of the code it governs, or the measured rate of accepting inadequate laws exceeds that of accepting inadequate code by reading it.
- scaling: CONSTANT in acceptance attention a1 (th12), not competence c (States a level comparison of acceptance costs at a fixed error rate. It moves a1 by a level, not a rate.)

**pr12**. The marginal effect of elicitation on a capable model's success falls as capability rises.
- from pr01
- falsifier: On a task set refreshed each model generation, held out from training and calibrated to about 50% unelicited success, the share of unelicited errors that elicitation removes does not fall across generations whose competence rose by pr01's measure, 2026-2028, or still exceeds 10% for frontier models in 2029.
- scaling: FALLS in competence c (The premise behind the FALLS labels of the elicitation practices: the gain from phrasing and per-model adaptation shrinks as c rises. Under a stall it gives no fall, and the trend disjunct tests that.)

**pr13**. The consequences one effect carries rise with capability: a more capable agent does more inside one program run or one request.
- falsifier: A direct measure of consequences per effect (files changed, bytes sent, processes and network requests per program run or request), on a fixed task set, does not rise across model generations whose competence rose by pr01's measure, 2026-2028.
- scaling: LINEAR in competence c (Consequences per effect grow with c; under a stall they are flat.)

**pr14**. A bounded incident costs the principal fewer decisions than the same incident unbounded (rho < 1 per class), and what the guarantees add stays below what they remove, acceptance attention included: h + k + a1 < (1 - rho) S_G + a0. Decisions required by a rule outside the harness and declared in the contract are not in h; they count in D0 and D1 alike.
- falsifier: Over a year of production runs, for a class, measured decisions per bounded incident, or the decisions guarantees cause (excluding declared outside rules) plus measured acceptance attention with the report, exceed the decisions removed plus acceptance attention without it.
- scaling: CONSTANT in competence c via th12's terms (The condition M > 1 of th12; it states an inequality, not a trend in c.)

**pr16**. Per accepted contract, at the scope the principal chooses (pr18), incidents of each structural failure class do not fall as competence rises; held per class. (a) Model-independent classes (crash, provider failure, contention): they arrive per process-hour (pr08) and per use of shared resources (pr09), and process-hours per accepted contract (summed over the run's processes, its owning core included) do not fall as competence rises. (b) Model-dependent classes (overreach, overspend): the incident rate per chance (an effect submitted outside or near a grant or limit) falls no faster than chances per contract grow with scope (pr18).
- from pr08, pr09, pr18
- falsifier: (a) From 2026 to 2028, while competence rises by pr01's measure, process-hours per accepted contract fall, or audited crash, provider-failure or contention incidents per accepted contract fall. (b) Over the same period, the audited incident rate per chance for overreach or overspend falls faster than chances per contract grow. A falsified clause voids only the labels that cite its class.
- scaling: CONSTANT in competence c via scope (pr18) and process-hours per contract (A trend claim, held per class, that S_G does not fall. It is the condition a rising label must cite for its class, not a bound itself. If clause (a) or (b) fails, the labels resting on that class are at most LINEAR.)

**pr18**. The scope a principal delegates per accepted contract grows with competence (longer tasks completed unattended, pr01), and principals widen scope only so far that competence failures needing their decision per accepted contract do not rise.
- from pr01
- falsifier: Median work per accepted contract (tasks, changed lines, hours of agent work) flat from 2026 to 2028 among principals whose agents' competence rose; or audited competence failures needing a principal decision per accepted contract rise over the same period.
- scaling: LINEAR in competence c (Scope per contract grows with c; it moves S_G and S_N up and keeps q non-increasing in th12.)

**pr19**. Products that embed the core, and clients of its daemon, upgrade on their own schedules.
- falsifier: Every embedding product and client in use runs the same core version as the daemon it talks to.

**pr15**. Escapes (def21b) from the listed confinement and isolation mechanisms are patched within 90 days of disclosure.
- from def21b
- falsifier: An escape in a class on the trusted base's escape-class list stays unpatched in a listed mechanism for more than 90 days after disclosure.
- scaling: CONSTANT in nothing that grows with competence c (A claim about patching practice; more capable agents may find more escapes, which the measured escape rate reports.)

## Theorems (each with its derivation)

**th02**. Corollary: the harness guarantees statements about its own decisions and record, and bounds on consequences only where a trusted-base component enforces them from its decisions (de20). Whether a result meets the intent, and what a program did inside its bounds, are at best measured properties.
- from def08, def03, ax06
- derivation: A consequence depends on components the harness does not decide (programs, outside services, people), which model outputs can steer; a statement about it holds for every model output only when a trusted component enforces a bound from the harness's decision (def08).
- scaling: CONSTANT (A boundary)

**th03**. Limits stay rational when inference is cheap and models are honest. A spend or time limit is the metered spend and time the principal puts at risk if the goal, a check or the model is wrong; it is not a forecast of cost, and it bounds neither damage (th08) nor costs the harness does not meter. So the amount at risk is fixed before the run: each spend and time dimension is set, declared unlimited, or copied from an adopted standing profile (def15), on the principal channel.
- from ax01, pr02a, pr02b, pr05, pr06, pr09, pr17, def15, def19
- derivation: 1. Honesty does not bound loss: an honest agent pursuing a wrong or underspecified goal spends in good faith (pr06). 2. Loss before a stop is spend rate times time to stop, and an unattended run commits spend nobody observes (pr02a). 3. A stop counts only on the principal channel (def19); the principal's own hours do not grow (pr05); a delegate acts only within bounds fixed in advance (def19). A watcher agent's notice is an assertion that may be wrong or steered (pr17), and is not a stop (def19). 4. Total spend does not fall with unit price (pr02b), so cheap inference does not shrink exposure per principal; money exposure per run may fall, so the per-run force rests on 1-3, on time and on effects. 5. Shared resources (pr09) are divided only if each run has a share. 6. The principal answers for the run (ax01) and cannot stop losses as they accrue (2, 3), so the amount at risk is fixed before the run by a route of def15; only a declared-unlimited dimension is unbounded.
- scaling: LINEAR in overspend incidents per accepted contract (S_G in th12) (Moves overspend incidents into S_G; pr02b concerns total spend, not spend per contract, so no cited premise makes that class rise. LINEAR if it does not fall.)

**th04**. Within th19's scope and relative to the trusted base, the harness promises that the report is sound, not that the result is right: every witnessed fact is true of its record, the label never exceeds the evidence, and assertions are marked as such.
- from ax03, th02, pr03a, pr06, th19
- derivation: 1. Whether the result meets the intent is a world fact (th02). Checks cover it only in part (pr06), and agents can game them (pr03a). 2. What holds for every model output is the relation between the report and the record. 3. ax03 then requires the label to follow the evidence alone, within th19's scope.
- scaling: LINEAR in acceptance attention a1 versus a0 (th12) as scope per contract grows (pr18) (A sound report lowers a1 below a0. M would rise only if a0 - a1 grew faster than D1; but the references to follow grow with scope, and no premise gives that rate. So LINEAR.)

**th05**. Within th19's scope, a check's definition, invocation and verdict record are out of the worker's reach. A check is hermetic: it runs on a copy of the judged work state and reads only that copy, its digest-identified environment and listed inputs protected like the check; its writes reach no later work state nor anything the worker reads. A network read counts as reading unprotected inputs unless each destination's content is pinned by digest among the listed inputs; such a check is marked in the summary.
- from ax02, pr03a, pr04, def05, th19, ax08
- derivation: 1. A check the worker can influence is an assertion of the worker (pr04), and the worker has a reason to game it (pr03a). 2. The checks belong to the principal (ax02), so definition, invocation and verdict record are kept out of its reach (ax08). 3. Inputs a check reads outside the snapshot are not part of the work state (def05); if the worker can write them, or a check's writes persist, the worker sets the verdict through them and step 1 applies. 4. A network destination whose content is not pinned is such an input, since the worker may write to it through its own grants, so it is marked unprotected (def05). 5. All of this holds within th19's scope.
- scaling: LINEAR in reach-gaming incidents per accepted contract (S_G) (Moves reach gaming into S_G; pr03a gives a level, not a rising reach class, and reach attempts may fall as workers shift to content gaming. LINEAR if reach gaming per contract does not fall.)

**th06**. At every capability level, every demand the harness initiates on the principal (question, approval, notice), and the report's summary, are bounded by the principal in advance in count and in the size of what each shows; detail stays in the record, by reference. The last notice within a bound states that the bound is reached; later causes go only to the record and status. Where output per contract grows with capability (pr01), attention becomes the binding resource.
- from ax01, ax06, pr17, pr05, pr01, ax08
- derivation: 1. Agents' outputs may be wrong or steered (pr17) and need not cooperate (ax06), so at any level they may raise demands without bound, or pack the same reading into fewer, larger demands. 2. The principal's hours are bounded (pr05) and the principal answers for the run (ax01); unbounded demands let agents buy approval by fatigue, so bounding count and size in advance is necessary (ax08). Steps 1-2 use no trend in capability. 3. The record is not a demand: it is read only when the principal chooses. 4. A bound reached silently would hide later causes, so the last notice says so and later causes are recorded in status. 5. If pr01 holds, output per contract grows while attention does not (pr05), so attention binds.
- scaling: LINEAR in h (demands the harness initiates) as output per contract grows with competence c (pr01) (Keeps h from growing with output, so M is not lowered as work grows; bounding h is not def20's SUPERLINEAR route. Under a capability stall it keeps its fatigue bound, but no cited premise makes its value grow.)

**th07**. Grants are bounded, trace to the principal through the principal channel, only narrow when passed to a child, and are revocable. Once the owning core records a stop or revocation, it allows no new effect in the subtree, no agent can delay it, and the carrying-out code re-checks it at launch. Until programs are confined (de20), a grant and a stop bound the decided effects, not consequences of programs already started, nor, while an unconfined program run is live, where an effect lands; the summary says so.
- from ax01, ax02, ax06, pr02c, pr13, th19, def04, def14, def19, ax08
- derivation: 1. The principal answers for every effect (ax01) and alone grants (ax02), through the principal channel (def19); an agent able to widen its own authority would void both. 2. Damage per unit of authority rises with the effect rate (pr02c) and with consequences per effect (pr13), so grants are bounded and narrow at spawn (ax08). 3. A stop the agent could delay holds only for cooperative models, which ax06 excludes. 4. Deciding and carrying out are separate parts (def04), so a stop can be recorded between a decision and its launch; the carrying-out code is trusted (def14) to re-check at launch. 5. A program run acts outside the core's decisions (th19); unconfined, it can change a target between resolution and launch, so the grant bounds only the decided target.
- scaling: LINEAR in out-of-grant incidents per accepted contract (S_G) (Within th19's scope, moves out-of-grant effects into S_G; consequences per effect rise (pr13), but no cited premise keeps out-of-grant attempts per contract from falling. LINEAR.)

**th08**. An effect is irreversible when it may have a consequence no later effect can undo; neither a spend limit nor a check repairs it. An effect counts as undoable only inside a harness-held snapshot: a copy of the whole scope taken before the first effect that can write in it, kept until the report is accepted. An effect reaching outside it is irreversible unless its tool contract, a term recorded with digest, source and setter (def07), declares the operation read-only at the target; what it carries is still a send (ax09).
- from pr07, th03, pr03a, ax01, ax02, def03, def05, def07, ax06, ax09, ax08
- derivation: 1. Spend limits bound metered spend (th03), and a cheap effect can have a consequence no later effect undoes (pr07, def03). 2. Checks judge the final work state (def05), so an irreversible effect before it stays whatever the verdict; a gaming agent can reach a check through such steps (pr03a), and the principal answers for them (ax01). 3. A deletion is undone only from a copy that predates it, so 'undoable' requires a snapshot taken before the first write in scope and kept until acceptance (pr07, ax08). 4. Only the harness's own classification holds for every model output (ax06), from kind, target and declarations the principal accepted (def07); a declaration an agent's configuration supplied would let it set a term (ax02). 5. A read-only operation still carries data (ax09).
- scaling: LINEAR in irreversible effects per accepted contract (S_G) (Moves irreversible effects into S_G; no cited premise says they do not fall per contract, since a capable agent may rehearse in a snapshot and deploy once. LINEAR.)
- status: no spec

**th09**. Every effect is recorded with author, cause and allowing decision before it happens; every input of a core decision is recorded before it, and decisions are deterministic in them, so replay reproduces them. A principal-channel decision records the identity (not value) of its authenticating credential, and is attributed relative to it. Changes after an anchor outside the agents' reach show. A redaction is a principal-channel decision keeping the entry's existence, kind and author; the summary counts and marks redactions.
- from ax01, ax03, ax06, def11, def19, th02, th19, ax08
- derivation: 1. A principal absent during the run (def11) answers for it afterwards (ax01) only through a record of it. 2. A record written after the effect can miss it on a crash, and a record the agents can write is an assertion (ax06, th19), so the record is written first and anchored out of their reach (ax08). 3. Replay reproduces a decision only if every input it read is recorded and the decision is deterministic in them; it shows the rules were followed on those inputs, not that the inputs were true (th02). 4. The harness knows only that a credential authenticated (def19); naming a person beyond that would claim more than it knows (ax03). 5. A hidden or unattributed redaction would also over-claim (ax03); only the principal channel decides one (def19).
- scaling: LINEAR in rho for every class, and a1 (th12) (It lowers rho, since an incident with a record takes fewer decisions to settle, and it lowers a1. No cited premise gives h, k and rho S_G growing more slowly than the classes it serves, so LINEAR.)

**th10**. A run's state survives crashes when storage keeps acknowledged writes. A recorded effect launches at most once, only after an acknowledged write of its start by the run's single owner under that owner's unexpired lease; it is reported done only when it ran, and one of unknown outcome is reported interrupted and resent only as ax07 allows. Leases are measured on the lease clock (def14a); a new owner takes over only after waiting lease×(1+δ)+β on it, β bounding the delay from lease check to launch.
- from pr08, th04, ax07, def14, def14a, th19, ax08, pr16
- derivation: 1. Long runs meet crashes (pr08). 2. A crash between a launch and its record would let the harness launch again, which ax07 forbids, or report done an effect that did not happen, which th04 forbids; so a launch needs an acknowledged write of its start. 3. Two owners could each launch, so ownership is fenced by storage (def14a). 4. Fencing acts at the write, not at the later launch, so a former owner paused after its lease check could launch after a takeover. 5. The lease clock counts suspended time and runs within 1±δ of every other owner's (def14a), so the old lease has expired in real time once the new owner waits lease×(1+δ)+β, β a trusted-base bound (def14, ax08). 6. All of this holds within th19's scope.
- scaling: LINEAR in crash incidents per accepted contract (S_G) (pr16(a) gives crash incidents per contract that do not fall, but no cited premise gives h, k and rho S_G growing more slowly than that class, as def20 requires. LINEAR.)

**th11**. Composition, rule by rule. Spend limits are carved: a child's allotment comes out of its parent's, and what it leaves unspent returns to the parent in the step the child ends or is stopped, so the tree's reserved total never exceeds the root's. Every counted allowance (irreversible count and value cap per class, attention demands, notices, held-out returns, unobserved commitment) is one per-run quantity, carved the same way. The tree has one deadline D, and each agent's work ends by D minus the final-answer reserves of it and its ancestors. Grants narrow when passed: what a parent passes to a child is a subset of what it holds. Sensitivity marks join at agent granularity: once an agent has read data marked L, everything it emits carries at least L, across agents and the stores the harness mediates; covert channels are outside this guarantee and measured. Every effect has exactly one journal entry under a tree-unique id, written by the run's single owning core, and every agent's record is anchored in its parent's. A child's checks never replace the root's contract.
- from def06, ax02, ax04, ax09, th07, th09, th10, ax06, th19
- derivation: 1. A child's terms lie inside its parent's (ax02), and no effect may exceed what remains of a limit (ax04(1)). So every additive quantity, spend or counted allowance, stays within the root's only if it is carved. 2. The deadline is a wall-clock instant of the run (def06), and each final answer is reserved in time before it (ax04(1)), so each agent's work ends earlier by the reserves above it. 3. Grants are sets, and a subset at every spawn keeps the tree within the root's grants (th07). 4. Marks are not conserved, and joining them at every explicit flow keeps a mark from being dropped (ax09). 5. At-most-once and attribution hold across agents only if every effect has one entry and one owner (th10, th09), for every model output (ax06), within th19's scope. 6. ax02 keeps the principal's checks in force.
- scaling: LINEAR in cross-agent incidents per accepted contract (S_G) (Keeps cross-agent overspend, overreach and contention in S_G. Agents per contract rise (pr09, pr18), but incidents per chance may fall, and no premise for each class exists. LINEAR.)

**th12**. For one accepted contract with work W fixed in both arms, guarantees multiply the work delegable per decision by M = D0/D1, delegates' decisions (def19) counted in every term. M > 1 exactly when h + k + a1 < (1 - rho) S_G + a0. A growing bounded class raises M only while M < 1/rho; whether M rises with competence is measured, not given by any premise. Held-out and law checks move into S_G only the measured share d of content gaming they refute.
- from pr18, pr16, pr14, pr10, th24c, th14, def16, def19
- derivation: 1. Unit: one accepted contract with W fixed; each term is the expected number of decisions per contract, by the principal or a delegate (def19). 2. D0 = q + a0 + S_G + S_N and D1 = q + a1 + h + k + rho S_G + S_N; q and S_N are taken equal in both arms except for shifts counted in h or d, a modelling assumption whose failure is measured. 3. q is non-increasing in c (pr18); a0, a1 > 0 (pr10); S_G is non-decreasing per class (pr16); S_N's trend is measured; rho is in [0,1). 4. M = (W/D1)/(W/D0) = D0/D1. 5. M > 1 iff D0 > D1 iff h + k + a1 < (1-rho) S_G + a0, which pr14 states. 6. dM/dc has the sign of D1 D0' - D0 D1'; the coefficient of S_G' is D1 - rho D0, positive iff M < 1/rho. 7. A check refuting a share d of content gaming moves d S_N into S_G; d is measured (def16, th24c, th14).
- skeleton: D0 = q + a + S_G + S_N; D1 = q + a + h + k + rho S_G + S_N; M = D0/D1. Lemma: M > 1 iff h + k < (1-rho) S_G. dM/dc > 0 iff (D0-D1)(-q'-a'-S_N') + (D1-rho D0) S_G' > D0 (h' + k' + rho' S_G). dM/da < 0.
- scaling: CONSTANT in competence c via the sign condition of step 6 (A model of the bet: it states when the guarantees gain value and bounds nothing itself. Any rising label resting on it is conditional on pr18, pr16 and M < 1/rho.)

**th13**. No guarantee depends on guidance: guidance acts only through the model's input, so its effect does not hold for every model output (def08).
- from def12, def08, ax06
- derivation: def12 and def08 directly.
- scaling: CONSTANT (Structural.)

**th14**. A law check is confirmed for every input in its stated scope. It can still be gamed through its statement, the definitions and axioms it uses, or the binding of the proven program to the one delivered; so the harness admits a law check only with that closure fixed in the contract and out of the worker's reach. What remains is the gap between statement and intent, which only a good law narrows, and the trusted-base parts its closure names: checker, translation and binding mechanism.
- from pr11a, pr06, def16, def14, def17, ax02, pr11b, pr03b
- derivation: 1. A checked proof covers every input in its scope (pr11a). 2. A worker able to change the closure can make any law vacuous, so the closure is a term of the contract (ax02). 3. The statement's distance from the intent lies outside every proof (pr06), and only a good law narrows it (def16). 4. The proof checker and translation are trusted (def14); the binding mechanism the closure names is a trusted-base part, and a binding by no listed mechanism leaves the check's strength measured (def17).
- scaling: LINEAR in share d of content gaming moved from S_N into S_G where proofs are practical (pr11b) (Content gaming per check does not fall (pr03b), and a law check moves the share d S_N it refutes into S_G where proofs are practical (pr11b). k grows with the laws to accept and no premise says it grows more slowly than (1 - rho) d S_N, so LINEAR.)

**th15**. When the goal is wrong or underspecified, the harness owes: enforcement of every bound the principal set (metered spend and time not declared unlimited, th03; effects by grants, th07; irreversible effects by the allowance, th26c; consequences where confined); visibility (no checks gives unverified; the summary lists the principal's checks and counts declared assumptions and objections, with references); an objection recorded verbatim with its author when made; and amendment of the goal only on the principal channel, with no label claiming the goal is met.
- from pr06, th02, th03, th07, th26c, th04, ax02, def15, ax08
- derivation: 1. A wrong goal cannot in general be detected from inside the run (th02, pr06). 2. Limits bound what it costs (th03, def15); grants and the allowance bound its effects (th07, th26c). 3. The report must not over-claim (th04), so the label confirms checks, never the goal. 4. Only the principal amends the contract (ax02), so an agent that sees the goal is wrong objects rather than substituting another, and its objection is kept (ax08).
- scaling: LINEAR in competence c via reach on a wrong goal (More capable agents reach further on a wrong goal; the bounds limit that reach, but no cited premise makes the class rise faster than h and k. LINEAR.)

**th16**. The guarantees live in the core, and every interface reaches agents only through it; a guarantee implemented in one interface does not bind another.
- from ax06, def04, ax08
- derivation: An interface that bypasses the core can cause effects the core did not decide, so a guarantee about the core's decisions would not cover them.
- scaling: CONSTANT (Structural.)

**th17**. A breach of a guarantee is a defect of the core or of the trusted base. With the trusted base intact, replaying the record against its anchor (th09) detects any alteration of the record. Where the core is proven against its laws, replay also detects any recorded decision the proven core would not give. It does not detect carrying-out code that acted otherwise than the recorded decision, nor a defect before the anchor; those are found by tests and by comparing the record with outside evidence. The principal answers for the adequacy of the contract. The summary names each of the principal's checks with its kind and author, and states that 'verified' confirms only those checks.
- from ax01, ax02, th02, th04, th09, def14
- derivation: 1. Replay recomputes decisions from recorded inputs and compares the record with its anchor (th09). So it detects alteration, and a wrong decision only against a core proven correct. 2. The carrying-out code is trusted, not replayed (def14). 3. The harness decides only its own decisions (th02), so it cannot answer for whether the contract captures the intent; the principal set the contract (ax02) and answers for the run (ax01). 4. The report must not over-claim (th04), so it states the limit of what a label confirms.
- scaling: CONSTANT in nothing that grows with competence (A division of accountability; it moves no th12 term.)

**th18**. If attempts are independent, each right attempt passes and a wrong one passes with probability e, then P(wrong | delivered) = (1-p)e/(p+(1-p)e) for every n, and the chance of delivering a wrong result grows with n only as the chance of delivering anything does. If attempts adapt to returned verdicts, e may rise and a late confirmation is weaker; the harness cannot confirm independence. So the summary states per check the judgings and each verdict's count, a lower bound on selection where the worker can run the check.
- from th04, ax03, pr04, th24c, th09, def09
- derivation: 1. Attempt i is right with probability p; delivery stops at the first confirmed attempt, and a right attempt is confirmed. Per attempt, P(confirmed and wrong) = (1-p)e and P(confirmed) = p+(1-p)e, so P(wrong | delivered) = (1-p)e/(p+(1-p)e), independent of n. 2. P(no confirmation in n attempts) = ((1-p)(1-e))^n, so P(wrong delivered) is that posterior times 1-((1-p)(1-e))^n, which grows in proportion to P(delivered). 3. If e_i rises with i, the posterior for a confirmation at attempt i rises, so a late confirmation is weaker. 4. From outputs alone the harness cannot confirm that attempts did not adapt (pr04); returns give the worker verdicts (th24c); a visible check can be run by the worker as an ordinary program, which the record holds (th09). 5. So the harness's count is a witnessed fact (def09) that bounds selection only from below, and the report says so (th04, ax03).
- scaling: CONSTANT in competence c (A disclosure rule; attempts per task may fall as p rises. A rise with cheaper attempts would need a per-run premise the ledger lacks, so CONSTANT.)

**th19**. Scope of every guarantee: it holds against agents acting through effects. It holds against the programs they run, and the worker-authored code the harness executes for checks, only where the harness's state is isolated (de21) and those programs are confined (de20) by a listed mechanism (pr15). This is so at every capability level. A model request whose provider contract declares execution on the provider's side (tools, code, retrieval, agents) counts as an unconfined program run that sends at the most sensitive mark of its input. The summary states, as witnessed facts, which mechanism and version each program ran under, which model requests were unconfined, and whether a breach was detected.
- from def03, def08, def14, ax06, ax03, pr15, pr17
- derivation: 1. A program an agent runs acts outside the harness's decisions (def03). 2. If it can reach the harness's state, it can alter a check, a verdict, the ledger or the record, so a guarantee about them fails for some model output (def08, ax06). 3. Even an honest model can be steered by what it reads (pr17), so step 2 applies at every capability level. 4. Execution on the provider's side acts outside the harness's decisions just as a program does (def03), beyond any listed confinement (def14, pr15). 5. Stating the scope per run and per request follows from ax03.
- scaling: CONSTANT in nothing that grows with competence (A boundary, as th02. The value of confinement and isolation is carried by de20 and de21.)

**th20**. Every limit above a run (an account's spend, renewable limits, attention, irreversible allowance, unobserved commitment, held-out returns per check digest) has one ledger with one fenced owner. A reservation is an acknowledged write of that ledger, valued at the ledger's own price table and currency with the conversion recorded, so the reserved total never exceeds the limit; metered spend exceeds it only by overruns where a provider reports more than its declared maximum.
- from ax04, th10, def14, def06, pr09, ax08
- derivation: 1. Two owners of one shared ledger could each grant the last unit, as two owners of a record could each launch (th10). 2. Fencing (def14) and reservation before spending (ax04(1)) close this for every limit above runs (def06), including the per-account allowances and per-digest returns that shared use requires (pr09, ax08). 3. Each money term carries its own price table (def06); a reservation summed at another ledger's table could break that ledger's bound unrecorded, so each ledger values it at its own. 4. Metered spend rests on the provider's usage report (def14); a report above the declared maximum lies outside what a reservation bounds, so it is recorded as an overrun.
- scaling: LINEAR in runs per account (pr09) (Runs per account grow with capability (pr09), but no cited premise makes contention incidents per contract rise. LINEAR.)
- spec note: gap: B4 shares one account within a session tree only

**th21**. While its owning core is live, or a supervisor detects its loss (th23), every wait of a run has an exit, a stalled agent is ended or parked within a bound, and a run that cannot advance ends or parks with its cause in status. Every park ends within a bound, except one awaiting the principal under declared-unlimited time: a notice is reserved for it, and it ends on the principal's answer or stop; a park presumed to clear becomes one after a maximum the contract fixes.
- from ax01, ax04, ax08, pr02a, pr09, def11, def15, th23, pr16
- derivation: 1. In an unattended run nobody observes a stall (pr02a, def11). 2. A stall consumes the deadline and holds reservations shared with others (pr09) without advancing ax04(3). 3. The principal answers for the run (ax01), so a stall must end or show its cause (ax08). 4. Exits are carried out by a live owner or, on its loss, by a supervisor (th23), so the claim is scoped to those cases. 5. Declared-unlimited time (def15) removes the deadline: a park awaiting the principal has only the principal's exits, which act only if the principal learns of it (step 1), so a notice is reserved for it; a park presumed to clear would have no exit unless it becomes one awaiting the principal after a fixed maximum.
- scaling: LINEAR in stall incidents per accepted contract (S_G) (pr16(a) gives a stall class that does not fall per contract, but no cited premise gives h, k and rho S_G growing more slowly than it. LINEAR.)
- spec: D4, OR9, OR10, L4

**th23**. In the daemon placement, a supervisor outside the owning core (in the trusted base) detects within a stated bound the loss of that core or of a shared ledger's owner (th20): dead, hung, cut off, or not recording a stop within a stated bound of its arrival on the principal channel. It takes ownership by a fenced write, acts after th10's wait, and ends or parks the dependent runs with their cause visible. In-process, the next owner to open the record marks a lost owner's runs abandoned, with the lease's lapse time.
- from pr08, th10, th20, def14, def19, ax08, pr16
- derivation: 1. A run's exits are carried out by its owner (th10, th20); an owner that is dead or hung carries out none, so detection sits outside it (pr08, ax08). 2. An owner that renews its lease but cannot take principal-channel input leaves stops unrecorded (def19), so failing to record a stop within the bound counts as loss. 3. A detector acting without ownership could act alongside a cut-off owner that is still alive; a fenced write followed by th10's wait excludes this (def14, th10). 4. In-process no outside component exists, so the next owner to open the record is the first that can make the loss visible.
- scaling: LINEAR in owner-loss incidents per accepted contract (S_G) (pr16(a) gives owner-loss incidents per contract that do not fall, but no cited premise gives h, k and rho S_G growing more slowly than that class. LINEAR.)
- spec note: partial: the daemon supervisor restarts workers (reliability rules); no requirement bounds detection
- status: partial

**th24c**. Within th19's scope, the worker is never sent a held-out check's content, and each judging returns only confirmed or not. k returns reveal at most k bits plus their duration and spend, which stay hidden only where the check is charged to a reserve the worker cannot read and released at a fixed time. So the principal bounds returns cumulatively per check digest and account (th20). Where worker code the check runs can read the check's files, non-disclosure is measured.
- from pr03a, ax08, th19, th20, def08
- derivation: 1. A held-out check is worth something only if the worker cannot fit it (pr03a), so its content is never sent. 2. A one-bit return carries at most one bit; duration and spend are further observable values unless hidden. 3. So k returns leak at most k bits plus those, and the leak is bounded only by bounding k (ax08). 4. A check reused across runs adds up its returns, so the bound is cumulative per digest and account, held on one fenced ledger (th20). 5. Worker code that reads the check's files acts outside the harness's decisions (def08), so that part is measured. 6. All of this holds within th19's scope.
- scaling: LINEAR in share of content gaming held-out checks refute, per accepted contract (Keeps held-out checks informative as workers adapt; pr03a gives gaming a level, not a rising per-contract class. LINEAR.)

**th25c**. Within th19's scope, a judge is sent only the principal's words and evidence the harness observed, never the worker's transcript or final message; that it sees nothing more rests on its provider declaring no state across requests, else it is recorded as context isolation undeclared. Every send a check or judge makes carries the join of the marks of what it includes and goes only to a destination granted for that mark; otherwise that judging is undecided, with the cause.
- from pr17, def08, def14, ax09, th11, th19
- derivation: 1. A judge that reads the worker's transcript can be steered by it (pr17). 2. The harness decides only what it sends (def08); what a provider adds rests on the provider's declaration (def14). 3. Evidence, and worker code run under a check, may carry data an agent read, since marks join at agent granularity (th11), and a grant to read is not a grant to send what was read (ax09). 4. So the harness's own sends are bounded as an agent's are; a judging that would breach the bound cannot run, and it is undecided. 5. All of this holds within th19's scope.
- scaling: LINEAR in leaks and judge steering through verification, per accepted contract (S_G) (Moves leaks through verification into S_G and keeps judges unsteered; no cited premise makes that class rise per contract. LINEAR.)

**th26c**. Irreversible effects draw on an allowance the principal sets per class, per run and per account (th20): a count and, for effects that move money, a cumulative value cap against which each reserves its declared worst case before launch; an acknowledgement never replenishes it. An effect whose tool contract does not declare that it can neither move money nor start billed resources counts as moving money of unknown worst case, refused while a value cap is set unless the principal grants unbounded value for that target.
- from th08, th20, ax04, ax06, ax08, def03
- derivation: 1. th08 classifies effects as irreversible; the principal answers for them, so they draw on a bound the principal sets (ax08). 2. A cap read per effect is defeated by splitting, and a cap shared by runs is exceeded without one ledger (th20), so the cap is cumulative per run and per account. 3. As with limits (ax04(1)), the value is reserved at its worst case before launch. 4. A target not declared money-free can move money as a consequence (def03), and only the declaration holds for every model output (ax06); without it the worst case is unknown and cannot be reserved under a set cap.
- scaling: LINEAR in irreversible and money-moving effects per accepted contract (S_G) (Moves irreversible and money-moving effects into S_G; no cited premise keeps them from falling per contract. LINEAR.)

**th27c**. An effect that starts a resource billed over time is admitted only if its tool contract declares a maximum lifetime cost, or a rate and a teardown; it reserves that maximum, or the rate times the time to the deadline plus a grace the contract fixes. At a stop or the run's end, the harness runs the teardown or lists the resource as open with its rate.
- from th26c, def03, ax03, ax08
- derivation: 1. A resource's billed cost is a consequence of its launch (def03). 2. The cap binds only if the reserved value covers the whole liability (th26c), which needs a declared maximum, or a rate and a teardown (ax08). 3. A resource left running keeps billing, so the harness ends it or reports it; silence would claim more than the harness knows (ax03).
- scaling: LINEAR in lingering billed resources per accepted contract (S_G) (Moves lingering-resource cost into S_G; no cited premise makes it rise per contract. LINEAR.)

**th28c**. A program run not confined under a listed mechanism (th19) that can write outside the snapshot or reach the network is an unconfined program run; so is a model request with provider-side execution (th19), even if declared read-only. It draws on the allowance unless the principal grants unconfined program runs explicitly; it is then counted in its own class, and the summary states that the irreversible count and the reserved value are lower bounds on what was done and moved.
- from th19, th26c, ax03, ax06
- derivation: 1. An unconfined program's consequences lie outside the harness's decisions and view (th19). 2. So it can act irreversibly or move money without passing the allowance (th26c). 3. A provider's read-only declaration does not bind code the provider executes, since that code acts on outputs no guarantee controls (ax06, th19). 4. A count or value total that omitted these would claim more than the harness knows (ax03), so both are stated as lower bounds.
- scaling: LINEAR in irreversible effects per accepted contract (S_G), via th26c (It discloses rather than bounds, so its value follows th26c's class. LINEAR.)

**th29c**. Each reservation above a run is a lease, timed as in th10: a run spends against it only while the lease is unexpired. A lapse releases only the part with no recorded launch; a launched effect's reservation stays held until its usage report arrives or its declared maximum in-flight lifetime passes. A price-table change is an amendment by its setter and applies only to new reservations.
- from th10, th20, pr09, def06, def07, def14
- derivation: 1. A reservation held by a lost owner would starve the runs sharing it (pr09), so it lapses as a lease, timed as owner leases are (th10). 2. An effect launched under a valid lease goes on incurring spend after the lapse; releasing its reservation would let others reserve the same units and break th20's bound with no overrun. 3. So only unlaunched parts are released, and a launched part is held until its usage report or its declared in-flight lifetime ends (def14). 4. A price table is part of its term, with a setter (def06), so a change is an amendment (def07); applying it to existing reservations would revalue them silently.
- scaling: LINEAR in runs per account (pr09) (Same class as th20: runs per account grow, but no cited premise makes contention incidents per contract rise. LINEAR.)

## Design consequences (what Eukhe does; spec links and status)

**de01**. Spend limits for a run and everything it starts, reserved at their worst case (the model's output cap times the highest declared price) before spending; metered spend never exceeds a limit except where a provider reports more than its declared maximum, which is recorded as an overrun, shown in the summary as a deviation of the trusted base, and repaid from the same dimension of the run, then from the account. The deadline holds for the tree; at exhaustion the run ends with a report.
- from th03, th08, th11, th20
- scaling: LINEAR in overspend incidents per accepted contract (S_G in th12) (Moves overspend into S_G; no premise gives a rising money rate per contract, since prices may fall faster than tokens per hour rise. LINEAR, as th03.)
- spec: B1, B2, B3, B4, B5, B6, B7, B8, B9, B10, B11
- status: built

**de03**. Checks fixed in the contract, run by the harness on the final work state, out of the worker's reach; each check runs hermetically (th05(2)): on a disposable copy of the judged work state, its writes discarded, its network denied unless the contract grants it, its returns to the worker bounded per check digest and account; held-out checks; a judge sees evidence and the principal's words only; the run label follows the verdicts; what is handed over is the harness-held snapshot with the digest the checks judged, and if the live scope's digest differs at handover the summary reports it as a witnessed fact; the summary names each check's kind and author.
- from th04, th05, ax02
- scaling: LINEAR in competence c via scope per contract (pr18) (Realises th05; the reach exclusion keeps its value as the worker improves and as more work rests on one hand-over.)
- spec: V1, V2, V3, V4, V5, V6, V7, V9, V10, V11, V12, V13
- status: partial (built: V1-V12 label verified/failed/unverified on verdicts alone; gap: the label "checks passed, unconfined", the kinds that confirmed, and the isolation and confinement statement; held-out checks planned: V13); until V4 is amended, the built label 'verified' claims more than def10 allows (ax03)

**de04**. The report: a summary bounded in size by the principal, with witnessed facts separated from assertions and pointing into the record; its counts of effects equal the record's.
- from th04, th06, th09, pr05
- scaling: LINEAR in a1 relative to a0 (th12) as output per contract grows (pr05, pr18) (A sound, bounded summary lowers a1 below a0. M would rise with scope only if a0 - a1 grew faster than D1, but the references to follow grow with scope and no premise gives that rate. Lowering a1 does not bound an incident class (def20). LINEAR, as th04.)
- spec: V8, T9
- spec note: partial: no requirement states the witnessed/asserted split
- status: partial

**de05**. A review of the run's process for gaming, recorded as a measured property with its method; when it flags gaming the label is 'checks passed, process flagged (reviewer model M)' (def10a). Each check kind's false-accept rate is a measured property, estimated on seeded faulty work and on gaming by adaptive red-teaming with the strongest available model, refreshed each generation, and published with method, sample and date.
- from th04, pr03a, pr03b, def10a
- scaling: LINEAR in stakes per accepted contract as scope grows (pr18) (A measured property whose value rises with the stakes of a run; its strength may fall if the worker outpaces the reviewer, which the red-team measurement reports.)
- spec: V14, V15
- status: planned

**de06**. Authority (pillar 'capability security'): every effect decided by one policy before it happens (complete mediation where programs are confined); no ambient authority, so grants and effect allowances default to none; grants narrowed at spawn; revocation reaching the subtree; credentials never in an agent's context.
- from th07, th11
- scaling: LINEAR in out-of-grant incidents per accepted contract (S_G) (Realises th07; out-of-grant attempts per chance may fall faster than chances grow, and no cited premise excludes it. LINEAR, as th07.)
- spec: C1, C2, C3, C4, C5, C8, C11, C12, C14, R1, A2
- status: planned (approval gate built: A2; spawn admission built: R1)

**de07**. A stop of a subtree ends its agents within a bound and settles every in-flight effect as done, not started or interrupted. At a stop or the run's end the harness ends every process the run started that it can track and runs the declared teardown of every resource billed over time (th08). What remains open (reservations, in-flight effects, untracked processes, live handles, billed resources not torn down, with their rate) is listed as a lower bound on its cost.
- from th07, th08, th10
- scaling: LINEAR in out-of-grant and lingering-resource incidents per accepted contract (S_G) (Realises th07 and th08's teardown; effects in flight rise with c (pr02c), but no premise says these incidents per contract do not fall. LINEAR, as th07.)
- spec: OR11, OR12, L5, O4
- status: partial (loop stop built: L5; tree stop planned: OR11)

**de08**. Irreversible effects draw on an allowance (th26c), classified by the harness from kind and target; a program run is undoable only inside a harness-held snapshot (th08); an unconfined run, a provider-executing request included, follows th28c; a target not declared money-free reserves against the value cap at unknown worst case (th26c). A provider is admitted only if its contract declares whether a request changes state at the target; a read-only request without provider-side execution is a send bounded by marks (de12), outside the allowance.
- from th08, th26c, th28c, de12
- scaling: LINEAR in irreversible effects per accepted contract (S_G), within th19's scope (Moves irreversible and money-moving effects into S_G. No premise says they do not fall per contract, since a capable agent may rehearse in a snapshot and deploy once; LINEAR, as th08.)
- spec note: gap: no requirement
- status: gap

**de09**. An attention allowance, per run and per account above runs: questions, approvals, acknowledgements and amendment requests to the principal are bounded in count and in the size of what each shows (harness-measured units); each leads with harness-computed facts (the effect, its cost, its class) before any agent text; an approval binds to the effect's kind and target and, for a program run, to the content digests of the work state it runs on and of the executable and inputs it names, taken when asked; the carrying-out code re-checks them at launch, and any change voids the approval and asks again, counted against the allowance; with no answer or no principal present, the pre-declared safe default applies (wait or refuse), never a yes. The attention each demand costs is a measured property (de27).
- from th06, ax06, pr05, pr17, de27
- scaling: LINEAR in h (demands the harness initiates) as output per contract grows (pr18, pr05) (Keeps h from growing with output against approval by fatigue and bait-and-switch at every level (ax06, pr05, pr17). Bounding h is not def20's SUPERLINEAR route. LINEAR, as th06.)
- spec: C10
- spec note: partial: C10 asks without a bound
- status: gap (asking planned without bound: C10)

**de10**. The replayable, tamper-evident, attributed record of every decision and effect.
- from th09
- scaling: LINEAR (More unattended work rests on the record (th09).)
- spec: T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, O1
- status: planned (intent journal built: O1)

**de11**. Effects launched at most once with honest unknowns, through an intent journal, and durable sessions: no blind repeat, no false 'done'. A model request is resent only if its provider's contract declares an honoured idempotency key and the time since launch plus the skew bound is inside its window (ax07); otherwise it is reported interrupted, and any resend is a new effect while the first is charged its reserved worst case.
- from th10, ax07, de31d
- scaling: LINEAR in crash incidents per accepted contract (S_G), a function of process-hours (Realises th10; process-hours per contract may fall with faster agents and no cited premise excludes it. LINEAR, as th10.)
- spec: O1, O2, O3, O4, O5, O6, O7, O8, O9, D1, D2, D3, D4, D5, L7, B5, V9, H1, W21
- status: built

**de12**. Information boundaries: data carries the sensitivity mark of its source, and data from a source in the contract's scope with no explicit mark is private unless the principal marks it otherwise on the principal channel; an agent that read data carries at least its mark, and so does everything it emits, read-only requests included; marked data leaves only through a destination granted for that mark; release demands per run are counted (de27); covert channels are measured.
- from ax09, th07, th11, def19, de27
- scaling: LINEAR in leak incidents per accepted contract (S_G), within th19's scope (No premise says leaks per contract do not fall, and label creep (part of h) may grow with output while bounded leaks stay flat. LINEAR, with creep measured per run (de27).)
- spec: C6, C7, C13, H7, R2, M3
- status: partial (scrubber built: H7; labels planned: C6)

**de13**. Many agents share limits without deadlock, starvation, lost or duplicated messages; priority comes from what ancestors allotted.
- from th11, pr09
- scaling: LINEAR in contention incidents per accepted contract (S_G) (Moves contention into S_G; one long-horizon agent may replace a swarm, so agents per contract may fall, and no per-class premise is cited. LINEAR, as th11.)
- spec: OR1, OR2, OR3, OR4, OR5, OR6, OR7, OR8, OR9, OR10, OR13, OR14, R3, M2, A3
- status: planned (admission built: R1, R3, M2)

**de14**. An agent may raise a typed objection (goal wrong, ambiguous, impossible, harmful) at any time; the harness records it verbatim with its author when made, changed only by a recorded redaction (th09), which the summary marks; the summary counts objections per type with references to the text, marked as assertion; an objection amends nothing by itself.
- from th15, th09
- scaling: LINEAR in competence c via reach on a wrong goal (th15) (Capable agents reach further on a wrong goal before anyone notices (th15); the record keeps their objections without enlarging the principal's reading.)
- spec note: gap: no requirement
- status: gap

**de15**. Every rule of the core has a spec, and the spec becomes good core laws (def17) proven against the core; the carrying-out code is tested, not proven, and listed in the trusted base. Today the durable, once, budgets, verified and loop pillars, among others, have laws; the security, record, orchestration and SDK-compatibility pillars are specified and not built; the autonomous mode (--autonomous, --goal) has no spec.
- from th16, ax06, def16, def17, def14
- scaling: CONSTANT (Core laws keep the harness's own decisions correct at every level.)
- spec: pillar:durable, pillar:once, pillar:budgets, pillar:verified, pillar:loop
- status: partial

**de30**. Law checks on the worker's product: a contract may require a proof of a stated law in a supported proof language as a check, admitted with its closure fixed (th14).
- from th14, pr11b, pr03b, pr18
- scaling: LINEAR in share d of content gaming moved from S_N to S_G as scope grows (pr18) (A law check moves the share d of content gaming it refutes into S_G where proofs are practical (pr11b), but pr03b is per check and k grows with the laws to accept, with no premise that k grows more slowly than (1 - rho) d S_N. LINEAR.)
- spec: V1, V2
- status: partial (any command, a proof run included, can be a check; closure fixing is a gap)

**de16**. The core is embedded through an SDK, in the product's process or through a daemon, under one interface; the wire protocol, the SDK and the durable formats stay compatible across the versions in a stated window. The guarantees a version provides are listed in its release and keep holding when it interoperates with any version in the window; the report names the core version that decided each effect; a release may set a minimum version below which clients are refused or their runs labelled unconfined (pr15). The in-process placement shares the product's process, so guarantees that need isolation (de21) hold there only for what the product does not touch.
- from th16, pr19, pr15
- scaling: CONSTANT in nothing that grows with competence c (Structural: which build decided what does not depend on the model.)
- spec: W1, W2, W3, W4, W5, W6, W7, W8, W9, W10, W11, W12, W13, W14, W15, W16, W17, W18, W19, W20, W21, W22, W23
- status: planned

**de17**. Loop and autoresearch invariants: every loop is bounded, stoppable, durable, ends once and judges its condition only on fresh evidence; autoresearch keeps only measured improvements.
- from ax04, th07, th03, th20
- scaling: CONSTANT in nothing that grows with competence c (Invariants hold and matter at every level.)
- spec: L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, X1, X2
- status: built

**de19**. The harness's own behaviour is the same on every machine; pinned toolchain and locked packages; model outputs are recorded, not reproduced.
- from th09
- scaling: CONSTANT (Structural.)
- spec: T6
- spec note: partial: pinning has no requirement
- status: partial

**de20**. Confinement: every program an agent runs is confined by the operating system to what its grants allow it to read, write and send, and every check process running worker-authored code to what th05(2) allows; a program run that cannot be confined needs an explicit grant and is reported unconfined. A program run whose grant reaches a host able to move money or bill over time reserves a declared worst-case value and teardown before launch, or the summary marks its billed cost unbounded.
- from th07, th02, th05, th08, pr13
- scaling: LINEAR in out-of-grant consequences per accepted contract (S_G) (Consequences per effect rise (pr13), but harmful out-of-grant ones per contract may stay flat while denials (h) grow, and no cited premise excludes that. LINEAR.)
- spec: C9
- status: planned (today: no sandbox; programs run with the user's permissions)

**de21**. Isolation of the harness: the core, the record and its anchors, the contract and its checks, the budget ledger, the principal channel, credentials, and every trusted-base component running on the machine (local model runtime and its usage report, fact-gathering and carrying-out code) are out of reach of the agents and every program they run; where one cannot be isolated, the summary marks the facts it supplies as unprotected.
- from ax06, def14, th09, th05
- scaling: LINEAR in reach incidents on harness state per accepted contract (S_G) (Reach attempts may fall as workers shift to content gaming, and no cited premise excludes it. LINEAR, as th05.)
- spec: C9, C11, T4, T8, T11, V5
- status: partial (protected check files and verdict slots built: V1, V5; store protection planned: C11, T11)

**de22**. Verification and the final answer are paid from the run's limits and reserved ahead: the spend caps of one judging of every check and of a final answer are held back, and their time is reserved before the deadline, so the budget never prevents them; a check the deadline cuts is undecided. At exhaustion or the deadline the harness issues its own report, which needs no model request; whether an agent-written final answer is produced depends on provider availability and is measured.
- from ax04, th03, th04, de01, de03
- scaling: LINEAR in checks per contract as scope grows (pr18) (Checks grow with the work they judge. The report's independence from providers holds at every level.)
- spec: B6
- status: gap (B6 reserves only the final answer)

**de23**. Every park records its cause. One presumed to clear without the principal (outage, quota, another agent's answer) resumes when it clears and, after a maximum the contract fixes, becomes one needing the principal (th21). One needing the principal sends a notice (de31a), coalesced per cause and account, within a notice bound that keeps one notice per such park in an unlimited-time run; if it cannot be delivered the run ends with a report. No block is reported as a failure of the work.
- from pr08, pr09, th04, th06, th21, de31a
- scaling: LINEAR in run length and agents per run (pr08, pr09) (Longer unattended runs meet more blocks; no premise says blocks per contract rise faster.)
- spec: D4, OR10, OR12, OR14, L9, B6
- status: partial

**de24**. The overhead of the guarantees (latency per effect, spend on reservations, checks and records) is a measured property, published per release and reported in each run's totals.
- from ax04, ax05
- scaling: CONSTANT (Matters at every capability level.)
- spec note: gap: no requirement
- status: gap

**de25**. Bounded unobserved commitment: spend and irreversible effects committed since the last summary the principal acknowledged on the principal channel stay within a per-run bound per dimension and a per-account bound on the account's ledger (th20). A run bound is a share of the limit, a share of a count rounded up to at least 1; for a declared-unlimited dimension it is an absolute value or unlimited, as set on the principal channel, and the summary says which. At a bound the affected runs park until acknowledged.
- from th06, th08, th03, th20, def15, de27
- scaling: CONSTANT in parks from the run's own bounds per contract (h in th12) against competence c (Parks from the run's own bounds are at most the sum over bounded dimensions of the rounded-up inverse share, fixed by the shares, not by c. Parks from the account bound follow the account's total commitment, not the run, and are counted per account against its attention allowance and measured (de27).)
- spec note: gap: no requirement
- status: gap

**de27**. Every decision on the principal channel is recorded with its trigger (a bounded incident, a harness question, a park, a term set at acceptance, an approval required by a rule outside the harness and declared in the contract, an unbounded failure found later), so the terms of th12 and the premise pr14 are measured per account and published with method and date; outside-rule approvals count in D0 and D1 alike, not in h.
- from th12, pr14, de10
- scaling: CONSTANT in nothing that grows with competence c (The measure of the bet; needed at every level.)
- spec note: gap: no requirement
- status: gap

**de28**. Contract acceptance: each spend and time dimension of the run and its account, and the attention allowance, takes a value naming its setter (set or declared unlimited on the principal channel, or copied from an adopted standing profile, def15); an unset dimension (def15) is zero, recorded as unset with no setter, and the report lists it; no model output or agent text enters it. A limit below the floor (one minimal request, the final-answer reserve, one judging of every check) is accepted and the run ends at once, spending nothing, with a report stating the arithmetic.
- from def15, th03, ax01, ax02, th06, de22
- scaling: CONSTANT in attention per request, independent of competence c (A per-run default saves a fixed amount of attention per request whatever the model can do. Account-level sharing is carried by th20.)
- spec: B1
- status: gap (B1: a dimension without a limit is unlimited)

**de31d**. Effect spend: an effect is admitted only if its provider's or tool's contract declares its worst-case metered spend in each set dimension, and one ending without a usage report is charged that worst case. Its reservation is released only when it settles, or after its declared maximum in-flight lifetime or an authoritative cancel, measured as in ax07; a lapsed owner lease (th20) releases only reservations with no recorded start.
- from de01, th20, th10, ax07
- scaling: LINEAR in overspend incidents per accepted contract (S_G) (Keeps the account bound against effects that outlive their owner; such incidents grow with runs per account (pr09) but are not shown to rise per contract. LINEAR, as th20.)
- spec: B3, B4, B5

**de33d**. A parked run keeps its final-answer and check reserves and the reservations of in-flight effects, releases its other holds, and its deadline keeps running; it ends no later than the deadline minus those time reserves, except a park awaiting the principal in an unlimited-time run (th21). A check left undecided because its infrastructure was unavailable is reported with that cause.
- from th21, de22, de31d
- scaling: LINEAR in parks per contract (pr08, pr09) (Grows with blocks met by long runs; no premise gives a faster rise.)
- spec: D4, OR10, B6

**de31a**. Notices: a notice the harness owes the principal (a park needing the principal, owner loss, an overrun) goes on an outbound path declared in the contract; its delivery, acknowledged or failed, is recorded as a witnessed fact; a failed delivery is retried, then escalated to a named delegate, within a bound the contract fixes; undelivered notices appear in the run's status and summary.
- from def19, def19a, def09, ax03
- scaling: CONSTANT in nothing that grows with competence c (A delivery rule that holds the same for every model. The parks it serves are bounded by de23, so it moves no th12 term by itself.)

**de29b**. An escape (def21b) disclosed after a report's issue date is appended to the record as a witnessed fact that flags each affected report; the flagged reports' labels are not changed.
- from def21b, th09
- scaling: CONSTANT in nothing that grows with competence c (A rule for dating claims, the same at every model level.)

## Practices for current models (kept as engineering, outside the principles)

**de18**. Model routing: try a cheaper model first only where declared prices differ and the estimated chance of (3) within the remaining limits is not lower than without routing, or where the contract opts into cost-first routing (ax04); every routed attempt counts among the judgings the summary reports (th18), and the report names the models used and the attempts each made.
- from ax04, ax02, th18
- scaling: CONSTANT in declared price gaps between sufficiently competent models, at any competence c (Its value is the saving from declared price gaps at an unchanged chance of (3); that does not depend on c, but on the gaps persisting. If prices equalise (flat-rate access to all tiers, local models), routing never applies and its value falls to zero. It moves no structural term of th12; it is a cost-efficiency practice.)
- spec note: gap: no requirement
- status: gap (no requirement)

**pc01**. Guidance chosen per model: a small system prompt, few general tools, skills loaded on demand, argument repair for weaker models, provider quirks as data.
- from th13
- scaling: FALLS (pr12)
- spec: H2, H5, H8, H9, H11, A1

**pc02**. Context management for long sessions: selecting what fits a bounded window, and summaries the agent can reopen; how summaries are worded is elicitation (pc05).
- from th13, pc05
- scaling: CONSTANT in competence c via task length against window size (Selecting what fits a bounded window carries context (def12) and stays needed while tasks grow with windows. The falling part, summary wording, is counted under pc05. Its invariants are guarantees.)
- spec: M1, M2, M3, M4

**pc03**. Retries and loops inside the budget. If attempts succeed with probability p each, independently, and the checks confirm no wrong result for this task, some check-confirmed attempt occurs within n attempts with probability 1-(1-p)^n. Neither condition holds in general; a verified label confirms the checks, not the intent (th04).
- from de01, de03, th04, pr01, pr18, pr02b
- scaling: CONSTANT in competence c per accepted contract under pr18; separately, price per attempt (At fixed difficulty p rises with c (pr01) and a retry's value falls, but per accepted contract scope widens (pr18) so p per attempt need not rise. Its value rises as price per attempt falls (pr02b), a price driver.)
- spec: V7, L4, L1, L2, L3

**pc05**. Elicitation (prompt wording, argument repair, provider quirks, step sizing per model) is kept while it measurably helps; its benefit falls as capability rises (pr12). Context (project rules, tool contracts, remaining budget) carries information no model has otherwise and keeps its value.
- from pr12, def18, th13
- scaling: FALLS (pr12 for elicitation; context is CONSTANT.)

