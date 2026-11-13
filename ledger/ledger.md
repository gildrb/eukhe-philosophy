# Eukhe philosophy ledger, version 7

Generated from `ledger.yaml`. Ids: def (definition), ax (axiom), pr (premise), th (theorem), de (design consequence), pc (practice).

Aim: The harness gets more valuable as models get more capable, ideally more than proportionally: each guarantee lets more work be delegated without a human present, and that work is multiplied by capability (th12).

## Definitions

**def01**. Principal: the person, or the organisation acting through persons, on whose behalf a run acts and who answers for it; each term of a contract names the person who set it.

**def02**. Agent: a process that acts on a model's outputs and submits actions to the harness; what a provider executes inside a model request is a consequence of that request (def03, th19), not an agent of the run. Run: the tree of agents started from one request of a principal, with everything they start. Program run: one execution of a program an agent starts; 'run' alone always means the tree.
- from def03

**def03**. Action: anything an agent's process does directly (a request it submits, or a change it makes outside its own memory). Effect: an action submitted to the core and decided by it (a program run, a file write, a message, a network request, a model request, a payment, starting an agent). Consequence: what follows from an effect outside the core's decisions, including what a program does after it starts. Mediation is complete when every action of an agent is an effect.

**def04**. Harness: the software between a principal and the agents of a run. Core: the part of the harness that decides effects; the rest gathers facts and carries out decisions.

**def05**. Goal: the principal's statement of the work wanted. Work state: a snapshot, taken by the harness, of the files in the contract's scope, identified by a content digest. Judging point: a moment the harness snapshots a work state and submits it to the checks: when the root agent claims done, or at points the contract fixes. Final work state: the work state handed to the principal: the snapshot of the last judging point, or in autoresearch the last kept snapshot; the label and the hand-over use it. Check: a procedure, fixed with its execution environment (harness-built, identified by digest) before it judges, with a spend and time cap, that the harness runs on a work state. It reads only that snapshot, its environment and inputs the contract lists (listed inputs are not part of the work state); a check that reads anything else is marked as reading unprotected inputs (th05). It returns confirmed, refuted or undecided (undecided also when it exceeds its cap). Kinds of check, the single list used everywhere: command (sample test or property test), held-out command, judge (a model request sent nothing of the worker's context; its model may be the worker's; the model requested and the model the provider reports serving are recorded), proof (a law check, def17). Worker: the agent processes whose work a check judges, with their contexts.
- from def17

**def06**. Limits: spend limits (money, tokens, model requests, tool calls, returns of each held-out check to the worker) and a time limit (a wall-clock deadline, counted as passed once the harness clock plus the skew bound of def14 reaches it) the principal sets on a run. Budget: the limits of a run. Account: limits the principal sets above runs (per principal or organisation, per period). Grant: a permission the principal gives: which effects, on what, for how long. Provider quota: a limit a provider sets, which the principal does not control. Spend the harness incurs for a run (checks, judges, summaries) counts against the run's limits. A money limit bounds observed units times a price table that is part of that term, with its digest, source and setter; it is not the provider's invoice. A renewable limit caps the units this harness's ledger counts as sent per window fixed in the contract, as a share of a subscription's quota refilled on the provider's window; it is not exchanged with money.

**def07**. Contract: the goal, checks, limits and grants of a run as set on the principal channel (def19), each term naming its setter, and each check with the person who accepted it and its recorded purpose (or a record that the goal stands in for it). A contract has versions: each amendment arrives on the principal channel and is recorded with its author, time and the terms it changes. Agent-set term: one an agent set for a task it started (ax02); it is not a term of the contract, and the report names its author.

**def08**. Guarantee: a statement about the harness's own decisions and record, or a bound on consequences that a listed trusted-base component enforces from such a decision (confinement), that holds for every sequence of model outputs, relative to the trusted base (def14). Measured property: a statement about consequences or model behaviour, estimated from observations and stated with method, sample, date, the population sampled (models, tasks, seeders), and whether the measured model could tell measurement from production.

