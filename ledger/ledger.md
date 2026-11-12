# Eukhe philosophy ledger, version 6

Generated from `ledger.yaml`. Ids: def (definition), ax (axiom), pr (premise), th (theorem), de (design consequence), pc (practice).

Aim: The harness gets more valuable as models get more capable, ideally more than proportionally: each guarantee lets more work be delegated without a human present, and that work is multiplied by capability (th12).

## Metric curve

|round|ledger attacked|objections|lands|partly|fails|landed above low|landed high|ambiguous terms (2 audits)|unsupported|designs without spec|pillars without statement|
|---|---|---|---|---|---|---|---|---|---|---|---|
|1|v0|80|55|25|0|80|59|[17, 17]|9|6|4|
|2|v1|88|31|51|6|81|31|[17, 7]|0|5|2|
|3|v2|80|31|49|0|80|31|[13, 18]|0|6|2|
|4|v3|80|42|38|0|80|36|[15, 17]|0|7|2|
|5|v4|80|33|47|0|80|25|[13, 14]|0|8|2|
|6|v5|80|31|49|0|80|25|[17, 19]|0|11|2|
|after 6|v6|-|-|-|-|-|-|-|0|11|2|

## Definitions

**def01**. Principal: the person, or the organisation acting through persons, on whose behalf a run acts and who answers for it; each term of a contract names the person who set it.

**def02**. Agent: a process that acts on a producer's outputs (a model, a search procedure, or both) and submits actions to the harness. Run: the tree of agents started from one request of a principal, with everything they start.

**def03**. Action: anything an agent's process does directly (a request it submits, or a change it makes outside its own memory). Effect: an action submitted to the core and decided by it (a program run, a file write, a message, a network request, a model request, a payment, starting an agent). Consequence: what follows from an effect outside the core's decisions, including what a program does after it starts. Mediation is complete when every action of an agent is an effect.

**def04**. Harness: the software between a principal and the agents of a run. Core: the part of the harness that decides effects; the rest gathers facts and carries out decisions.

**def05**. Goal: the principal's statement of the work wanted. Work state: a snapshot, taken by the harness, of the files in the contract's scope, identified by a content digest; inputs a check reads outside the snapshot are not part of it. Judging point: a moment the harness snapshots a work state and submits it to the checks: when the root agent claims done, or at points the contract fixes. Check: a procedure, fixed with its execution environment (harness-built and identified by digest) before it judges, with a spend and time cap, that the harness runs on a work state and that returns confirmed, refuted or undecided (undecided also when it exceeds its cap). Kinds of check, the single list used everywhere: command (sample test or property test), held-out command, judge (a model request with no access to the worker's context; its model may be the worker's, and is recorded), proof (a machine-checked proof of a law). Worker: the agent processes whose work a check judges, with their contexts.

**def06**. Limits: spend limits (money, tokens, model requests, tool calls) and a time limit (a wall-clock deadline) the principal sets on a run; a renewable limit is a share of a subscription's quota, counted in the units the harness observes and refilled on the provider's window. Budget: the limits of a run. Account: limits the principal sets above runs (per principal or organisation, per period). Grant: a permission the principal gives: which effects, on what, for how long. Provider quota: a limit a provider sets, which the principal does not control. Spend the harness incurs for a run (checks, judges, summaries) counts against the run's limits. A money limit bounds the spend the harness meters: observed units times the price table recorded in the contract; it is not the provider's invoice. A renewable limit is a cap on the units this harness's ledger counts as sent per window, the window fixed in the contract; it is a proxy for a subscription's quota, not a bound on the provider's own count, and it is not exchanged with money. Account owner: the person who sets an account's limits; may differ from a run's principal.

**def07**. Contract: the goal, checks, limits and grants of a run as the principal fixed them, with, for each check, the person who accepted it and, where the harness observed it, who drafted it (a person, or a model and run); otherwise 'drafter not observed'. A delegated term is one an agent set for a task it started (ax02); the report names its author.

**def08**. Guarantee: a statement about the harness's own decisions and record, or a bound on consequences that a listed trusted-base component enforces from such a decision (confinement), that holds for every sequence of model outputs, relative to the trusted base (def14). Measured property: a statement about consequences or model behaviour, estimated from observations and stated with method, sample, date, the population sampled (models, tasks, seeders), and whether the measured model could tell measurement from production.

**def09**. Witnessed fact: a fact the harness computed from its own record: that an effect happened under a grant, a spend, a stop, and for each check what was observed: 'command X exited with code k on work state S', 'proof P checked for law L', 'judge model M returned verdict v'. The verdict the harness derives from an exit code is witnessed; what the code means depends on the code that ran. Assertion: content authored by a model or produced by a program an agent ran.

