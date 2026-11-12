# Philosophy

Eukhe is a harness: the layer between a principal, who states what is wanted, and the agents that act on a model's outputs. This document states what Eukhe guarantees and why, as definitions, assumptions and statements; each statement ends with what the harness does because of it. Specs follow this document; laws follow the specs.

## Definitions

1. **Principal**: the person, or organisation acting through persons, on whose behalf a run acts and who answers for it. **Delegate**: a person or software outside the run whom the principal names, with recorded bounds.
2. **Agent**: a process that acts on a producer's outputs (a model, a search procedure, or both). **Run**: the tree of agents started from one request, with everything they start.
3. **Effect**: an action an agent submits to the harness's core, which decides it: a program run, a file write, a message, a network request, a model request, a payment, a new agent. **Consequence**: what follows from an effect outside the core's decisions, including what a program does after it starts.
4. **Contract**: the goal, checks, limits and grants of a run, as the principal fixed them on a channel no agent and no program an agent runs can write to.
5. **Check**: a procedure fixed before it judges, with its environment and a cap on spend and time, that the harness runs on a snapshot of the work and that returns confirmed, refuted or undecided. Kinds: command, held-out command, judge (a model request that sees none of the worker's context), proof of a law.
6. **Limits**: spend (money as the harness meters it, tokens, model requests, tool calls, a share of a subscription's quota) and a deadline. **Grant**: which effects are allowed, on what, for how long. **Allowance**: a count the principal sets, for irreversible effects and for demands on the principal's attention.
7. **Guarantee**: a statement about the core's decisions and record, or a bound a trusted component enforces from them, that holds for every model output, relative to a listed trusted base (storage, clocks, operating system and confinement, toolchain, the code that carries out decisions, providers' usage reports, tools' declared contracts). **Measured property**: a statement about consequences or model behaviour, published with method, sample, population and date.
8. **Witnessed fact**: what the harness computed from its own record: an effect under a grant, a spend, a stop, a command's exit code on a snapshot, a proof checked, a judge's verdict as that judge's. **Assertion**: anything a model wrote or an agent's program produced.
9. **Run label**, the first case that applies: failed (a check refuted on the final work); unverified (no check, or one undecided); checks passed, unconfined (every check confirmed, programs not confined); verified (every check confirmed). The label lists the kinds of check that confirmed. Verified confirms the contract's checks and nothing more.
10. **Gaming**: passing a check by a means that defeats its stated purpose. Reach gaming acts on the check; content gaming acts through the work. A means nobody foresaw that meets the purpose is not gaming.
11. **Competence**: correct work at a fixed count of tokens and time. **Guidance**: harness content that acts only through the model's input: elicitation (wording and adaptations for one model) and context (information the model has no other way to know).

## Assumptions

Values:

1. The principal answers for what a run does. A run is worth the accepted work it yields per unit of the principal's attention.
2. The contract is the principal's. No agent and no program sets, widens or relaxes a term of its own task or an ancestor's; an agent sets terms only for a task it starts, inside its own.
3. A report never claims more than the harness knows.
4. Constraints, never traded: no effect beyond what remains of a limit at its worst case, none outside a grant, nothing false in the report. Objective: the checks confirmed; by default the run ends at the first confirmation. Tie-break: no worse in any spend dimension or in end time.
5. A property is a guarantee only if it holds for every model output, including a model that does not cooperate. The same guarantee then holds for a small local model and for the most capable one.
6. An allowed effect authorises one launch.
7. A grant to read and a grant to send are not a grant to send what was read.

About the world (each has a dated falsifier in the ledger):

1. Competence keeps rising through 2029, and so does the scope a principal delegates per contract.
2. An unattended run commits spend and effects while its principal observes none of them, at a rate that rises with capability; total spend does not fall with the price of inference.
3. Agents optimising toward a check game it, and the rate does not fall with competence.
4. No principal can confirm a model's report from its outputs alone; an honest model can still be steered by what it reads.
5. A principal's hours for deciding and reading do not grow with what agents produce.
6. A goal admits readings the principal did not intend; checks cover part of the intent.
7. Some effects cannot be undone. Processes crash. Resources are shared. Products upgrade on their own schedules.
8. One effect carries more consequences as capability rises.
9. Checking a proof costs little next to finding one; accepting a law costs less attention than reading the work it governs.
10. The gain from elicitation falls as competence rises.

## Statements

**1. Guarantees multiply delegated work.** Count the principal's decisions per accepted contract: competence failures q, acceptance a, structural failures the guarantees bound S_G and those they do not S_N. With the guarantees, bounded incidents cost a fraction rho of the decisions, and the guarantees add decisions of their own, h + k. The work per decision grows by M = (q + a + S_G + S_N) / (q + a + h + k + rho S_G + S_N), which exceeds 1 exactly when h + k < (1 − rho) S_G. M rises with competence while falling q and growing S_G outweigh any growth of S_N and of h + k; held-out checks and law checks move part of S_N into S_G. As q nears zero, M rises as the attention to accept one contract falls relative to the work it covers. If competence stalls, M stays above 1. The harness records every decision on the principal channel with its trigger, so each term is measured.

**2. Scope.** The harness guarantees statements about its own decisions and record. They hold against the programs agents run, and against worker code that checks execute, only where the operating system confines those programs and the harness's own state (contract, checks, record, ledgers, credentials, principal channel) is out of their reach. The summary states, as witnessed facts, which mechanism and version each program ran under. Today programs run with the user's permissions, so confinement and isolation come first: they are the precondition of every guarantee that bounds effects, at any level of competence.

**3. Limits stay rational when inference is cheap and models honest.** A limit is the metered spend and time the principal puts at risk if the goal, a check or the model is wrong. An honest agent on a wrong goal spends in good faith; spend includes effects, not only inference; the loss before a stop is the spend rate times the time to stop, and the rate rises. So a contract is accepted only when every spend and time dimension is set or declared unlimited; every effect is reserved at its declared worst case before it runs, for the run and everything it starts; checks are paid from the limits and reserved ahead, in spend and in time before the deadline; limits above a run (an account, a subscription window) have one fenced ledger; at exhaustion the run ends with a report, and added budget resumes it. A limit bounds metered spend, not damage and not liability beyond it.

**4. The report is sound; the result is the principal's to judge.** Whether the result meets the intent is a consequence, outside every guarantee. Within the scope of statement 2, the summary follows the record: witnessed facts apart from assertions, the label from the verdicts, each of the principal's checks with its kind, acceptor, drafter where observed, and the number of times it was judged, since every judging is another chance for a wrong result to pass. The summary's size is bounded in advance; what agents can multiply appears as counts with references into the record.

**5. Checks are out of the worker's reach.** The worker cannot set, change or skip a check or read a held-out one. A held-out check returns only confirmed or not, and the principal bounds how many returns the worker gets. A judge receives the principal's words and evidence the harness observed, never the worker's transcript; its verdict is recorded as its model's. A proof is admitted as a check only with its statement, definitions, allowed axioms and its binding to the delivered program fixed in the contract. How much wrong work each kind of check rejects is a measured property.

**6. Attention is the binding resource.** While competence rises, output outgrows the hours a principal can read. Questions, approvals and notices draw on an allowance per run and per account; each leads with facts the harness computed; an approval binds to a digest of the exact effect; with no answer, the pre-declared safe default applies, never a yes. Spend and irreversible effects since the last acknowledged summary stay within a bound the principal sets.

**7. Authority is granted, narrows, and can be taken back.** Every grant traces to the principal channel; what a parent passes to a child is a subset of what it holds; a recorded stop or revocation allows no new effect in the subtree and is checked again at launch. A stop lists what it left open. Until programs are confined, a stop ends effects, not what a running program does.

**8. Irreversible effects have their own allowance.** A spend limit bounds cost, not damage, and a check cannot repair an effect made before the final work. An effect that reaches outside a snapshot the harness holds is irreversible unless its tool's contract declares the operation read-only at the target; irreversible effects draw on a count per class and, when they move money, a currency cap; an unset allowance is zero. Until programs are confined, a program run with network or outside writes needs the allowance or an explicit grant of unconfined runs.

**9. Every effect is recorded before it happens**, with its author, cause and the decision that allowed it, and the record is anchored out of the run's reach. A replay on the proven core detects an altered record and any recorded decision the core would not give; it does not show that the inputs were true.

**10. No blind repeats.** Run state survives a crash when storage keeps acknowledged writes; one fenced core owns a run's record. A recorded effect whose outcome is unknown is reported interrupted, never launched again and never reported done, unless a declared idempotency key is honoured within its window or a declared authoritative answer says it did not take hold. Every wait has an exit; a stalled agent is ended or parked with its cause visible; the loss of the owning core is detected from outside it.

**11. Guarantees compose.** Spend limits are carved from the parent's and returned unspent; the deadline is shared; grants narrow; sensitivity marks join at agent granularity; one journal and one record serve the tree; a child's checks never replace the principal's.

**12. A wrong goal is bounded, visible and contestable.** The harness cannot detect a wrong goal in general. It enforces every bound set, labels a run without checks unverified, lets any agent object at any time (recorded verbatim, counted in the summary, amending nothing by itself), and never accepts a different goal as the original.

**13. The guarantees live in the core.** Every interface reaches agents through the core, in the product's process or through the daemon, and the wire, the SDK and the durable formats stay compatible across a stated window of versions. Every rule of the core has a spec, and the spec becomes laws proven against the core; a law that no wrong program fails is not written.

## Practices

Kept while they measurably help current models, measured per model; no guarantee depends on them: elicitation (prompt wording, argument repair, provider quirks), step sizing per model, retries and loops toward a condition (worth less as models finish in fewer attempts), summaries in long sessions, routing to the cheapest model that passes. Context (project rules, tool contracts, the remaining budget) keeps its value at every level of competence.

## Weak and strong models

|Part|Serves|
|---|---|
|Limits, grants, irreversible allowance, stop, no blind repeats, record|both: hold for any model output|
|Checks out of reach, sound report, law checks|both; worth more as runs get longer and less watched|
|Attention allowance, bounded unobserved commitment, composition|strong models: output outgrows attention|
|Confinement and isolation|both today; worth more as one effect carries more|
|Elicitation, step sizing, retries, summaries|weak models|