**def09**. Witnessed fact: a fact the harness computed from its own record: that an effect happened under a grant, decided by a named core build and trusted-base list version; a spend; a stop; and for each check what was observed: 'command X exited with code k on work state S', 'proof P checked for law L by checker V', 'judge request to model M returned verdict v' (the served model is the provider's report, def14). The verdict the harness derives from an exit code is witnessed; what the code means depends on the code that ran. Assertion: content authored by a model or produced by a program an agent ran.

**def10**. Report: what the principal receives when a run ends: a summary whose size the principal bounds in advance, and references into the record. The summary enumerates only items the contract fixes: its checks (kind, author, verdict, times judged), limits and totals (money marked as metered under the named price table, not the provider's invoice), overruns, amendments and whether the final version differs from the accepted one. Whatever agents can multiply (agent-set checks, irreversible effects, objections, assumptions) appears as counts with references, and agent-written text is marked as assertion. As witnessed facts, it states its issue date and the core builds, trusted-base list versions and placements in force, and when they changed. Confinement is in force for a run if and only if isolation (de21) holds, no model request was unconfined (th19), and every program run in it, check code included, ran under a listed mechanism at a version with no escape known as of the report's issue date (pr15), whether or not a grant allowed it to run unconfined. Label: computed only from the contract's checks in the version in force at the final judging point, on the final work state; agent-set checks never enter it. failed if one is refuted; unverified if there is none or one is undecided; otherwise 'checks passed' plus each qualifier that applies: unconfined (confinement not in force), (planned) process flagged (reviewer model M); with no qualifier, verified. The label lists the kinds that confirmed, with no order of strength. 'Verified' confirms the contract's checks and nothing more.
- from pr15

**def11**. Unattended: a stretch of a run in which the principal makes no decision. Attention: the principal's own time (not a delegate's, def19) spent deciding, approving or reading to accept a result; decisions by delegates are counted apart (th12).
- from def19

**def12**. Competence: correct work at a fixed count of tokens and time (not money), including the length of task completed unattended at fixed success. Cost-efficiency: the price of that work. Capability (c): competence, unless cost-efficiency is named. Guidance: harness content that acts only through the model's input. Elicitation: guidance whose effect comes from phrasing or adaptation to one model (prompt wording, argument repair, provider quirks). Context: guidance that carries information the model cannot know otherwise (project rules, tool contracts, the remaining budget).

**def13**. Gaming: passing a check by a means that defeats the purpose the contract records for it (def07), or the goal where none is recorded. Reach gaming acts on the check or on anything it reads outside the judged work state (its definition, invocation, verdict record, environment, listed inputs); th05 bounds it for hermetic checks, and a check marked as reading unprotected inputs has no such bound. Content gaming acts through the work itself (hard-coded outputs, code that detects the check); no guarantee bounds it, except that a law check with its closure fixed (th14) rejects, relative to the checker named in its closure, wrong behaviour on every input in its scope; the share any check refutes is measured. A means nobody foresaw that meets that purpose is not gaming.
- from def05, def07

**def14**. Trusted base: the components a guarantee assumes correct and the harness does not check at run time: storage that keeps an acknowledged write and refuses a write from a superseded owner; a clock that never runs backwards within a process, and a wall clock that after a restart is not behind the last time in the record and lags true time by at most a stated skew ε, checked against an outside reference at restart (if it cannot be checked, key windows count as closed and the deadline as passed); the operating system and its confinement; the core's language toolchain (parser, translation into the proof kernel, proof checker, compiled backend), and for each law check the checker, version and axioms named in its closure; the code that carries out the core's decisions; the provider's report of usage and of the model that served a request, and its declarations of whether a request executes tools or code on its side and whether it keeps state across requests; each tool's declared contract (read-only operations, idempotency keys and their window, in-flight lifetime, authoritative answers); the code that gathers the facts the core decides on (path and target resolution, effect classification, metering); and in the daemon placement, the supervisor outside the owning core (th23). Every guarantee is relative to it; the list marks each part proven, tested or trusted, is published per release with versions, and each guarantee names the parts it depends on.

**def15**. Unset limit: a spend or time dimension the principal has neither set for the run, nor declared unlimited, nor covered by an adopted standing profile. Declared unlimited: a dimension the principal recorded as unlimited on the principal channel. Standing profile: limits per kind of run (interactive, scheduled, loop, autoresearch) that a person of the principal records on the principal channel, identified by digest; a limit copied from it names that person and the digest. The shipped profile contains no unlimited value, and applies only after a person of the principal adopts it on the principal channel, which makes that person its setter.

**def16**. Good law: a law whose statement the principal accepts as the requirement and that rejects some wrong program of the kind it governs (shown by a mutated program it rejects). How much wrong work a law rejects is a measured property: the share of a stated set of mutants it rejects.

**def17**. Law: a statement of what a program must do, checked by a machine proof. Core law: a law about the harness's own core, stated in the core's language and checked by its toolchain. Law check: a law about the worker's product, used as a check, stated in a proof language the release lists as supported, whose checker, version and allowed axioms are fixed in its closure (th14) and listed as a trusted-base part for that contract. Sensitivity mark: a tag on data saying where it may go (secret, private, public).

**def18**. Practice: a feature whose benefit depends on the model in use, kept while it measurably helps; the invariants of its mechanism (termination, budget, isolation) are guarantees and stay in the principles.

**def19**. Principal channel: an input path the harness authenticates as the principal's, or as that of a delegate the principal named in the contract, that no agent and no program an agent runs can write to. A delegate is a person or software outside the run, never an agent of the run or a program it runs, with the kinds of decision and the bounds the principal recorded; the summary counts decisions made by delegates apart from the principal's. Terms, grants, stops and approvals count only when they arrive on it, and each names who set it. A software delegate is recorded as software, with its model if any; its decisions are steerable by what it reads (pr17), so its bounds are cumulative per run and per account, fixed in the contract.

**def20**. Value of a statement: its contribution to the work a principal can delegate per decision (th12), as a function of competence c, per accepted contract. Classes: FALLS (decreasing in c); CONSTANT (independent of c); LINEAR (grows in proportion to what models alone deliver: M of th12 is unchanged by it); SUPERLINEAR (raises M as c rises: it bounds a class whose incidents per accepted contract do not fall, pr16, and its argument cites a premise that the h, k and rho S_G it adds grow more slowly than (1 - rho) times that class; without such a premise it is at most LINEAR). A class is conditional on the premises its argument cites; outside th19's scope a statement that bounds effects is at most LINEAR. If competence stalls, M moves only through th12 terms other drivers move (price, run length, harness maturity); while q is large, M stays near 1 unless S_G is large relative to q. Each scaling argument names the th12 term it moves (rho, a class in S_G or S_N, h, k, or a) and cites only premises in its deps.
- from pr16

## Axioms (values the owner chooses)

**ax01**. The principal answers for what a run does. Delegation is worth the accepted work it yields per unit of the principal's attention.

**ax02**. The contract is the principal's alone. No agent of the run, and no program it runs, sets, widens or relaxes a term (limit, check, grant) of its own task or of an ancestor's; a delegate's decision on the principal channel counts as the principal's within the bounds the principal recorded (def19). An agent may set terms for a task it starts, only inside its own, and those terms add to the child's obligations without replacing any term the principal set.

**ax03**. A report never claims more than the harness knows.

**ax04**. Constraints, never traded: (1) the harness allows no effect whose reserved worst case exceeds what remains of a limit, and none outside a grant; (2) the report claims nothing false. Objective: (3) the checks are confirmed; by default the run ends at the first judging point at which every check is confirmed; a contract may ask to go on improving (autoresearch) until a limit or a stop. Tie-break: (4) among runs that meet (1)-(3) equally, a run is better when it is no worse in any spend dimension and in end time, and better in one. A limit is the principal's own trade between the chance of (3) and its cost. For choices the harness makes under uncertainty within the limits, it does not lower the chance of (3) to save spend unless the contract says so.

**ax05**. A feature is a guarantee, a measured property, or a practice (def18); the principles hold only guarantees and measured properties. Eukhe's bet, that its guarantees together are worth more as capability rises, is th12.

**ax06**. Eukhe calls a property a guarantee only if it meets def08: it holds for every model output, whatever the model, including one that does not cooperate; anything that depends on a model's honesty or competence is a measured property or an assertion.
- scaling: CONSTANT (A criterion for what may be called a guarantee, not a value (as th02).)

**ax07**. An allowed effect authorises one launch. The harness launches a recorded state-changing effect a second time only (a) under an idempotency key the outside system honours, as declared in the tool's contract, while the time since the first launch on the harness clock plus the skew bound ε (def14) is less than the key's declared window; or (b) after an answer the tool's contract declares authoritative that the first will never take hold (a server-side cancel or fence of it, or an answer given after its declared maximum in-flight lifetime, measured the same way). A key or an answer outside the declared contract counts for nothing.
- from def14
- scaling: CONSTANT in nothing that grows with competence c (A chosen rule for when a resend is safe; it holds the same for every model. The value it carries grows only through th10.)

**ax08**. Eukhe's purpose is to make ax01 achievable for unattended runs under ax06: a property shown necessary for that is a requirement on Eukhe; where a theorem also names a mechanism, the mechanism is one sufficient choice, open to replacement by another that meets the same property.

**ax09**. The principal bounds where data may go, not only which effects occur: a grant to read and a grant to send are not together a grant to send what was read.

## Premises (about the world; each with a falsifier)

**pr01**. Competence (def12: correct work at fixed tokens and time) keeps rising through 2029, and the task length completed unattended at fixed success keeps growing.
- falsifier: For 12 consecutive months before 2029-11, either holds: correct work at fixed tokens and time does not improve, or the task length completed unattended at 80% success does not grow; both measured on a held-out task set refreshed at least yearly with contamination controls (tasks published after the measured models' training cutoff).
- scaling: CONSTANT in competence c (this premise is the driver of c itself) (States the trend of c; its role as a premise does not change with c, only its truth does.)

**pr02a**. An unattended run commits spend and effects during intervals in which its principal observes none of them.
- falsifier: In production use, principals observe every effect before the next one for a majority of runs.

**pr02c**. At a fixed price table and a fixed cap on parallel agents, the rate at which an unattended run commits metered spend and effects rises with capability (faster steps, more work per step). A rise driven by falling unit prices is a price driver (pr02b), not capability.
- falsifier: On a fixed task set, at a fixed price table and parallelism cap, metered spend plus effects decided by the core per wall-clock hour of a run is flat or falling across model generations whose competence rose by pr01's measure, 2026-2028.
- scaling: LINEAR in competence c at fixed price and parallelism (The committed rate grows with c; it feeds the S_G classes of the statements that cite it, and under a stall it is flat, leaving only the price driver of pr02b.)

**pr17**. At every capability level, a model's outputs can be wrong, or steered by content it reads (tool results, files, web pages, messages from other agents), without any dishonesty of the model.
- falsifier: none on this horizon: a possibility claim; one wrong or steerable output suffices for def08 and ax06, which quantify over every output.

**pr02b**. Total spend on delegated work does not fall as the unit price of inference falls.
- falsifier: Spend per delegated project falls in step with unit prices from 2026 to 2028.

**pr03a**. Among runs in which agents optimise toward a check, at least 0.1% (recall-corrected) pass it by gaming (def13).
- falsifier: Blind after-the-fact audits, whose recall is measured on gaming seeded independently of the audited models, give a recall-corrected gaming rate under 0.1% of runs for 12 months.

**pr03b**. The rate of gaming per check does not fall as capability rises.
- falsifier: The same recall-corrected rate, with seeding independent of the audited models, falls with each model generation from 2026 to 2028.

**pr04**. From a model's outputs alone, without a record of its effects made independently of the model, no principal can confirm that the model's report matches what it did; for what no such record covers (its reasons, what a program did inside), no method in production use confirms it.
- falsifier: A method certifies per output, in production, that a model's report matches what it did, adopted by 2029.

**pr05**. The hours a principal can give to deciding and reading do not grow with capability, while the output of a run does.
- falsifier: Principals' total hours spent deciding and reading on delegated work grow in proportion to agent output, 2026-2028.

**pr06**. A goal stated in natural language admits readings the principal did not intend, and checks cover only part of what the principal wants.
- falsifier: Runs whose checks all pass are judged by their principals to miss the intent at a rate near zero.

**pr07**. Some effects have consequences no later effect can undo (data sent out, payments, messages read by people, deletions without a copy).
- falsifier: none on this horizon; a fact about the world, kept as a premise because designs rest on it.
- scaling: CONSTANT in nothing that grows with competence (A fact about the world, independent of c.)

**pr08**. Processes crash, machines restart, providers fail, and a run lasting hours or days meets such failures.
- falsifier: none on this horizon.

**pr09**. Resources are shared among runs and agents (an organisation's money, a provider's rate limits, a subscription's quota, a machine), and demand for them rises with capability.
- falsifier: Contention for provider quotas disappears for multi-agent work by 2029.

**pr10**. Producing work (code, text, analyses) gets cheaper with capability faster than the principal's confirming that a stated goal and its checks capture what the principal wants; models may draft goals, checks and laws, but the principal's acceptance of them costs attention.
- falsifier: Specification and review time per delegated task falls as fast as production time.

**pr11a**. Checking a machine-checked proof costs little compared with finding it; a proven law is confirmed without reading the code.
- falsifier: none: a property of proof checkers; kept because designs rest on it.

**pr11b**. Models get better at finding proofs for agent-written code of ordinary size.
- falsifier: Machine-checked proofs remain impractical for agent-written code of ordinary size through 2029.

**pr11c**. Accepting a law statement costs the principal less attention, per unit of work it governs, than accepting the same work by reading it or its tests.
- falsifier: Measured review time per accepted law exceeds review time of the code it governs, on the same tasks, 2026-2028.

**pr12**. The marginal effect of elicitation on a capable model's success falls as capability rises.
- falsifier: Frontier models in 2029 still gain more than 5 points of check-confirmed completion from elicitation, compared with the same models without it, on a fixed, versioned task set published with each release and held out from training (refreshed yearly).
- scaling: FALLS in competence c (The premise behind the FALLS labels of the elicitation practices: the gain from phrasing and per-model adaptation shrinks as c rises.)

**pr13**. The consequences one effect carries rise with capability: a more capable agent does more inside one program run or one request.
- falsifier: A direct measure of consequences per effect (files changed, bytes sent, processes and network requests per program run or request), on a fixed task set, does not rise across model generations whose competence rose by pr01's measure, 2026-2028.
- scaling: LINEAR in competence c (Consequences per effect grow with c; under a stall they are flat.)

**pr14**. A bounded incident costs the principal fewer decisions than the same incident unbounded (rho < 1 per class), and the decisions the guarantees cause by themselves (questions, approvals, refusals later granted, parks) plus those needed to set their terms stay below those they remove: h + k < (1 - rho) S_G. Decisions required by a rule outside the harness and declared in the contract are not in h; they count in D0 and D1 alike.
- falsifier: Measured decisions per bounded incident, or the decisions guarantees cause (excluding those required by declared outside rules), exceed the decisions removed, for a class, over a year of production runs.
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

**pr15**. Escapes from the listed confinement and isolation mechanisms are patched once known. A run counts as unconfined if its mechanism version had a known escape when its report was issued; the report states its date and the mechanism versions (th19), and an escape disclosed later is appended to the record as a witnessed fact flagging the affected reports, without changing their label. The observed escape rate per mechanism and version is a measured property, published with method and date.
- falsifier: A listed mechanism has a known escape that stays unpatched for more than 90 days.
- scaling: CONSTANT in nothing that grows with competence (A claim about patching practice and report dating; more capable agents may find more escapes, which the measured rate reports.)

## Theorems (each with its derivation)

**th02**. Corollary: the harness guarantees statements about its own decisions and record, and bounds on consequences only where a trusted-base component enforces them from its decisions (de20). Whether a result meets the intent, and what a program did inside its bounds, are at best measured properties.
- from def08, def03, ax06
- derivation: A consequence depends on components the harness does not decide (programs, outside services, people), which model outputs can steer; a statement about it holds for every model output only when a trusted component enforces a bound from the harness's decision (def08).
- scaling: CONSTANT (A boundary)

**th03**. Limits stay rational when inference is cheap and models are honest. A spend or time limit is the metered spend and time the principal puts at risk if the goal, a check or the model is wrong; it is not a forecast of cost, and it bounds neither damage (th08) nor costs the harness does not meter. So the amount at risk is fixed before the run: each spend and time dimension is set, or declared unlimited, on the principal channel.
- from ax01, pr02a, pr02b, pr05, pr06, pr09, def15, def19
- derivation: 1. Honesty does not bound loss: an honest agent pursuing a wrong or underspecified goal spends in good faith (pr06). 2. Loss before a stop is spend rate times time to stop, and an unattended run commits spend nobody observes (pr02a). 3. A stop counts only on the principal channel (def19), and the principal's own hours do not grow (pr05). A delegate acts only within bounds fixed in advance (def19). A watcher agent's notice is an assertion that shares the goal's error (pr06). 4. Total spend does not fall with unit price (pr02b), so cheap inference does not shrink exposure. 5. Shared resources (pr09) are divided only if each run has a share. 6. The principal answers for the run (ax01) and cannot stop losses as they accrue (2, 3). So the amount at risk is fixed before the run, set or declared unlimited (def15), and only a declared-unlimited dimension is unbounded. Cheap inference and honest models change none of 1-5.
- scaling: LINEAR in overspend incidents per accepted contract (S_G in th12) (Moves overspend incidents into S_G. They would rise per contract only if the money rate rose, and no premise gives that: pr02c mixes money with effects, pr02b is about total spend, and prices may fall faster than tokens per hour rise. LINEAR if overspend incidents per contract do not fall.)

**th04**. Within th19's scope and relative to the trusted base, the harness promises that the report is sound, not that the result is right: every witnessed fact is true of its record, the label never exceeds the evidence, and assertions are marked as such.
- from ax03, th02, pr03a, pr06, th19
- derivation: 1. Whether the result meets the intent is a world fact (th02). Checks cover it only in part (pr06), and agents can game them (pr03a). 2. What holds for every model output is the relation between the report and the record. 3. ax03 then requires the label to follow the evidence alone, within th19's scope.
- scaling: LINEAR in acceptance attention a1 versus a0 (th12) as scope per contract grows (pr18) (A sound report lowers a1 below a0. M would rise only if a0 - a1 grew faster than D1; but the references to follow grow with scope, and no premise gives that rate. So LINEAR.)

**th05**. Within th19's scope: (1) a check's definition, its invocation and the record of its verdict are out of the worker's reach; the worker cannot set, change or skip them. (2) A check is hermetic. It runs on a copy of the judged work state and reads only that copy, its digest-identified environment and inputs the contract lists and protects like the check. Its writes never reach a later work state or anything the worker reads, and its network is denied unless the contract grants it. A check that cannot run this way is marked in the summary as reading unprotected inputs, and its dependence on them is measured. (3) The worker is never sent a held-out check's content, and each judging returns only confirmed or not. k returns reveal at most k bits plus their duration and spend; those are hidden only where the check is charged to a reserve the worker cannot read and its return is released at a fixed time. So the principal bounds the returns, cumulatively per check digest and account. Where worker code that a held-out check runs can read the check's own files, its non-disclosure is measured. (4) A judge is sent only the principal's words and evidence the harness observed, never the worker's transcript or final message. That it sees nothing more depends on its provider declaring no state across requests; a judge without that declaration is recorded as context isolation undeclared. (5) That a judge or command returned v is witnessed; the strength of the verdict is measured, since the evidence or the code producing the exit code may be worker-written. The harness claims these structural facts, never uncorrelated errors.
- from ax02, pr03a, pr04, pr06, pr17, def05, def08, def09, def14, th19, ax08
- derivation: 1. A check the worker can influence is an assertion of the worker (pr04), and the worker has a reason to game it (pr03a). The checks belong to the principal (ax02), which gives (1). 2. Inputs a check reads outside the snapshot are not part of the work state (def05). If the worker can write them, or a check's writes persist, the worker sets the verdict or reads the check through them, and step 1 applies; this gives (2). 3. A one-bit value carries at most one bit; duration and spend are further values the worker can observe unless hidden. So k returns carry at most k bits plus those, the leak is bounded only by bounding k, and a check reused across runs adds its returns up, which gives (3). 4. A judge that reads the worker's transcript can be steered by it (pr17). The harness decides only what it sends (def08), so what a provider adds is assumed relative to the provider's declaration (def14), which gives (4). 5. The fact 'M returned v' is witnessed (def09); what v means rests on worker-authored evidence or code and on checks that cover intent only in part (pr06), which gives (5).
- scaling: LINEAR in reach-gaming incidents per accepted contract (S_G) as competence c rises (Moves reach gaming into S_G. pr03b covers all gaming together, and reach attempts may fall as workers shift to content gaming, so no premise gives a rising reach class. LINEAR if reach gaming per contract does not fall, less if it does. The strength of judge and command checks is measured and may FALL as the worker outpaces the judge.)

**th06**. At every capability level, every demand the harness initiates on the principal (a question, an approval, a notice) is bounded by the principal in advance, in count and in the size of what each shows, and so is the report's summary; the full detail stays in the record, reachable by reference. Where output per contract grows, through capability (pr01) or through falling prices (pr02b), attention becomes the binding resource.
- from ax01, ax06, pr17, pr05, pr01, pr02b, ax08
- derivation: 1. Agents' outputs may be wrong or steered (pr17) and need not cooperate (ax06), so at any capability level they may raise demands without bound, or pack the same reading into fewer, larger demands. 2. The principal's hours are bounded (pr05), and the principal answers for the run (ax01). Demands unbounded in count or in size let agents buy approval by fatigue, so bounding both in advance is necessary (ax08). Steps 1-2 use no trend in capability. 3. The detail in the record is not a demand: it is read only when the principal chooses. 4. If pr01 holds, or if total spend does not fall as unit prices fall (pr02b) so that output per contract grows at flat capability, output grows while attention does not (pr05), so attention becomes binding.
- scaling: LINEAR in h (demands the harness initiates) as output per contract grows, through competence c (pr18) or price (pr02b) (Keeps h from growing with output, so M is not lowered as work grows. Bounding h is not def20's SUPERLINEAR route (bounding an incident class). Under a capability stall with falling prices, the fatigue bound keeps its value.)

**th07**. Grants are bounded, trace to the principal through the principal channel, only narrow when passed to a child, and are revocable. Once a stop or revocation is recorded by the run's owning core, that core allows no new effect in the subtree, and no agent can delay it. The code that carries out decisions checks the stop again at launch. An effect whose launch began under a superseded owner launches, if at all, within that owner's lease (th10), and the report says so. At a stop or the run's end, the harness ends every process the run started that it can track and lists the rest as open. Until programs are confined (de20), a grant bounds and a stop ends the effects, not the consequences of programs already started, and the summary says so.
- from ax01, ax02, ax06, pr02c, pr13, th19, th10, def04, def14, def19, ax08
- derivation: 1. The principal answers for every effect (ax01) and alone grants (ax02), through the principal channel (def19). An agent able to widen its own authority would void both. 2. Damage per unit of authority rises with the effect rate (pr02c) and with consequences per effect (pr13). 3. A stop the agent could delay holds only for cooperative models, which ax06 excludes. 4. Deciding and carrying out are separate parts (def04), so a stop can be recorded between a decision and its launch. The carrying-out code is trusted (def14) to re-check at launch, and a superseded owner is bounded only by its lease (th10). 5. Processes the run started were launched by the harness's own decisions, so ending them is within its decisions; what they did is a consequence (th19).
- scaling: LINEAR in out-of-grant incidents per accepted contract (S_G) (Within th19's scope, moves out-of-grant effects into S_G. Consequences per effect rise (pr13), but out-of-grant attempts per chance may fall faster than chances grow, and no premise splits pr16 by class. So a rising class is not established: LINEAR.)

**th08**. Irreversible effects need their own bound. An effect is irreversible when it may have a consequence no later effect can undo. A spend limit bounds metered cost, not damage, and a check cannot repair an effect made before the final work state. An effect that reaches outside a harness-held snapshot is classified irreversible unless the tool's contract, recorded in the run's contract, declares that operation read-only and without state change at the target. That exemption concerns the target's state only; what the request carries is a send, bounded by sensitivity marks (de12). Irreversible effects draw on an allowance the principal sets per class, per run and per account (th20). It is a count and, for effects that move money, a cumulative value cap in currency, against which each effect reserves its declared worst-case value before launch; an acknowledgement never replenishes it. An effect that starts a resource billed over time is admitted only if its tool contract declares a maximum lifetime cost, or a rate and a teardown. It reserves that maximum, or the rate times the time to the deadline plus a grace the contract fixes. At a stop or the run's end, the harness runs the teardown or lists the resource as open with its rate. Until programs are confined, a program run that can write outside the snapshot or reach the network is an unconfined program run. It draws on the allowance unless the principal grants unconfined program runs explicitly; even then it is counted in its own class, and the summary states that the irreversible count is a lower bound.
- from pr07, th03, pr03a, ax01, ax03, def03, ax06, th19, th20, ax08, ax09
- derivation: 1. Spend limits bound metered spend (th03), and a cheap effect can have a consequence no later effect undoes (pr07, def03). 2. Checks judge the final work state, so an irreversible effect before it stays whatever the verdict; a gaming agent can reach a check through irreversible steps (pr03a); and the principal answers for those steps (ax01). 3. Only the harness's own classification holds for every model output (ax06), so the class comes from the effect's kind and target. 4. A cap read per effect is defeated by splitting, and a cap shared by many runs is exceeded without one ledger (th20). So the cap is cumulative, and the value is reserved before launch, as limits are. 5. A resource billed over time has a cost that is a consequence of its launch (def03). The cap binds only if the value reserved covers the whole liability, which needs a declared maximum, or a rate and a teardown. 6. An unconfined program run's consequences are outside the harness's view (th19), so a count that omitted them would claim more than the harness knows (ax03). 7. A send from a read-only operation carries data (ax09).
- scaling: LINEAR in irreversible effects per accepted contract (S_G) (Moves irreversible effects into S_G. No premise says irreversible effects per contract do not fall: a capable agent may rehearse in a snapshot and deploy once. So LINEAR.)
- status: no spec

**th09**. Every effect is recorded, with its author, cause and the decision that allowed it, before it happens. Every input a core decision reads is recorded before the decision, and decisions are deterministic in those inputs, so replaying the record reproduces them. The record shows any change made after an anchor held outside the reach of the run's agents and programs. A redaction is a decision on the principal channel, recorded with its author, time and reason; it keeps the entry's existence, kind and author. The summary counts redacted entries by kind and marks any verdict whose evidence was redacted. The record's readers are the harness itself (reports, resumption, replay) and audits by people or agents.
- from ax01, ax03, ax06, def11, def19, th02, th19, ax08
- derivation: 1. A principal absent during the run (def11) answers for it afterwards (ax01) only through a record of it. 2. A record written after the effect can miss it on a crash, and a record the agents can write is an assertion (ax06, th19). 3. Replay reproduces a decision only if every input it read is recorded and the decision is deterministic in them. It shows that the decisions followed the rules on the recorded inputs, not that the inputs were true (th02). 4. A redaction changes the record; if hidden or unattributed, the report would claim more than the harness knows (ax03). Only the principal channel decides it (def19).
- scaling: LINEAR in rho for every class and a1 (th12) as unattended process-hours per contract change (Lowers rho, since an incident with a record takes fewer decisions to settle, and lowers a1. More rests on the record when unattended hours per contract grow (pr01, pr05); if process-hours per contract fall with faster agents, less does. LINEAR.)

**th10**. Run state survives a crash of a process or machine whose storage keeps acknowledged writes. At most one core instance owns a run's record at a time, under a lease measured on the owner's monotonic clock. A launch is conditional on an acknowledged write of its start by the current owner and on that owner's unexpired lease, and a new owner takes over only after the previous lease has lapsed. A recorded effect is launched at most once when the outside system cannot be asked whether it happened. It is reported done only when it ran, and one whose outcome is unknown is reported interrupted, never repeated blindly; a resend is safe only under a key the outside system honours. An agent that requests the same action again creates a new effect, decided afresh under grants, limits and the irreversible allowance.
- from pr08, th04, ax07, def14, th19, ax08
- derivation: 1. Long runs meet crashes (pr08). 2. A crash between a launch and its record would let the harness launch again, which ax07 forbids, or report done an effect that did not happen, which th04 forbids. So a launch is conditional on an acknowledged write of its start. 3. Two owners of one record could each launch, so ownership is fenced by storage (def14). 4. Fencing acts at the write and not at the later launch, so a paused former owner could launch after a takeover. A lease on the trusted monotonic clock (def14), waited out by the new owner, bounds that interval. 5. All of this holds within th19's scope.
- scaling: LINEAR in crash incidents per accepted contract (S_G), a function of process-hours per contract (Moves crash loss into S_G. Crashes arrive per process-hour (pr08). Scope grows (pr18), but process-hours per contract may fall with faster agents, and no premise says they do not. LINEAR if they do not fall, less if they do.)

**th11**. Composition, rule by rule. Spend limits are carved: a child's allotment comes out of its parent's, and what it leaves unspent returns to the parent in the step the child ends or is stopped, so the tree's reserved total never exceeds the root's. Every counted allowance (irreversible count and value cap per class, attention demands, notices, held-out returns, unobserved commitment) is one per-run quantity, carved the same way. The tree has one deadline D, and each agent's work ends by D minus the final-answer reserves of it and its ancestors. Grants narrow when passed: what a parent passes to a child is a subset of what it holds. Sensitivity marks join at agent granularity: once an agent has read data marked L, everything it emits carries at least L, across agents and the stores the harness mediates; covert channels are outside this guarantee and measured. Every effect has exactly one journal entry under a tree-unique id, written by the run's single owning core, and every agent's record is anchored in its parent's. A child's checks never replace the root's contract.
- from def06, ax02, ax04, ax09, th07, th09, th10, ax06, th19
- derivation: 1. A child's terms lie inside its parent's (ax02), and no effect may exceed what remains of a limit (ax04(1)). So every additive quantity, spend or counted allowance, stays within the root's only if it is carved. 2. The deadline is a wall-clock instant of the run (def06), and each final answer is reserved in time before it (ax04(1)), so each agent's work ends earlier by the reserves above it. 3. Grants are sets, and a subset at every spawn keeps the tree within the root's grants (th07). 4. Marks are not conserved, and joining them at every explicit flow keeps a mark from being dropped (ax09). 5. At-most-once and attribution hold across agents only if every effect has one entry and one owner (th10, th09), for every model output (ax06), within th19's scope. 6. ax02 keeps the principal's checks in force.
- scaling: LINEAR in cross-agent incidents per accepted contract (S_G) (Keeps cross-agent overspend, overreach and contention in S_G. Agents per contract rise (pr09, pr18), but incidents per chance may fall, and no premise for each class exists. LINEAR.)

**th12**. Guarantees multiply delegated work. For the same accepted contract (the same work W), the work a principal can delegate per decision is M = D0/D1 times larger with them; a change of scope that the guarantees prompt is outside M. M > 1 exactly when h + k + a1 < (1 - rho) S_G + a0. Decisions by delegates (def19) count in every term and are recorded apart from the principal's. M rises with competence when the bracket of the derivation is positive: falling competence failures and growing bounded failures must outweigh growing unbounded failures and any growth in h, k, rho and a1. No premise gives that trend; it is measured. Held-out checks, and law checks where proofs are practical, move into the bounded class only the share of content gaming they refute, and that share is measured. M rises as a1 falls; it rises as attention common to both arms falls only when M > 1.
- from pr18, pr16, pr14, pr10, pr03b, th05, th14, def16, def19
- derivation: 1. Unit: one accepted contract with work W fixed in both arms. Each term is the expected number of decisions per contract, by the principal or a delegate (def19). 2. D0 = q + a0 + S_G + S_N and D1 = q + a1 + h + k + rho S_G + S_N. Here q is competence failures per accepted contract, non-increasing in c because principals widen scope only so far that it does not rise (pr18); a0, a1 > 0 are the attention to accept without and with the guarantees (pr10); S_G and S_N are structural failures bounded and unbounded, taken as non-decreasing (pr16, pr03b), for overreach and overspend only under pr16's per-chance clause; rho is in [0,1); h is decisions the guarantees cause and k decisions to set their terms. 3. M = (W/D1)/(W/D0) = D0/D1. 4. M > 1 iff D0 > D1 iff h + k + a1 < (1-rho) S_G + a0; with a1 <= a0, pr14 suffices. 5. dM/dc has the sign of D1 D0' - D0 D1', which is the condition stated; its terms' trends are not given by any premise. 6. A check that refutes a share d of content gaming moves d S_N into S_G; d is measured (def16, th05, th14). 7. dM/da1 = -D0/D1^2 < 0. For a = a0 = a1, dM/da = (D1 - D0)/D1^2, which is negative iff M > 1.
- skeleton: D0 = q + a + S_G + S_N; D1 = q + a + h + k + rho S_G + S_N; M = D0/D1. Lemma: M > 1 iff h + k < (1-rho) S_G. dM/dc > 0 iff (D0-D1)(-q'-a'-S_N') + (D1-rho D0) S_G' > D0 (h' + k' + rho' S_G). dM/da < 0.
- scaling: CONSTANT in competence c via the bracket of the derivation (A model of the bet: it states when the guarantees gain value and bounds nothing itself. Whether the bracket is positive is measured (de27); any SUPERLINEAR label resting on it is conditional on pr18 for q and, for overreach and overspend, on pr16's per-chance clause.)

**th13**. No guarantee depends on guidance: guidance acts only through the model's input, so its effect does not hold for every model output (def08).
- from def12, def08, ax06
- derivation: def12 and def08 directly.
- scaling: CONSTANT (Structural.)

**th14**. A law check is confirmed for every input in its stated scope, unlike a sample test. It can still be gamed through its statement, the definitions the statement uses, the axioms the proof uses, or the binding between the proven program and the program delivered. So the harness admits a law check only with its closure (statement, definitions, allowed axioms, and the binding of the proven term to the deliverable) fixed in the contract and out of the worker's reach. What remains is the gap between the statement and the intent, which only a good law narrows, and the toolchain in the trusted base.
- from pr11a, pr06, def16, def14, ax02
- derivation: 1. A checked proof covers every input in its scope (pr11a). 2. A worker able to change the closure can make any law vacuous, so the closure is a term of the contract (ax02). 3. The statement's distance from the intent lies outside every proof (pr06), and a good law narrows it (def16). 4. The proof checker and translation are trusted (def14).
- scaling: SUPERLINEAR in a0 - a1 and the share d of content gaming moved into S_G, as scope per contract grows (pr18) (Conditional on pr11b and pr11c. Accepting a law costs less per unit of governed work than reading the code (pr11c), so a0 - a1 grows with scope where proofs are practical (pr11b), while d S_N moves into S_G. Otherwise CONSTANT.)

**th15**. When the goal is wrong or underspecified, the harness owes: enforcement of every bound the principal set (metered spend and time in every dimension not declared unlimited, th03; effects by grants, th07; irreversible effects by the allowance, th08; consequences where confined, de20); visibility (no checks gives unverified; the summary lists the principal's checks and counts the assumptions and objections agents declared, with references); a way for an agent to object, recorded verbatim with its author at the moment it is made; and no acceptance of a different goal as the original.
- from pr06, th02, th03, th07, th08, th04, ax02, def15, ax08
- derivation: A wrong goal cannot be detected in general from inside the run (th02). Limits bound what it costs (th03); the report must not over-claim (th04); only the principal amends the contract (ax02), so an agent that sees the goal is wrong objects rather than substituting another.
- scaling: LINEAR (More capable agents reach further on a wrong goal before anyone notices.)

**th16**. The guarantees live in the core, and every interface reaches agents only through it; a guarantee implemented in one interface does not bind another.
- from ax06, def04, ax08
- derivation: An interface that bypasses the core can cause effects the core did not decide, so a guarantee about the core's decisions would not cover them.
- scaling: CONSTANT (Structural.)

**th17**. A breach of a guarantee is a defect of the core or of the trusted base. With the trusted base intact, replaying the record against its anchor (th09) detects any alteration of the record. Where the core is proven against its laws, replay also detects any recorded decision the proven core would not give. It does not detect carrying-out code that acted otherwise than the recorded decision, nor a defect before the anchor; those are found by tests and by comparing the record with outside evidence. The principal answers for the adequacy of the contract. The summary names each of the principal's checks with its kind and author, and states that 'verified' confirms only those checks.
- from ax01, ax02, th02, th04, th09, def14
- derivation: 1. Replay recomputes decisions from recorded inputs and compares the record with its anchor (th09). So it detects alteration, and a wrong decision only against a core proven correct. 2. The carrying-out code is trusted, not replayed (def14). 3. The harness decides only its own decisions (th02), so it cannot answer for whether the contract captures the intent; the principal set the contract (ax02) and answers for the run (ax01). 4. The report must not over-claim (th04), so it states the limit of what a label confirms.
- scaling: CONSTANT in nothing that grows with competence (A division of accountability; it moves no th12 term.)

**th18**. Repeated judging. If attempts are independent, each right attempt passes, and a wrong one passes with probability e per judging, then a confirmation after n judgings is exactly as strong as a first one: P(wrong | delivered) = (1-p)e/(p+(1-p)e) for every n. The chance of delivering a wrong result, that value times 1-((1-p)(1-e))^n, grows with n only as the chance of delivering anything grows. If attempts adapt to returned verdicts or evidence, e may rise across attempts, and a late confirmation is then weaker; the harness cannot confirm independence. So the summary states, for each check, how many times the harness judged it and the count of each verdict. For a check the worker can see and run itself, that count is a lower bound on selection (the worker's own runs are in the record). The contract may bound the judgings of any check.
- from th04, ax03, pr04, th05, th09, def09
- derivation: 1. Attempt i is right with probability p. Delivery stops at the first confirmed attempt, and a right attempt is confirmed. Per attempt, P(confirmed and wrong) = (1-p)e and P(confirmed) = p+(1-p)e, so P(wrong | delivered) = (1-p)e/(p+(1-p)e), independent of n. 2. P(no confirmation in n attempts) = ((1-p)(1-e))^n, so P(wrong delivered) = (1-p)e/(p+(1-p)e) x [1-((1-p)(1-e))^n]. This grows with n in proportion to P(delivered). 3. If e_i rises with i, the posterior for a confirmation at attempt i rises with i, so a late confirmation is weaker. 4. From outputs alone the harness cannot confirm that attempts did not adapt (pr04); returns give the worker verdicts (th05); and a visible check can be run by the worker as an ordinary program, which the record holds (th09). 5. So the harness's own count is a witnessed fact (def09) that bounds selection only from below, and the report must say so (th04, ax03).
- scaling: CONSTANT in competence c; separately, attempts per run as price per attempt falls (A disclosure rule, CONSTANT in c: attempts per task may fall as p rises (pc03). Its value rises with attempts per run as the price per attempt falls (pr02b), a price driver, not c.)

**th19**. Scope of every guarantee: it holds against agents acting through effects. It holds against the programs they run, and the worker-authored code the harness executes for checks, only where the harness's state is isolated (de21) and those programs are confined (de20) by a listed mechanism (pr15). This is so at every capability level. A model request whose provider contract declares execution on the provider's side (tools, code, retrieval, agents) counts as an unconfined program run that sends at the most sensitive mark of its input. The summary states, as witnessed facts, which mechanism and version each program ran under, which model requests were unconfined, and whether a breach was detected.
- from def03, def08, def14, ax06, ax03, pr15, pr17
- derivation: 1. A program an agent runs acts outside the harness's decisions (def03). 2. If it can reach the harness's state, it can alter a check, a verdict, the ledger or the record, so a guarantee about them fails for some model output (def08, ax06). 3. Even an honest model can be steered by what it reads (pr17), so step 2 applies at every capability level. 4. Execution on the provider's side acts outside the harness's decisions just as a program does (def03), beyond any listed confinement (def14, pr15). 5. Stating the scope per run and per request follows from ax03.
- scaling: CONSTANT in nothing that grows with competence (A boundary, as th02. The value of confinement and isolation is carried by de20 and de21.)

**th20**. Every limit above a run (an account's spend, a renewable limit, an account's attention allowance, irreversible allowance and bound on unobserved commitment) has one ledger with one fenced owner. A reservation against it is an acknowledged write of that ledger, so the total many runs reserve together never exceeds it; metered spend exceeds it only by overruns, recorded where a provider reports more than its declared maximum, relative to providers' declared maxima and usage reports (def14). Each reservation is a lease: a run spends against it only while the lease is unexpired, and it lapses within a stated bound if the run's owner is lost.
- from ax04, th10, def14, def06, pr09, ax08
- derivation: 1. Two owners of one shared ledger could each grant the last unit, as two owners of a record could each launch (th10). 2. Fencing (def14) and reservation before spending (ax04(1)) close this for the reserved total of every limit above runs (def06), including the per-account allowances. 3. Metered spend rests on the provider's usage report (def14); a report above the declared maximum lies outside what a reservation bounds, so it can only be recorded as an overrun. 4. A reservation held by a lost owner would starve the other runs that share it (pr09). A lease measured on the trusted clock (def14) releases it, and spending only under an unexpired lease keeps the ledger's bound.
- scaling: LINEAR in runs per account (pr09) (Runs per account grow with capability (pr09); contention incidents per contract are not shown to rise. LINEAR.)
- spec note: gap: B4 shares one account within a session tree only

**th21**. Liveness: every wait of a run has an exit, a stalled agent is ended or parked within a bound, and a run that can no longer advance its objective ends or parks with its cause visible. Every park ends within a bound, except a park awaiting the principal in a run whose time is declared unlimited: its exits are the principal's answer or stop, and the run says so when it parks.
- from ax01, ax04, ax08, pr02a, pr09, def11, def15
- derivation: 1. In an unattended run nobody observes a stall (pr02a, def11). 2. A stall consumes the deadline and holds reservations and slots shared with others (pr09) without advancing ax04(3). 3. The principal answers for the run (ax01), so a stall must end or show its cause (ax08). 4. A declared-unlimited time (def15) removes the deadline as a bound, so a park that awaits the principal has only the principal's exits, and stating this keeps it from being silent.
- scaling: LINEAR in stall incidents per accepted contract (S_G), a function of unattended process-hours (Moves stalls into S_G. Stalls per contract grow with unattended process-hours and agents, which may fall with faster agents, and no premise says they do not. LINEAR.)
- spec: D4, OR9, OR10, L4

**th23**. Where the placement has a supervisor outside the run's owning core (the daemon placement; the supervisor joins the trusted base), the loss of that core, or of the owner of a shared ledger (th20), whether dead, hung or cut off, is detected within a stated bound by the supervisor. The supervisor takes ownership by a fenced write once the old owner's lease has lapsed (th10), then ends or parks the dependent runs with their cause visible, notifying once per cause and account. In the in-process placement no such supervisor is assumed; there an owner's loss releases its account reservations when their leases lapse (th20).
- from pr08, th10, th20, th21, def14, ax08
- derivation: 1. th21's exits are carried out by an owner (th10, th20), and an owner that is dead or hung carries out none, so detection must sit outside it (pr08, ax08). 2. A detector that acted without ownership could act alongside a cut-off owner that is still alive; a fenced write after the lease lapses excludes this (def14, th10). 3. Where no outside component exists, nothing detects the loss, and only lease expiry (th20) bounds the holds.
- scaling: LINEAR in owner-loss incidents per accepted contract (S_G), a function of process-hours (Same class and argument as th10: failures arrive per process-hour (pr08), and process-hours per contract may fall. LINEAR.)
- spec note: partial: the daemon supervisor restarts workers (reliability rules); no requirement bounds detection
- status: partial

## Design consequences (what Eukhe does; spec links and status)

**de01**. Spend limits for a run and everything it starts, reserved at their worst case before spending (computed from the model's output cap and the highest declared price); the spend the harness meters never exceeds the limit, except where a provider reports more than its declared maximum: that is recorded as an overrun, shown in the summary as a deviation of the trusted base, and repaid from the remaining limit of the same dimension of the same run, then from the account above it, with the repayment shown in the summary; a final answer stays possible at exhaustion of spend and is reserved in time before the deadline; an effect is admitted only if its provider's or tool's contract declares its worst case of metered spend in each set dimension (one without is refused while that dimension is set), and one that ends without a usage report is charged its reserved worst case; a resource billed over time is admitted only as th08 states, and the summary lists those still live with their rate; the deadline holds for the tree; at exhaustion the run ends with a report.
- from th03, th08, th11, th20
- scaling: LINEAR in overspend incidents per accepted contract (S_G in th12) (Moves overspend into S_G. No premise gives a rising money rate per contract: pr02c mixes money with effects, pr02b is about total spend, and prices may fall faster than tokens per hour rise. LINEAR, as th03.)
- spec: B1, B2, B3, B4, B5, B6, B7, B8, B9, B10, B11
- status: built

**de02**. Renewable limits: a share of a subscription's quota, counted in the units the harness observes, paced across the provider's window; accounts above runs bound the total of many runs.
- from th03, pr09
- scaling: LINEAR (Quota contention grows with agents per principal (pr09).)
- spec note: gap: no requirement; B1 dimensions omit plan quota
- status: gap (B1 has no renewable dimension and no account above a session tree)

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

**de05**. A review of the run's process for gaming, recorded as a measured property with its method; the run label 'passed, process flagged (reviewer model M)' when it flags gaming. The false-accept rate of each check kind is a measured property, estimated with seeded faulty work and published with method, sample and date.
- from th04, pr03a, pr03b
- scaling: LINEAR (A measured property; its value rises with the stakes of a run but its strength may fall if the worker outpaces the reviewer.)
- spec: V14, V15
- status: planned

**de06**. Authority (pillar 'capability security'): every effect decided by one policy before it happens (complete mediation where programs are confined); no ambient authority; grants narrowed at spawn; revocation reaching the subtree; credentials never in an agent's context.
- from th07, th11
- scaling: SUPERLINEAR (Realises th07 within th19's scope (pr13); outside it, at most LINEAR.)
- spec: C1, C2, C3, C4, C5, C8, C11, C12, C14, R1, A2
- status: planned (approval gate built: A2; spawn admission built: R1)

**de07**. A stop of a subtree ends its agents within a bound and settles every in-flight effect as done, not started or interrupted. At a stop or the run's end the harness ends every process the run started that it can track and runs the declared teardown of every resource billed over time (th08). What remains open (reservations, in-flight effects, untracked processes, live handles, billed resources not torn down, with their rate) is listed as a lower bound on its cost.
- from th07, th08, th10
- scaling: LINEAR in out-of-grant and lingering-resource incidents per accepted contract (S_G) (Realises th07 and th08's teardown; effects in flight rise with c (pr02c), but no premise says these incidents per contract do not fall. LINEAR, as th07.)
- spec: OR11, OR12, L5, O4
- status: partial (loop stop built: L5; tree stop planned: OR11)

**de08**. An allowance for irreversible effects, classified by the harness from each effect's kind and target; a program run counts as undoable only inside a harness-held snapshot, and a granted unconfined run is counted in its own class (th08). A model provider is admitted only if its contract declares whether a model request changes state at the target; a request declared read-only is a send bounded by sensitivity marks (de12) and draws nothing from the allowance.
- from th08, de12
- scaling: LINEAR in irreversible effects per accepted contract (S_G), within th19's scope (Moves irreversible effects into S_G. No premise says they do not fall per contract: a capable agent may rehearse in a snapshot and deploy once. LINEAR, as th08.)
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

**de11**. Effects launched at most once with honest unknowns, through an intent journal, and durable sessions (the 'exactly-once' pillar: no blind repeat, no false 'done').
- from th10
- scaling: SUPERLINEAR (Realises th10.)
- spec: O1, O2, O3, O4, O5, O6, O7, O8, O9, D1, D2, D3, D4, D5, L7, B5, V9, H1, W21
- status: built

**de12**. Information boundaries: data carries the sensitivity mark of its source; an agent that read it carries at least that mark and so does everything it emits; marked data leaves only through a destination granted for that mark; release demands per run are counted (de27); covert channels are measured, not guaranteed.
- from ax09, th07, th11, pr14, de27
- scaling: SUPERLINEAR in data read and destinations per contract (pr18), within th19's scope (Moves leaks into S_G as data read and destinations per contract rise (pr18). Conditional on pr14 for the information class: the release demands caused by agent-granularity marks (label creep, part of h) must grow more slowly than the leaks bounded; they are measured per run (de27). If creep dominates, M falls for this class. Holds where confined (th19).)
- spec: C6, C7, C13, H7, R2, M3
- status: partial (scrubber built: H7; labels planned: C6)

**de13**. Many agents share limits without deadlock, starvation, lost or duplicated messages; priority comes from what ancestors allotted.
- from th11, pr09
- scaling: SUPERLINEAR (Moves contention into S_G; agents per contract rise with scope (pr09, pr18).)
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
- from th14, pr11b, pr11c
- scaling: SUPERLINEAR in share d of content gaming moved from S_N to S_G, and a0 - a1, as scope per contract grows (pr18) (Conditional on pr11b and pr11c: content gaming per check does not fall (pr03b), and a law check moves the share d it refutes into S_G, while a0 - a1 grows with governed work (pr11c). If either premise fails, CONSTANT.)
- spec: V1, V2
- status: partial (any command, a proof run included, can be a check; closure fixing is a gap)

**de16**. The core is embedded through an SDK, in the product's process or through a daemon, under one interface; the wire protocol, the SDK and the durable formats stay compatible across the versions in a stated window. The guarantees a version provides are listed in its release and keep holding when it interoperates with any version in the window; the report names the core version that decided each effect; a release may set a minimum version below which clients are refused or their runs labelled unconfined (pr15). The in-process placement shares the product's process, so guarantees that need isolation (de21) hold there only for what the product does not touch.
- from th16, pr19, pr15
- scaling: CONSTANT in nothing that grows with competence c (Structural: which build decided what does not depend on the model.)
- spec: W1, W2, W3, W4, W5, W6, W7, W8, W9, W10, W11, W12, W13, W14, W15, W16, W17, W18, W19, W20, W21, W22, W23
- status: planned

**de17**. Loop and autoresearch invariants: every loop is bounded, stoppable, durable, ends once and judges its condition only on fresh evidence; autoresearch keeps only measured improvements.
- from ax04, th07, th03
- scaling: CONSTANT (Invariants hold and matter at every level.)
- spec: L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, X1, X2
- status: built

**de19**. The harness's own behaviour is the same on every machine; pinned toolchain and locked packages; model outputs are recorded, not reproduced.
- from th09
- scaling: CONSTANT (Structural.)
- spec: T6
- spec note: partial: pinning has no requirement
- status: partial

**de20**. Confinement: every program an agent runs is confined by the operating system to what the agent's grants allow it to read, write and send, and every check process that runs worker-authored code to what th05(2) allows; where a program run cannot be confined it needs an explicit grant, and the report says it was unconfined. Until this is built, the guarantees cover effects only, and the report states that program runs were unconfined.
- from th07, th02, th05, pr13
- scaling: SUPERLINEAR in consequences per effect (pr13) as competence c rises (Without it, every guarantee bounds only effects, and the consequences per effect rise with capability (pr13).)
- spec: C9
- status: planned (today: no sandbox; programs run with the user's permissions)

**de21**. Isolation of the harness: the core, the record and its anchors, the contract and its checks, the budget ledger, the principal channel and credentials are out of reach of the agents and of every program they run.
- from ax06, def14, th09
- scaling: SUPERLINEAR (A more capable agent finds more ways to reach state it was not given.)
- spec: C9, C11, T4, T8, T11, V5
- status: partial (protected check files and verdict slots built: V1, V5; store protection planned: C11, T11)

**de22**. Verification is paid from the run's limits and reserved ahead: check caps above the run's limits make the run end at once under de28's floor rule, and the spend caps of one judging of every check are held back like the final answer's reserve. Check time is reserved before the deadline: work stops early enough for the checks to run; a check the deadline cuts is undecided and the run ends unverified.
- from ax04, th03, th04, de01, de03
- scaling: LINEAR (Checks grow with the work they judge.)
- spec: B6
- status: gap (B6 reserves only the final answer)

**de23**. Every park records its cause. A cause presumed to clear without the principal (outage, provider quota, renewable refill, an answer owed by another agent) parks the run and resumes it when it clears; a cause that needs the principal (expired credential, an answer the principal owes, a retired pinned model) parks it and notifies on the principal channel, coalesced per cause and account and counted against a notice bound in the contract. A parked run keeps its final-answer and check reserves and the reservations of in-flight effects, and releases its other holds; its deadline keeps running, and every park ends no later than the deadline minus the time reserves of the final answer and one judging of every check, except a park awaiting the principal in a run whose time is declared unlimited, which ends only on the principal's answer or stop and says so when it parks (th21). A judging point reached before a park is recorded; a check left undecided because its infrastructure was unavailable is reported with that cause. Exhaustion of a non-renewable limit or the deadline ends the run with a report; added budget resumes it (B6). No run ends silently, and no block is reported as a failure of the work.
- from pr08, pr09, th04, th06, th10, th21, de22
- scaling: LINEAR in run length and agents per run (pr08, pr09) (Longer unattended runs meet more blocks.)
- spec: D4, OR10, OR12, OR14, L9, B6
- status: partial

**de24**. The overhead of the guarantees (latency per effect, spend on reservations, checks and records) is a measured property, published per release and reported in each run's totals.
- from ax04, ax05
- scaling: CONSTANT (Matters at every capability level.)
- spec note: gap: no requirement
- status: gap

**de25**. Bounded unobserved commitment: the spend and irreversible effects committed since the last summary the principal acknowledged on the principal channel stay within a bound the principal sets as a share of the run's limits and irreversible allowance, and within a bound per account held on the account's ledger (th20). At a bound the affected runs park until acknowledged, one acknowledgement covering every run parked on the same account bound; so parks per contract are at most the inverse of the run's share.
- from th06, th08, th03, th20
- scaling: CONSTANT in parks per contract (h in th12) against competence c, spend rate (pr02c) and scope (pr18) (Both bounds are shares, so parks per contract are fixed by the share, not by spend rate or scope; the account bound adds one acknowledgement per bound, not per run. Parks are measured (de27).)
- spec note: gap: no requirement
- status: gap

**de27**. Every decision on the principal channel is recorded with its trigger (a bounded incident, a harness question, a park, a term set at acceptance, an approval required by a rule outside the harness and declared in the contract, an unbounded failure found later), so the terms of th12 and the premise pr14 are measured per account and published with method and date; outside-rule approvals count in D0 and D1 alike, not in h.
- from th12, pr14, de10
- scaling: CONSTANT in nothing that grows with competence c (The measure of the bet; needed at every level.)
- spec note: gap: no requirement
- status: gap

**de28**. Contract acceptance: every spend and time dimension of the run and of the account above it, and the attention allowance, has a value and names its setter: set on the principal channel, declared unlimited there, or copied by the core from an adopted standing profile (def15). No dimension is unlimited by omission, and no message is refused or questioned for a missing limit. Each check records the person who accepted it and its purpose, or that the goal stands in for it (def07). A limit below the floor (one minimal request, the final-answer reserve and one judging of every check) is accepted and the run ends at once, spending nothing, with a report that states the arithmetic. No model output and no agent text enters the computation of a limit. Every reservation is also an acknowledged write of the account above the run (th20): the account bounds the reserved total of all runs together, and metered spend exceeds it only by overruns recorded as in de01, relative to the providers' declared maxima and usage reports (def14). Grants and effect allowances default to none; a stop by the principal always remains.
- from def15, def07, th03, ax01, ax02, th06, th20, de22, de01, def14
- scaling: CONSTANT in attention per request, independent of competence c (A per-run default saves a fixed amount of attention per request whatever the model can do; the part that grows (never unbounded at zero attention) is carried by th20.)
- spec: B1
- status: gap (B1: a dimension without a limit is unlimited)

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

**pc03**. Retries inside the budget. If attempts succeed with probability p each, independently in the statistical sense, and the checks confirm no wrong result for this task, then some check-confirmed attempt occurs within n attempts with probability 1-(1-p)^n. Neither condition holds in general; a verified run label confirms the checks, not the intent (th04).
- from de01, de03
- scaling: FALLS (For a task of fixed difficulty p rises, so the marginal value of a retry falls; the number of attempts per run may still rise as attempts get cheaper (th18).)
- spec: V7, L4

**pc04**. Smaller checked steps for weaker models, larger for stronger ones; the guarantees stay the same.
- from th13
- scaling: FALLS (pr12)
- spec note: practice; no requirement

**pc05**. Elicitation (prompt wording, argument repair, provider quirks, step sizing per model) is kept while it measurably helps; its benefit falls as capability rises (pr12). Context (project rules, tool contracts, remaining budget) carries information no model has otherwise and keeps its value.
- from pr12, def18, th13
- scaling: FALLS (pr12 for elicitation; context is CONSTANT.)

**pc06**. Repeating a prompt toward a condition (loops) is a way to drive a model; its value per iteration falls as models finish in fewer attempts.
- from pc03, def18
- scaling: FALLS (Same as pc03.)
- spec: L1, L2, L3