**def10**. Report: what the principal receives when a run ends: a summary whose size the principal bounds in advance, and references into the record. The summary enumerates only items the contract fixes (the principal's checks, each with kind, author, verdict and how many times it was judged; the limits and their totals; overruns); everything agents can multiply (delegated checks, irreversible effects, objections, assumptions) appears as counts with references, and agent-written text in it is marked as assertion. It states whether isolation and confinement were in force (th19). Run label, the first case that applies: failed if a check is refuted on the final work state; unverified if the run has no check or a check is undecided; checks passed, unconfined if every check is confirmed but isolation or confinement was not in force; (planned) passed, process flagged (reviewer model M) if the process review flagged gaming; verified otherwise. The label lists the kinds of check that confirmed, with no order of strength implied; a label confirmed only by judges says so. 'Verified' confirms the contract's checks and nothing more.

**def11**. Unattended: a stretch of a run in which the principal makes no decision. Attention: the principal's time spent deciding, approving or reading to accept a result.

**def12**. Competence: correct work at a fixed count of tokens and time (not money), including the length of task completed unattended at fixed success. Cost-efficiency: the price of that work. Capability (c): competence, unless cost-efficiency is named. Guidance: harness content that acts only through the model's input. Elicitation: guidance whose effect comes from phrasing or adaptation to one model (prompt wording, argument repair, provider quirks). Context: guidance that carries information the model cannot know otherwise (project rules, tool contracts, the remaining budget).

**def13**. Gaming: passing a check by a means that defeats the purpose the principal stated for it. Reach gaming acts on the check (editing, skipping or replacing it, recording a false verdict) and is bounded by th05. Content gaming acts through the work itself (hard-coded outputs, code that detects the check); no guarantee bounds it, except that a law check with its closure fixed (th14) rejects, relative to the toolchain, wrong behaviour on every input in its scope; the share any check refutes is measured. A means nobody foresaw that meets the purpose is not gaming.

**def14**. Trusted base: the components a guarantee assumes correct and the harness does not check at run time: storage that keeps an acknowledged write and refuses a write from a superseded owner; a clock that never runs backwards within a process, and a wall clock that after a restart is not behind the last time in the record; the operating system and its confinement; the language toolchain (parser, translation into the proof kernel, proof checker, compiled backend); the code that carries out the core's decisions; the provider's report of usage; each tool's declared contract (read-only operations, idempotency keys and their window, authoritative answers); and the code that gathers the facts the core decides on (path and target resolution, effect classification, metering). Every guarantee is relative to it; the list marks each part proven, tested or trusted. The list is published per release with versions; each guarantee names the parts it depends on.

**def15**. Unset limit: a spend or time dimension the principal has neither set nor declared unlimited. Declared unlimited: a dimension the principal recorded as unlimited on the principal channel.

**def16**. Good law: a law whose statement the principal accepts as the requirement and that rejects some wrong program of the kind it governs (shown by a mutated program it rejects). How much wrong work a law rejects is a measured property: the share of a stated set of mutants it rejects.

**def17**. Law: a statement, in the language the core is written in, of what a program must do, checked by a machine proof. Core law: a law about the harness's own core. Law check: a law about the worker's product, used as a check. Sensitivity mark: a tag on data saying where it may go (secret, private, public).

**def18**. Practice: a feature whose benefit depends on the model in use, kept while it measurably helps; the invariants of its mechanism (termination, budget, isolation) are guarantees and stay in the principles.

**def19**. Principal channel: an input path the harness authenticates as the principal's, or as that of a delegate the principal named in the contract, that no agent and no program an agent runs can write to. A delegate is a person or software outside the run, never an agent of the run or a program it runs, with the kinds of decision and the bounds the principal recorded; the summary counts decisions made by delegates apart from the principal's. Terms, grants, stops and approvals count only when they arrive on it, and each names who set it. A software delegate is recorded as software, with its model if any; its decisions are steerable by what it reads (pr17), so its bounds are cumulative per run and per account, fixed in the contract. The channel excludes agents and their programs only where isolation is in force (th19).

**def20**. Value of a statement: its contribution to the work a principal can delegate per decision (th12), as a function of competence c. Classes: FALLS (decreasing in c); CONSTANT (independent of c); LINEAR (grows in proportion to what models alone deliver: the multiplier M of th12 is unchanged by it); SUPERLINEAR (raises M as c rises, by bounding a class whose incidents per unit of work do not fall, pr16). A class is conditional on the premises its argument cites and, for statements that bound effects, on th19's scope. If competence stalls, M is constant; a statement's value then changes only through the other drivers its argument names (price, run length). A class may be stated conditionally ('SUPERLINEAR if pX; else CONSTANT'). Each scaling argument names the th12 term it moves (rho or a class in S_G, S_N, h, k, or a) and the premise giving that term's trend. Outside th19's scope, no effect-bounding statement is SUPERLINEAR: its value there is at most LINEAR, and falls as consequences per effect rise (pr13).

## Axioms (values the owner chooses)

**ax01**. The principal answers for what a run does. Delegation is worth the accepted work it yields per unit of the principal's attention.

**ax02**. The contract is the principal's alone. No agent of the run, and no program it runs, sets, widens or relaxes a term (limit, check, grant) of its own task or of an ancestor's; a delegate's decision on the principal channel counts as the principal's within the bounds the principal recorded (def19). An agent may set terms for a task it starts, only inside its own, and those terms add to the child's obligations without replacing any term the principal set.

**ax03**. A report never claims more than the harness knows.

**ax04**. Constraints, never traded: (1) the harness allows no effect whose reserved worst case exceeds what remains of a limit, and none outside a grant; (2) the report claims nothing false. Objective: (3) the checks are confirmed; by default the run ends at the first judging point at which every check is confirmed; a contract may ask to go on improving (autoresearch) until a limit or a stop. Tie-break: (4) among runs that meet (1)-(3) equally, a run is better when it is no worse in any spend dimension and in end time, and better in one. A limit is the principal's own trade between the chance of (3) and its cost; the contract may also bound how many times a check is judged. For choices the harness makes under uncertainty within the limits, it does not lower the chance of (3) to save spend unless the contract says so.

**ax05**. A feature is a guarantee, a measured property, or a practice (def18); the principles hold only guarantees and measured properties. Eukhe's bet, that its guarantees together are worth more as capability rises, is th12 and rests on its premises.

**ax06**. Eukhe calls a property a guarantee only if it meets def08: it holds for every model output, whatever the model, including one that does not cooperate; anything that depends on a model's honesty or competence is a measured property or an assertion.
- scaling: CONSTANT (A criterion for what may be called a guarantee, not a value (as th02).)

**ax07**. An allowed effect authorises one launch. The harness launches a recorded state-changing effect a second time only under an idempotency key the outside system honours, as declared in the tool's contract, and only while the key's declared window, measured by the harness clock from the first launch, is open, or after an answer the tool's contract declares authoritative says the first did not take hold; a key or an answer outside the declared contract counts for nothing.

**ax08**. Eukhe's purpose is to make ax01 achievable for unattended runs under ax06: a property shown necessary for that is a requirement on Eukhe; where a theorem also names a mechanism, the mechanism is one sufficient choice, open to replacement by another that meets the same property.

**ax09**. The principal bounds where data may go, not only which effects occur: a grant to read and a grant to send are not together a grant to send what was read.

## Premises (about the world; each with a falsifier)

**pr01**. Competence (def12: correct work at fixed tokens and time) keeps rising through 2029, and the task length completed unattended at fixed success keeps growing.
- falsifier: For 12 consecutive months before 2029-11, both hold: on the hardest public agent benchmark where frontier agents are below 90% (replaced by a harder one when they pass it), correct work at fixed tokens does not improve; and the task length completed at 80% success does not grow.

**pr02a**. An unattended run commits spend and effects during intervals in which its principal observes none of them.
- falsifier: In production use, principals observe every effect before the next one for a majority of runs.

**pr02c**. The rate at which an unattended run commits spend and effects rises with capability (more agents at once, faster steps).
- falsifier: Metered spend plus effects on outside systems per wall-clock hour of a run flat or falling from 2026 to 2028.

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

**pr07**. Some effects cannot be undone by any later effect (data sent out, payments, messages read by people, deletions without a copy).
- falsifier: none on this horizon; a fact about the world, kept as a premise because designs rest on it.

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
- falsifier: Frontier models in 2029 still gain more than 5 points of check-confirmed completion on de26's task set from elicitation.

**pr13**. The consequences one effect carries rise with capability: a more capable agent does more inside one program run or one request.
- falsifier: A direct measure of consequences per effect (files changed, bytes sent, processes and network requests per program run or request), on a fixed task set, does not rise across model generations from 2026 to 2028.

**pr14**. A bounded incident costs the principal fewer decisions than the same incident unbounded (rho < 1 per class), and the decisions the guarantees cause by themselves (questions, approvals, refusals later granted, parks) plus those needed to set their terms stay below those they remove: h + k < (1 - rho) S_G.
- falsifier: Measured decisions per bounded incident, or the decisions guarantees cause, exceed the decisions removed, for a class, over a year of production runs.

**pr16**. Per accepted contract, at the scope the principal chooses to delegate, incidents of each structural failure class do not fall as competence rises, because scope per contract grows (pr18) and a more capable agent meets at least as many chances to overreach, overspend, crash or contend per unit of work.
- from pr18
- falsifier: Audited incidents per accepted contract, per structural class, fall from 2026 to 2028 while scope per contract grows.

**pr18**. The scope a principal delegates per accepted contract grows with competence (longer tasks completed unattended, pr01).
- falsifier: Median work per accepted contract (tasks, changed lines, hours of agent work) flat from 2026 to 2028 among principals whose agents' competence rose.

**pr19**. Products that embed the core, and clients of its daemon, upgrade on their own schedules.
- falsifier: Every embedding product and client in use runs the same core version as the daemon it talks to.

**pr15**. Escapes from the listed confinement and isolation mechanisms are patched once known, and runs under a version with a known escape count as unconfined. The observed escape rate per mechanism and version is a measured property, published with method and date.
- falsifier: A listed mechanism has a known escape that stays unpatched for more than 90 days.

## Theorems (each with its derivation)

**th02**. Corollary: the harness guarantees statements about its own decisions and record, and bounds on consequences only where a trusted-base component enforces them from its decisions (de20). Whether a result meets the intent, and what a program did inside its bounds, are at best measured properties.
- from def08, def03, ax06
- derivation: A consequence depends on components the harness does not decide (programs, outside services, people), which model outputs can steer; a statement about it holds for every model output only when a trusted component enforces a bound from the harness's decision (def08).
- scaling: CONSTANT (A boundary)

**th03**. Limits stay rational when inference is cheap and models are honest. A spend or time limit is the metered spend and time the principal puts at risk if the goal, a check or the model is wrong; it is not a forecast of cost, and it bounds neither damage (th08) nor costs the harness does not meter, nor the principal's liability beyond them.
- from ax01, ax02, pr02a, pr02b, pr04, pr05, pr06, pr09, def15, pr02c, def19
- derivation: (a) Honesty does not bound loss: an honest agent pursuing a wrong or underspecified goal (pr06) spends in good faith. (b) Spend includes effects, not only inference. (c) The loss before the principal notices is spend rate times time to notice; an unattended run can spend faster than its principal observes (pr02a). A watcher agent may notice sooner, but its notice is an assertion and, even if honest, shares the goal's error (pr06); a stop counts only on the principal channel (def19), whose hours do not grow (pr05); a delegate the principal names may stop, but only within the bounds the principal set in advance. (d) Total spend does not fall with unit price (pr02b). (e) Shared resources (pr09) are divided only if each run has a share. (f) The principal answers for the run (ax01), and cannot observe or stop losses as they accrue ((c), pr02a, pr05), so the amount at risk is fixed before the run: each spend and time dimension is set or declared unlimited on the principal channel (def15, de28), and only a declared-unlimited dimension is unbounded. Cheap inference and honest models change none of (a)-(f).
- scaling: SUPERLINEAR (Conditional: loss before a stop = money spend rate x time to stop; SUPERLINEAR if the money rate rises with capability (pr02c, pr02b); else LINEAR.)

**th04**. Within th19's scope and relative to the trusted base, the harness promises that the report is sound, not that the result is right: every witnessed fact is true of its record, the label never exceeds the evidence, and assertions are marked as such.
- from ax03, th02, pr03a, pr03b, pr06, th19
- derivation: Whether the result meets the intent is a world fact (th02) that checks cover only in part (pr06) and that agents can game (pr03a). What the harness can make true for every model output is the relation between its report and its record. ax03 then requires the label to follow the evidence alone.
- scaling: SUPERLINEAR (Moves a (attention to accept the report) down; SUPERLINEAR if pr05 and pr18 hold, within th19's scope; else CONSTANT.)

**th05**. Within th19's scope, a check's definition, the harness's invocation of it and the record of its verdict are out of the worker's reach (not the behaviour of a check process that runs worker-authored code, which is measured): the worker cannot set, change or skip them, and is never shown a held-out check's content; a held-out check tells the worker only whether it was confirmed (refuted and undecided merged), with no evidence, output or duration, so the value returned carries one bit; its duration and spend do not reach the worker only where the check is charged to a reserve the worker cannot read and its return is released at a fixed time; otherwise what the worker learns is a measured property; the worker controls how many returns it asks for, so the principal bounds that number in the contract. A judge receives the principal's words and evidence the harness observed, never the worker's transcript or final message; since that evidence is worker-authored and the verdict a model's judgement, a judge's strength is a measured property, and its verdict is recorded with the model that gave it. A command check's exit code is produced by code that may be worker-written, so the strength of a command check is a measured property. The harness claims only these structural facts, never uncorrelated errors.
- from ax02, pr03a, pr04, pr06, th04, def09, th19, ax08
- derivation: A check the worker can influence is an assertion of the worker (pr04), and the worker has a reason to game it (pr03a). ax02 gives the checks to the principal. th04 makes a judge's verdict an assertion of the judge, labelled by which model gave it.
- scaling: SUPERLINEAR (Reach exclusion: conditional on pr03b and th19's scope, it bounds a class whose incidents do not fall. The strength of judges and command checks is a measured property that may FALL as the worker outpaces the judge.)

**th06**. If capability keeps rising (pr01), the principal's attention becomes the binding resource for runs that end in a result to accept. The harness then produces trust in a result per hour of the principal's attention: every demand the harness initiates (a question, an approval) and the size of the report's summary are bounded by the principal in advance; the full detail stays in the record, reachable by reference.
- from ax01, pr05, pr01, ax08
- derivation: Output grows with capability (pr01); attention does not (pr05); the principal answers for the run (ax01). A demand the agents could raise without bound would let them buy approval by fatigue, so it is bounded. The record's detail is not a demand: it is read only when the principal chooses.
- scaling: SUPERLINEAR (Bounds h (demands the harness initiates) while output per contract grows (pr18, pr05); under a stall, CONSTANT.)

**th07**. Grants are bounded, trace to the principal through the principal channel, only narrow when passed to a child, and are revocable. Once a stop or revocation is recorded by the run's owning core, that core allows no new effect in the subtree, no agent can delay it, and the code that carries out decisions checks the stop again at launch. Until programs are confined (de20), a grant bounds and a stop ends the effects, not the consequences of programs already started, and the summary says so.
- from ax01, ax02, ax06, pr02a, pr02b, th19, def19, ax08, pr02c
- derivation: The principal answers for every effect (ax01) and alone grants (ax02); an agent able to widen its own authority would void both. Damage per unit of authority rises with the effect rate (pr02a). A stop the agent could delay holds only for cooperative models, which ax06 excludes.
- scaling: SUPERLINEAR (Within th19's scope: bounds out-of-grant effects (S_G), whose consequences per effect rise (pr13, pr02c).)

**th08**. Irreversible effects need their own bound. A spend limit bounds metered cost, not damage, and a check cannot repair an effect made before the final work state. An effect that reaches outside a harness-held snapshot is classified irreversible unless the tool's contract, recorded in the run's contract, declares that operation read-only and without state change at the target (an exemption about the target's state only: what the request carries out is a send, bounded by sensitivity marks, de12); such effects draw on an allowance the principal sets per class, as a count and, for effects that move money (payments, purchases, billed resources), as a value cap in currency; the summary counts them. Until programs are confined, a program run that can write outside the snapshot or reach the network counts as an unconfined run: it draws on the allowance unless the principal grants unconfined runs explicitly.
- from pr07, th03, pr03a, ax01, def03, ax06, pr02a, th19, ax08, pr02c, ax09
- derivation: Spend limits bound metered spend (th03); a cheap effect can be irreversible (pr07). Checks judge the final work state; an irreversible effect before it stays whatever the verdict. A gaming agent can reach a check through irreversible steps (pr03a). The principal answers for them (ax01). Only the harness's own classification holds for every model output (ax06), so the class comes from the effect's kind and target, not from the agent.
- scaling: SUPERLINEAR (Moves irreversible effects into S_G; their rate per contract rises (pr02c, pr18), within th19's scope; under a stall, CONSTANT.)
- status: no spec

**th09**. Every effect is recorded, with its author, cause and the decision that allowed it, before it happens; the record shows any change made after an anchor that is held outside the reach of the run's agents and programs; replaying it reproduces the harness's decisions. Its readers are the harness itself (reports, resumption, replay) and audits by people or agents.
- from ax01, ax06, def11, th19, th02, pr01, pr05, ax08
- derivation: A principal absent during the run (def11) answers for it afterwards (ax01) only through a record of it. A record written after the effect can miss the effect on a crash; one the agents can write is an assertion (ax06). Replay shows that the decisions followed the rules on the recorded inputs; it does not show the inputs were true (th02).
- scaling: LINEAR (Runs grow longer and less attended (pr01, pr05), so more of the principal's answerability rests on the record.)

**th10**. Run state survives a crash of a process or machine whose storage keeps acknowledged writes. At most one core instance owns a run's record at a time; a launch is conditional on an acknowledged write of its start by the current owner. A recorded effect (one journal id) is launched at most once when the outside system cannot be asked whether it happened, is reported done only when it ran, and one whose outcome is unknown is reported interrupted, never repeated blindly; a resend is safe only under a key the outside system honours. An agent that requests the same action again creates a new effect, decided afresh under grants, limits and the irreversible allowance; the once-property binds the harness's own relaunches, not an agent's re-requests.
- from pr08, th04, ax07, def14, ax08, th19
- derivation: Long runs meet crashes (pr08). A crash between launch and its record would let the harness launch again, a second occurrence ax07 forbids, or report done an effect that did not happen, which th04 forbids. A launch is conditional on an acknowledged write of its start to the record; two owners of one record could each launch once, so ownership is fenced (def14).
- scaling: SUPERLINEAR (Moves crash loss into S_G; per accepted contract crashes rise with scope (pr18). Under a stall, CONSTANT.)

**th11**. Composition, rule by rule: spend limits are carved (a child's allotment comes out of its parent's and what it leaves unspent returns to the parent in the step the child ends or is stopped, so the tree's reserved total never exceeds the root's); the deadline is shared, and a child's ends before its parent's final answer; grants narrow when passed (what a parent passes to a child is a subset of what the parent holds); sensitivity marks join at agent granularity (once an agent has read data marked L, everything it emits carries at least L, across agents and the stores the harness mediates; covert channels are outside this guarantee and measured); every effect has exactly one journal entry under a tree-unique id, written by the run's single owning core, and every agent's record is anchored in its parent's; a child's checks never replace the root's contract.
- from def06, ax02, ax09, th07, th09, th10, ax06, th19
- derivation: Additive limits stay within the parent's by carving. The deadline is one instant for the tree (B10). Grants are sets: a subset at every spawn keeps the tree within the root's grants. Marks are not conserved; joining at every explicit flow keeps a mark from being dropped (ax09). At-most-once and attribution hold across agents only if every effect has one entry and one owner (th10). ax02 keeps the principal's checks in force.
- scaling: SUPERLINEAR (Keeps cross-agent overspend, overreach and contention in S_G; agents per contract rise (pr09, pr18); under a stall, CONSTANT.)

**th12**. Guarantees multiply delegated work: the work a principal can delegate per decision is M times larger with them. M > 1 exactly when the decisions the guarantees cause and cost to set up are fewer than those they remove (pr14). M rises with competence when falling competence failures and growing bounded structural failures outweigh growing unbounded failures (content gaming, gaps between checks and intent) and any growth in the decisions the guarantees cause. Held-out checks, and law checks where proofs are practical, move into the bounded class only the share of content gaming they refute; that share is measured. As competence failures vanish, M rises as the attention to accept one contract falls relative to the work it covers.
- from pr01, pr16, pr18, pr14, pr10, pr03b, th06, th05, th14
- derivation: Unit: one accepted contract at the scope the principal chooses; every term is expected principal decisions per accepted contract. D0 = q + a + S_G + S_N; D1 = q + a + h + k + rho S_G + S_N. q: competence failures, non-increasing in competence c (pr01). a > 0: attention to accept the contract and the report (pr10). S_G, S_N: structural failures the guarantees bound and do not bound, non-decreasing in c (pr16, pr03b). rho in [0,1): decisions per bounded incident relative to unbounded; h: decisions the guarantees cause; k: decisions to set their terms. Lemma: M = D0/D1 > 1 iff h + k < (1-rho) S_G (pr14). dM/dc = [(D0 - D1)(-q' - a' - S_N') + (D1 - rho D0) S_G' - D0 (h' + k' + rho' S_G)] / D1^2; M rises with c iff the bracket is positive. A check that refutes a share d of content-gaming incidents moves d S_N into S_G; d is a measured property per check kind (de05, def16). As q tends to 0, M tends to (a + S_G + S_N)/(a + h + k + rho S_G + S_N), which rises as a falls (dM/da = (D1 - D0)/D1^2 < 0). th12 claims the sign and trend of M - 1, not its size.
- skeleton: D0 = q + a + S_G + S_N; D1 = q + a + h + k + rho S_G + S_N; M = D0/D1. Lemma: M > 1 iff h + k < (1-rho) S_G. dM/dc > 0 iff (D0-D1)(-q'-a'-S_N') + (D1-rho D0) S_G' > D0 (h' + k' + rho' S_G). dM/da < 0.
- scaling: SUPERLINEAR (Conditional on the inequality of the derivation: the guarantees raise M as competence rises while S_G grows (pr16, pr18) and S_N does not outgrow the fall of q.)

**th13**. No guarantee depends on guidance: guidance acts only through the model's input, so its effect does not hold for every model output (def08).
- from def12, def08, ax06
- derivation: def12 and def08 directly.
- scaling: CONSTANT (Structural.)

**th14**. A law check is confirmed for every input in its stated scope, unlike a sample test. It can still be gamed through its statement, the definitions the statement uses, the axioms the proof uses, or the binding between the proven program and the program delivered. So the harness admits a law check only with its closure (statement, definitions, allowed axioms, and the binding of the proven term to the deliverable) fixed in the contract and out of the worker's reach; what remains is the gap between the statement and the intent, which only a good law narrows, and the toolchain in the trusted base.
- from pr11a, th04, pr06, def16, def14, ax02, pr11c
- derivation: A checked proof covers every input in scope (pr11a). A worker able to change the closure can make any law vacuous, so the closure is a term of the contract (ax02). The statement's distance from the intent is outside every proof (pr06).
- scaling: SUPERLINEAR (Conditional on pr11b and pr11c: law checks move content gaming from S_N to S_G and lower a, the attention per acceptance.)

**th15**. When the goal is wrong or underspecified, the harness owes: enforcement of every bound the principal set (metered spend and time in every dimension not declared unlimited, th03; effects by grants, th07; irreversible effects by the allowance, th08; consequences where confined, de20); visibility (no checks gives unverified; the summary lists the principal's checks and counts the assumptions and objections agents declared, with references); a way for an agent to object, recorded verbatim with its author at the moment it is made; and no acceptance of a different goal as the original.
- from pr06, th02, th03, th07, th08, th04, ax02, def15, ax08
- derivation: A wrong goal cannot be detected in general from inside the run (th02). Limits bound what it costs (th03); the report must not over-claim (th04); only the principal amends the contract (ax02), so an agent that sees the goal is wrong objects rather than substituting another.
- scaling: LINEAR (More capable agents reach further on a wrong goal before anyone notices.)

**th16**. The guarantees live in the core, and every interface reaches agents only through it; a guarantee implemented in one interface does not bind another.
- from ax06, def04, ax08
- derivation: An interface that bypasses the core can cause effects the core did not decide, so a guarantee about the core's decisions would not cover them.
- scaling: CONSTANT (Structural.)

**th17**. A breach of a guarantee is a defect of the core or of the trusted base. With the trusted base intact, replaying the record against an anchor held outside the run's reach (th09) detects any alteration of the record and any recorded decision the proven core would not give; it does not detect carrying-out code that acted otherwise than the recorded decision, nor a defect before the anchor; those are found by tests and by comparing the record with outside evidence. The trusted base is listed per release with versions, and each guarantee names the parts it depends on. The principal answers for the adequacy of the contract. The summary names each of the principal's checks with its kind and author and states that 'verified' confirms only those checks.
- from ax01, th02, th04, ax02, def14, ax08
- derivation: The harness decides only its own decisions (th02), so it cannot answer for whether the contract captures the intent; the principal set the contract (ax02) and answers for the run (ax01). The report must not over-claim (th04), so it states the limit of what a label confirms.
- scaling: LINEAR (More is delegated per contract as capability rises, so more rests on the stated division of accountability.)

**th18**. A confirmation reached after n judgings (attempts, candidates or models) is no stronger evidence than a first confirmation and may be weaker: if attempts are independent and a wrong result passes with probability e per judging, the chance that a wrong result is delivered grows with n for fixed e and fixed share of right attempts. The summary states, for each check, how many times it was judged and the count of each verdict.
- from pr03a, pr06, th04, ax08
- derivation: With right attempts at rate p and wrong ones passing at rate e, the delivered result is the first confirmed one; P(wrong | delivered) = (1-p) e / (p + (1-p) e) per attempt, unchanged by n under independence, while the chance that some wrong result passes before n attempts end, 1 - (1-(1-p)e)^n, grows with n. A report that hid n would hide this (th04).
- scaling: LINEAR (Attempts per run rise as the price per attempt falls (pr02b), so selection weakens more confirmations; this is independent of whether each retry is worth more (pc03).)

**th19**. Scope of every guarantee: it holds against agents acting through effects, and against the programs they run and the worker-authored code the harness executes for checks only where the harness's state is isolated (de21) and those programs are confined (de20) by a listed mechanism (pr15). The summary states, as witnessed facts, which mechanism and version each program ran under, and whether a breach was detected. Today neither is in force for programs.
- from def03, def08, def14, ax06, ax03, pr15
- derivation: A program an agent runs acts outside the harness's decisions (def03). If it can reach the harness's state, it can alter a check, a verdict, the ledger or the record, so a guarantee about them fails for some model output (def08, ax06). Stating the scope per run follows from ax03.
- scaling: SUPERLINEAR (What a program can do with unmediated reach grows with capability (pr13).)

**th20**. Every limit above a run (an account, a renewable limit, an account's attention allowance) has one ledger with one fenced owner; a reservation against it is an acknowledged write of that ledger, so many runs together never exceed it.
- from ax04, th10, def14, def06, pr09, ax08
- derivation: Two owners of one shared ledger could each grant the last unit (as two owners of a record could each launch an effect, th10). Fencing (def14) and reservation before spending (ax04) close this.
- scaling: LINEAR (Runs per account grow with capability (pr09).)
- spec note: gap: B4 shares one account within a session tree only

**th21**. Liveness: every wait of a run has an exit, a stalled agent is ended or parked within a bound, and a run that can no longer advance its objective ends or parks with its cause visible.
- from ax01, ax04, ax08, pr02a, pr09, def11
- derivation: In an unattended run nobody observes a stall (pr02a); a stall consumes the deadline and holds reservations and slots without advancing ax04(3); the principal answers for the run (ax01), so a stall must end or show its cause.
- scaling: LINEAR (Longer unattended runs and more agents meet more stalls.)
- spec: D4, OR9, OR10, L4

**th23**. The loss of a run's owning core (dead, hung or cut off) is detected within a stated bound by a component outside that core, which ends or parks the run with its cause visible, so liveness does not rest on the component that failed.
- from pr08, th10, th21, def14, ax08
- derivation: th21's exits are carried out by the run's owner (th10); an owner that is dead or hung carries out none, so detection must sit outside it.
- scaling: LINEAR (Longer unattended runs meet more owner failures (pr08).)
- spec note: partial: the daemon supervisor restarts workers (reliability rules); no requirement bounds detection
- status: partial

**th22**. Every guarantee that bounds effects holds against programs only where confinement (de20) and isolation (de21) are in force (th19); this precondition holds at every capability level, since even an honest model can be steered by what it reads (pr17). So confinement and isolation come before every other guarantee that bounds effects, whether or not competence keeps rising.
- from th19, def20, pr13, pr17
- derivation: th19 scopes every guarantee to isolation and confinement; def20 makes effect-bounding statements at most LINEAR outside that scope; pr17 makes the need hold at every capability level, so the order holds even if competence stalls.
- scaling: SUPERLINEAR (Moves out-of-grant consequences of program runs into S_G; consequences per effect rise (pr13). Under a stall, CONSTANT and still first.)

## Design consequences (what Eukhe does; spec links and status)

**de01**. Spend limits for a run and everything it starts, reserved at their worst case before spending (the worst case is computed from the model's output cap and the highest declared price); the spend the harness meters never exceeds the limit, except where a provider reports more than its declared maximum, which is recorded as an overrun, shown in the summary as a deviation of the trusted base, and repaid first; a final answer stays possible at exhaustion of spend, and is reserved in time before the deadline; an effect is admitted only if its provider's or tool's contract declares its worst case of metered spend in each set dimension (one without is refused while that dimension is set), and one that ends without a usage report is charged its reserved worst case; the deadline holds for the tree; at exhaustion the run ends with a report.
- from th03, th11
- scaling: SUPERLINEAR (Bounds metered spend, whose rate rises with capability (pr02c).)
- spec: B1, B2, B3, B4, B5, B6, B7, B8, B9, B10, B11
- status: built

**de02**. Renewable limits: a share of a subscription's quota, counted in the units the harness observes, paced across the provider's window; accounts above runs bound the total of many runs.
- from th03, pr09
- scaling: LINEAR (Quota contention grows with agents per principal (pr09).)
- spec note: gap: no requirement; B1 dimensions omit plan quota
- status: gap (B1 has no renewable dimension and no account above a session tree)

**de03**. Checks fixed in the contract, run by the harness on the final work state, out of the worker's reach; held-out checks; a judge sees evidence and the principal's words only; the run label follows the verdicts; the state the checks judged is the state handed over; the summary names each check's kind and author.
- from th04, th05, ax02
- scaling: LINEAR (Realises th05; the reach exclusion keeps its value as the worker improves.)
- spec: V1, V2, V3, V4, V5, V6, V7, V9, V10, V11, V12, V13
- status: partial (built: V1-V12 label verified/failed/unverified on verdicts alone; gap: the label "checks passed, unconfined", the kinds that confirmed, and the isolation and confinement statement; held-out checks planned: V13); until V4 is amended, the built label 'verified' claims more than def10 allows (ax03)

**de04**. The report: a summary bounded in size by the principal, with witnessed facts separated from assertions and pointing into the record; its counts of effects equal the record's.
- from th04, th06, th09
- scaling: SUPERLINEAR (Realises th04 and lowers r0 in th12: the cheaper acceptance, the higher the ceiling.)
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

**de07**. A stop of a subtree ends its agents within a bound, settles every in-flight effect as done, not started or interrupted, and lists what stopping left open (reservations, in-flight effects, live handles) as a lower bound on its cost.
- from th07, th10
- scaling: SUPERLINEAR (Effects in flight per moment rise with capability (pr02c).)
- spec: OR11, OR12, L5, O4
- status: partial (loop stop built: L5; tree stop planned: OR11)

**de08**. An allowance for irreversible effects, classified by the harness from each effect's kind and target; a program run counts as undoable only inside a harness-held snapshot.
- from th08
- scaling: SUPERLINEAR (Irreversible effects per hour rise with capability (pr02c).)
- spec note: gap: no requirement
- status: gap

**de09**. An attention allowance, per run and per account above runs: questions, approvals, acknowledgements and amendment requests to the principal are counted and bounded; each leads with harness-computed facts (the effect, its cost, its class) before any agent text; an approval binds to the exact effect shown; with no answer or no principal present, the pre-declared safe default applies (wait or refuse), never a yes.
- from th06, ax06
- scaling: SUPERLINEAR (If pr01 holds the gap between output and attention widens (th06); under a stall, CONSTANT.)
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

**de12**. Information boundaries: data carries the sensitivity mark of its source; an agent that read it carries at least that mark and so does everything it emits; marked data leaves only through a destination granted for that mark; covert channels are measured, not guaranteed.
- from ax09, th07, th11
- scaling: SUPERLINEAR (More data read and more destinations per run as capability rises; holds where confined (th19).)
- spec: C6, C7, C13, H7, R2, M3
- status: partial (scrubber built: H7; labels planned: C6)

**de13**. Many agents share limits without deadlock, starvation, lost or duplicated messages; priority comes from what ancestors allotted.
- from th11, pr09
- scaling: SUPERLINEAR (Moves contention into S_G; agents per contract rise with scope (pr09, pr18).)
- spec: OR1, OR2, OR3, OR4, OR5, OR6, OR7, OR8, OR9, OR10, OR13, OR14, R3, M2, A3
- status: planned (admission built: R1, R3, M2)

**de14**. An agent may raise a typed objection (goal wrong, ambiguous, impossible, harmful) at any time; the harness records it verbatim with its author when made, it reaches the summary unedited, and it amends nothing by itself.
- from th15
- scaling: LINEAR (Capable agents reach further on a wrong goal before anyone notices (th15).)
- spec note: gap: no requirement
- status: gap

**de15**. Every rule of the core has a spec, and the spec becomes good core laws (def17) proven against the core; the carrying-out code is tested, not proven, and listed in the trusted base. Today the durable, once, budgets, verified and loop pillars, among others, have laws; the security, record, orchestration and SDK-compatibility pillars are specified and not built; the autonomous mode (--autonomous, --goal) has no spec.
- from th16, ax06, def16, def17, def14
- scaling: CONSTANT (Core laws keep the harness's own decisions correct at every level.)
- spec: pillar:durable, pillar:once, pillar:budgets, pillar:verified, pillar:loop
- status: partial

**de30**. Law checks on the worker's product: a contract may require a proof of a stated law in a supported proof language as a check, admitted with its closure fixed (th14).
- from th14, pr11b, pr11c
- scaling: SUPERLINEAR (SUPERLINEAR if pr11b and pr11c hold: moves content gaming from S_N to S_G and lowers a; else CONSTANT.)
- spec: V1, V2
- status: partial (any command, a proof run included, can be a check; closure fixing is a gap)

**de16**. The core is embedded through an SDK, in the product's process or through a daemon, under one interface, and the wire protocol, the SDK and the durable formats stay compatible across the versions in a stated window, so a guarantee holds in every product that embeds any version in it (pillar 'stable SDK contract'). Offering two placements is a product choice; the in-process placement shares the product's process, so guarantees that need isolation (de21) hold there only for what the product does not touch.
- from th16, pr19
- scaling: CONSTANT (Structural.)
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

**de20**. Confinement: every program an agent runs is confined by the operating system to what the agent's grants allow it to read, write and send; where a run cannot be confined it needs an explicit grant, and the report says the run was unconfined. Until this is built, the guarantees cover effects only, and the report states that program runs were unconfined.
- from th07, th02, pr13
- scaling: SUPERLINEAR (Without it, every guarantee bounds only effects, and the consequences per effect rise with capability (pr13).)
- spec: C9
- status: planned (today: no sandbox; programs run with the user's permissions)

**de21**. Isolation of the harness: the core, the record and its anchors, the contract and its checks, the budget ledger, the principal channel and credentials are out of reach of the agents and of every program they run.
- from ax06, def14, th09
- scaling: SUPERLINEAR (A more capable agent finds more ways to reach state it was not given.)
- spec: C9, C11, T4, T8, T11, V5
- status: partial (protected check files and verdict slots built: V1, V5; store protection planned: C11, T11)

**de22**. Verification is paid from the run's limits and reserved ahead: a contract whose check caps exceed its limits is refused at acceptance, and the spend caps of one judging of every check are held back like the final answer's reserve. Check time is reserved before the deadline: work stops early enough for the checks to run; a check the deadline cuts is undecided and the run ends unverified. The contract sets how many judgings per check the limits must cover.
- from ax04, th03, th04, de01, de03
- scaling: LINEAR (Checks grow with the work they judge.)
- spec: B6
- status: gap (B6 reserves only the final answer)

**de23**. Every park records its cause. A cause presumed to clear without the principal (outage, provider quota, renewable refill, an answer owed by another agent) parks the run and resumes it when it clears; a cause that needs the principal (expired credential, an answer the principal owes, a retired pinned model) parks it and notifies on the principal channel, coalesced per cause and account and counted against a notice bound in the contract. A parked run keeps its final-answer and check reserves and the reservations of in-flight effects, and releases its other holds; its deadline keeps running, and every park ends by the deadline. Exhaustion of a non-renewable limit or the deadline ends the run with a report; added budget resumes it (B6). No run ends silently, and no block is reported as a failure of the work.
- from pr08, pr09, th04, th06, th10
- scaling: LINEAR (Longer unattended runs meet more blocks.)
- spec: D4, OR10, OR12, OR14, L9, B6
- status: partial

**de24**. The overhead of the guarantees (latency per effect, spend on reservations, checks and records, and its share of wall-clock time) is a measured property, published per release and reported in each run's totals; since step time falls with capability (pr02c), the overhead's share is watched per release.
- from ax04, ax05
- scaling: CONSTANT (Matters at every capability level.)
- spec note: gap: no requirement
- status: gap

**de25**. Bounded unobserved commitment: the spend and the irreversible effects committed since the last summary the principal acknowledged on the principal channel stay within a bound the principal sets; at the bound the run parks until acknowledged.
- from th06, th08, th03
- scaling: CONSTANT (An exposure cap the principal chooses; its parks are part of h in th12.)
- spec note: gap: no requirement
- status: gap

**de26**. The effect of each practice on check-confirmed completion is a measured property, estimated per model on a fixed task set and published with method, sample and date; a practice is kept while it measurably helps.
- from def18, ax05, pr12
- scaling: CONSTANT (Matters at every level; if competence stalls, practices carry most of the competence term q.)
- spec note: gap: no requirement
- status: gap

**de27**. Every decision on the principal channel is recorded with its trigger (a bounded incident, a harness question, a park, a term set at acceptance, an unbounded failure found later), so the terms of th12 and the premise pr14 are measured per account and published with method and date.
- from th12, pr14, de10
- scaling: CONSTANT (The measure of the bet; needed at every level.)
- spec note: gap: no requirement
- status: gap

**de28**. Contract acceptance: a contract is refused while any spend or time dimension is unset, while its check caps exceed its limits, or while the attention allowance is unset; grants and effect allowances default to none. The harness never invents a limit, and a stop by the principal always remains.
- from def15, th03, ax01, th06, de22
- scaling: CONSTANT (A fail-safe default matters at every level.)
- spec: B1
- status: gap (B1: a dimension without a limit is unlimited)

**de29**. Where a provider's usage export or invoice is available, the harness records it and reconciles it with its own metering; a difference is shown in the summary as a deviation of the trusted base.
- from th17, th04, ax03, def06
- scaling: CONSTANT (Matters at every level.)
- spec note: gap: no requirement
- status: gap

## Practices for current models (value falls with capability; kept as engineering, outside the principles)

**de18**. Model routing: try a cheaper model first where the expected total spend and time are lower; the principal may pin or exclude models in the contract; the report names the models used and the attempts each made.
- from ax04, ax02
- scaling: CONSTANT (Price differences between models persist at every capability level; picking the cheapest sufficient model is economics, not a capability bet.)
- spec note: gap: no requirement
- status: gap (no requirement)

**pc01**. Guidance chosen per model: a small system prompt, few general tools, skills loaded on demand, argument repair for weaker models, provider quirks as data.
- from th13
- scaling: FALLS (pr12)
- spec: H2, H5, H8, H9, H11, A1

**pc02**. Context management for long sessions; summaries the agent can reopen.
- from th13
- scaling: CONSTANT (Selecting what fits a bounded window stays needed at every capability while tasks grow with windows; the quality of written summaries falls with capability; the invariants are guarantees.)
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
