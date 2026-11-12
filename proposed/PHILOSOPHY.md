# Philosophy

Eukhe is the layer between a principal, who states what is wanted, and agents, which act on a model's outputs. This document states what Eukhe guarantees and why: definitions, assumptions, then statements, each with what the harness does because of it. Specs follow it; laws follow the specs.

## Definitions

1. **Principal**: the person, or the organisation acting through a person, on whose behalf a run acts and who answers for it.
2. **Agent**: a process that acts on a producer's outputs (a model, a search procedure, or both). **Run**: the tree of agents started from one request, with everything they start.
3. **Effect**: an action an agent submits to the harness for decision: a program run, a file write, a message, a network request, a model request, a payment, a new agent. **Consequence**: what follows outside the harness's decisions, including what a program does after it starts.
4. **Contract**: the goal, checks, limits and grants of a run, as the principal fixed them on a channel no agent can write to.
5. **Check**: a procedure fixed before it judges, with its own cap on spend and time, that the harness runs on a snapshot of the work and that returns confirmed, refuted or undecided: a command, a held-out command the worker never sees, a judgement by a separate model, or a machine-checked proof of a law.
6. **Limits**: spend (money as the harness meters it, tokens, model requests, tool calls, a share of a subscription's quota) and a deadline. An unset limit is unlimited by the principal's choice. **Grant**: which effects are allowed, on what, for how long; what is not granted is not allowed. **Allowance**: a count the principal sets for irreversible effects and for demands on the principal's attention.
7. **Guarantee**: a statement about the harness's own decisions and record, or a bound a trusted component enforces from them, that holds for every model output, relative to a listed trusted base (storage, operating system, toolchain, the code that carries out decisions, the provider's usage report). **Measured property**: a statement about consequences or model behaviour, estimated and published with method, sample and date.
8. **Witnessed fact**: what the harness computed from its own record (an effect under a grant, a spend, a stop, a command's exit code, a proof checked, a judge's verdict as that judge's). **Assertion**: anything a model wrote or a program an agent ran produced.
9. **Run label**, the first case that applies: failed (a check refuted on the final work), unverified (no check, or a check undecided), verified (every check confirmed). Verified confirms the contract's checks and nothing more.
10. **Gaming**: passing a check by a means that defeats the purpose the principal stated for it. A means nobody foresaw that meets the purpose is not gaming.
11. **Capability**: correct work a model does per unit of spend and time. **Guidance**: harness content that acts only through the model's input: elicitation (wording and adaptations for one model) and context (information the model has no other way to know).

## Assumptions

Values, chosen:

1. The principal answers for what a run does. Delegation is worth the attention it saves.
2. The contract is the principal's. No agent sets, widens or relaxes a term of its own task or an ancestor's; an agent sets terms only for a task it starts, inside its own.
3. A report never claims more than the harness knows.
4. Constraints, never traded: no effect beyond a limit's remaining worst case or outside a grant; nothing false in the report. Objective: the checks confirmed; the run ends at the first work that confirms them. Tie-break: less spend, then an earlier end.
5. A property is called a guarantee only if it holds for every model output, including a model that does not cooperate. So every guarantee holds for a small local model and for the most capable one alike.
6. An allowed effect authorises one occurrence.

About the world (each with a falsifier in the ledger):

1. Capability keeps rising through 2029.
2. An unattended run commits spend and effects faster than its principal observes them, and the rate rises with capability. Total spend does not fall as the unit price of inference falls.
3. Agents optimising toward a check game it, and the rate does not fall with capability.
4. No principal can confirm a model's honesty from its outputs.
5. The hours a principal gives to deciding and reading do not grow with what agents produce.
6. A goal admits readings the principal did not intend; checks cover part of the intent.
7. Some effects cannot be undone. Processes crash. Resources are shared.
8. Producing work gets cheaper faster than accepting it. Checking a proof costs little next to finding one.
9. The consequences one effect carries rise with capability.
10. The gain from elicitation falls with capability.

## Statements

**1. Guarantees turn capability into delegated work.** Let the principal's decisions per unit of delegated work be D = q(c) + r + S(c): competence failures q, falling with capability c; acceptance r, the attention that accepting a contract and a report costs; structural failures S (gaming, overreach, irreversible damage, crash loss, contention), not falling with c. Bounding a structural failure turns it into a refusal or a parked run, which costs a small fraction of the decisions. Without guarantees, work per decision stays below 1/S, which does not rise with capability. With them, the share of delegated work owed to the guarantees, proportional to S/(q + r + S), rises as q falls and as S rises. If capability stalls, the gain stays positive and constant. The ceiling is 1/r: guarantees that make acceptance cheaper (statements 4 and 5) raise it.

**2. Scope.** The harness guarantees statements about its own decisions and record. It bounds consequences only where the operating system confines the programs agents run, and its guarantees hold against those programs only where the harness's own state (contract, checks, record, ledger, credentials) is out of their reach. Each run's summary says whether both held. Today programs run with the user's permissions, so today's guarantees hold against effects only.

**3. Limits stay rational when inference is cheap and models are honest.** A limit is the spend and time the principal puts at risk if the goal, a check or the model is wrong, not a forecast. An honest agent on a wrong goal spends in good faith; spend includes effects, not only inference; the loss before anyone notices is spend rate times time to notice, and the rate rises; total spend does not fall with price; shared resources are divided only by shares. So: every model request and tool call is reserved at its worst case before it runs, for the run and everything it starts; at exhaustion the run ends with a report, and added budget resumes it; checks are paid from the limits and reserved ahead; renewable limits count what the harness sent per window; a limit bounds metered spend, not damage.

**4. The report is sound; the result is the principal's to judge.** Whether the result meets the intent is a consequence, outside every guarantee. What the harness makes true is that the summary follows its record: witnessed facts are separate from assertions, the label follows the verdicts, each check is named with its kind and author, and the number of times each check was judged is shown, since every retry is another chance for a wrong result to pass. The summary's size does not grow with the run; the detail stays in the record.

**5. Checks are out of the worker's reach.** The worker cannot set, change or skip a check or read a held-out one; each held-out verdict returned to it discloses at most one bit. A judge receives the principal's words and evidence the harness observed, never the worker's transcript, and its verdict is recorded as that model's. A proven law is confirmed for every input in its scope; the harness admits one only with its statement, definitions, allowed axioms and the binding to the delivered program fixed in the contract. How much wrong work a check rejects is a measured property.

**6. Attention is the binding resource.** If capability keeps rising, output outgrows the hours a principal can read. Questions and approvals draw on an allowance the principal sets; an approval binds to the exact effect the harness renders; with no answer, the pre-declared safe default applies, never a yes. Spend and irreversible effects since the last acknowledged summary stay within a bound.

**7. Authority is granted, narrows, and can be taken back.** Every grant traces to the principal; a child holds a subset of its parent's; a stop or revocation, once recorded, allows no further effect in the subtree, and the carrying-out code checks it again at launch. Until programs are confined, a stop ends effects, not what a running program does.

**8. Irreversible effects have their own allowance.** A spend limit bounds cost, not damage, and a check cannot repair an effect made before the final work. Effects the harness recognises as irreversible by kind, operation and target draw on the allowance; an unset allowance is zero; the summary counts them.

**9. Every effect is recorded before it happens**, with its author, cause and the decision that allowed it. Changes after an anchor held out of the run's reach are visible, and a replay reproduces the harness's decisions. Replay shows that the rules were followed on the recorded inputs, not that the inputs were true.

**10. No blind repeats.** Run state survives a crash when storage keeps acknowledged writes; one core instance owns a run's record at a time. An effect whose outcome is unknown is reported interrupted, never launched again, never reported done; a resend is safe only under a key the outside system honours.

**11. Guarantees compose.** Limits are carved from the parent's; grants narrow; sensitivity marks join across agents and shared state; one journal and one record serve the whole tree; a child's checks never replace the principal's.

**12. A wrong goal is bounded, visible and contestable.** The harness cannot detect a wrong goal in general. It enforces every bound set, labels a run without checks unverified, lets any agent object at any time (recorded verbatim, listed in the summary, amending nothing by itself), and never accepts a different goal as the original.

**13. The guarantees live in the core.** Every interface reaches agents through the core, in process or through the daemon, under one contract that stays compatible across upgrades; a guarantee built into one interface would not bind another. Every rule of the core has a spec, and the spec becomes laws proven against the core. A law that no wrong program fails is not written.

## Practices

These help current models and are kept while they measurably help; no guarantee depends on them: elicitation (prompt wording, argument repair, provider quirks), step sizing per model, retries (they pay when each attempt has a fair chance and the checks reject wrong work), summaries in long sessions, and routing to the cheapest model that passes. Context (project rules, tool contracts, the remaining budget) keeps its value at every capability.

## Weak and strong models

|Part|Serves|
|---|---|
|Limits, grants, irreversible allowance, stop|both: bounds hold for any model|
|Checks out of reach, sound report, record, no blind repeats|both; worth more as runs get longer and less watched|
|Attention allowance, bounded unobserved commitment, composition|strong models: the gap between output and attention|
|Confinement of programs|strong models: consequences per effect rise|
|Elicitation, step sizing, retries, summaries|weak models|
