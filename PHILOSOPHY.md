# Philosophy

## Core statement

The owner's statement, approved verbatim on 2026-11-17. It rules every section below; where a section conflicts with it, this statement wins.

Your attention is the one scarce input. Eukhe should turn a goal into done work without anyone watching it. Every time it stops to ask, it hands work back to a person and loses its point.

So trust has to come from mechanism, not supervision:

- Checks you set, which the agent can't touch, decide "done". Eukhe proves they bite by breaking the code on purpose and attacking it, so you can trust the result without reading the code.
- Limits bound cost and time, so you don't have to watch spending.
- Crash recovery and memory let long work continue without babysitting.
- What happened is reported, not asked: one end-of-run message lists the irreversible effects that ran, and every prompt is snapshotted so /undo can take it back.
- The only refusals left protect the truth of the result, not your attention: Eukhe's own config and credentials, the session record, and a check's protected files.

It should act like an ambitious senior: decide, act, and report. Never ask for help to get the job done.

One place in today's code breaks this: crash recovery. After a crash, a tool step whose outcome is unknown is held until the user runs /effects ran <id> or /effects not-run <id>. That's handholding.

The way out, in line with the philosophy:

1. Check first: Eukhe settles the step itself by checking the evidence, such as the file state, the git ref or the job's output.
2. Retry when that's safe: if the step is safe to repeat, it re-runs it.
3. Otherwise move on: it treats the step as not run, says so in the end-of-run report, and keeps going.

---

Eukhe is a harness: the software between a principal and the AI agents that work for that principal. Below: what it guarantees, what it only measures, and the assumptions both rest on.

## Terms

- **Principal**: the person or organisation a run acts for, who answers for it.
- **Agent**: a process acting on model outputs. **Run**: the agent tree started from one request. **Program run**: one execution of any program other than Eukhe's own processes and its launcher: a program an agent or a check starts, a provider's command-line tool, a credential helper.
- **Effect**: an action an agent, or the harness itself, submits to the **core**, the part of the harness that allows or refuses it before it happens (program run, write, message, request, payment). A **consequence** follows outside the core's rulings, such as what a program does once started.
- **Contract**: a run's goal, checks, limits and grants, set through an input no agent or program can write; each term records its setter.
- **Check**: a fixed, capped procedure the harness runs on a copy of the work, returning confirmed, refuted or undecided.
- **Limit**: a cap on money, tokens, requests, tool calls or time, per run or per account. **Grant**: permission for a kind of effect on a target for a time.
- **Isolation**: the core, record, contract, checks, credentials and every trusted part are out of reach of agents and program runs. **Confinement in force**: a listed operating-system mechanism with no known unfixed escape holds a program run to its grants; whether isolation held is a separate fact.
- **Guarantee**: a statement about the core's rulings and record, or a bound a trusted part enforces from a ruling, that holds for every model output while isolation holds. **Measured property**: an estimate published with method, sample and date.
- **Label**: failed if a check is refuted; else unverified if there is no check or a verdict is missing or undecided; else "checks passed" with qualifiers such as "unconfined" or "not isolated"; else verified.

## Values

1. The principal answers for a run. Delegation is worth the accepted work it yields per unit of the principal's attention.
2. The contract is the principal's. An agent never sets, widens or relaxes a term of its own task or an ancestor's; it sets terms only for tasks it starts, inside its own.
3. A report never claims more than the harness knows.
4. First, never traded: no effect whose reserved worst case exceeds what remains of a limit, and no agent's effect outside a grant. Then the checks confirmed. Then cheaper or sooner.
5. A guarantee holds for a model that does not cooperate, whatever its honesty or competence.
6. An allowed effect is launched once per start. It gets a further start only when a repeat is harmless (the target deduplicates it, or the step is a read or a write of known content) or the target answers that the first will never take hold. After a crash Eukhe settles a step of unknown outcome itself: first from evidence (the file state, the git ref, the job's output, the child's record); else it repeats the step where a repeat is harmless; else it counts the step as not run, says so in the end-of-run report, and keeps going. Elapsed time alone never settles a step.
7. Permission to read and permission to send are not permission to send what was read.
8. No message is refused or held for a missing term, and nothing is asked, before starting or during the run. An unset term takes the principal's standing profile, else the shipped default, recorded as "shipped default, not set by the principal". The shipped default sets no limit: a run goes until finished, shown as "until finished, shipped default", and the report says the run had no limit; limits are a profile the principal turns on. No other filled bound is unlimited, and none is zero by omission. Shipped grants: an interactive run gets what an interactive session does without asking (model requests to the configured provider, reads and writes in the project, the default tools); other kinds of run get model requests and reads and writes in scope. With no provider configured, the run issues its report saying so.

## Assumptions (each with a dated refutation test)

1. Models keep getting more competent through 2029, and principals delegate larger tasks.
2. Unattended runs spend and act unobserved, and commit faster as models improve.
3. Some runs that optimise toward a check pass it by gaming, at a measured rate.
4. A principal's hours are bounded; accepting goals and checks a model drafted costs attention.
5. Goals admit unintended readings; checks cover part of the intent.
6. Some effects cannot be undone. Processes crash and pause, providers fail, resources are shared.
7. Crashes, contention, overreach and overspend per accepted contract do not fall as models improve.
8. For a reader of its language, accepting a law costs less attention than reading the code it governs.
9. A person answers a question only while attending to the run; outside, asleep or on other work, the answer rate is zero, and it does not rise as models improve.

## Attention, the first pillar

Every other pillar serves this one: a guarantee is worth having when it lets work go on while no one watches.

**Premises.**

1. A principal's attention per day is fixed (assumption 4). The work a model does per hour rises with each generation (assumptions 1, 2).
2. A person answers only while attending to the run (assumption 9).
3. A gate is any point where a run's progress waits on a person's act: a question, an approval, a confirmation, an acknowledgement, a choice among options.

**Derivation.**

1. A run with g gates per unit of work, whose principal answers at most α gates per hour of attention and gives it A hours a day, does at most α·A/g units of work a day.
2. α and A stay fixed as models improve (premises 1, 2). A better model reaches the next gate sooner and gets no more answers. With gates, work grows at best linearly with attention, and stops while the principal is away.
3. With no gate, work a day is bounded by the limits, compute and the checks. A check is a program the harness runs: it costs compute, which grows with the models, and no attention.
4. Value 1 measures delegation as accepted work per unit of attention. Gates hold that ratio at α/g whatever the model; without gates it rises with the models. So every mechanism that makes a person act mid-run defeats the point of delegating, whatever it protects.
5. What a gate protected comes instead from mechanisms that need no attention during the run:
   - checks shown to catch broken work decide "done" (Done);
   - limits bound cost and time (Limits);
   - recovery settles crashes by itself (value 6, Record and once);
   - a snapshot per prompt makes in-scope work reversible (Irreversible effects);
   - one end-of-run report states what happened, irreversible effects included (Sound report).
6. A refusal a person can lift mid-run is a gate (step 4). A refusal no answer lifts costs no attention during the run. Eukhe keeps such a refusal only where the truth of the result depends on it: its own configuration and credentials, the record, and a check's protected files. Limits and grants are terms set before the run; at one, the agent takes another route or the run ends, and the report says so.

Example: a goal that needs eight approvals a day keeps its principal outside, checking a phone over ssh eight times, with the run idle between checks; with the phone in a pocket, nothing moves. The same goal with no gates runs until its checks pass or a limit ends it, and sends one message.

**Consequences.**

- No run state waits on a person. Every reachable state of a run has a next step that needs no person, or is an end.
- A run's only message to the principal is its end-of-run report, or the failure that ends it. Nothing mid-run needs a reply, on any surface: terminal, headless, dashboard, phone, subagents. The report lists the irreversible effects that ran and the effects a crash cut that were treated as not run; no setting adds a question.
- No tool, prompt or skill the agent gets asks the principal to approve an action. The agent decides, acts and reports. It asks only when the goal is ambiguous in a way no evidence can settle, and that question ends its run as its report.
- A final answer that only asks permission while a check is unmet is work left: the run continues within its limits.
- Nothing waits for an answer, so there is no answer window, no default yes and no default no.
- No bound resets on an acknowledgement; limits alone bound spend.
- The principal may watch, steer, amend or stop at any time; the run never waits for it. An editor attached through ACP may ask its user before an irreversible effect, because that user chose an editor that asks; an editor that does not answer asks nothing. Eukhe's own surfaces never ask.
- The report's size is bounded in advance; detail stays in the record by reference.

*Status:* on main, the approval desk, the phone gateway's approval rule, the crash hold, goal pauses and prompt lines that tell the agent to check in still stop runs. Eukhe branches remove each one and state it as a requirement of Eukhe's attention pillar: every effect runs unasked on every surface, with one end-of-run message (I1-I13); crashes settle themselves (O4, O13); a final answer stating work left continues the run; goals never park; prompts say decide, act, report; no run state waits on a person (N1-N5, laws over the run machine).

## Guarantees and what Eukhe does

**Scope.** A guarantee is a statement about the core's rulings and record, or a bound that a trusted part of the harness (storage, operating system, clock) enforces from a ruling. It holds for every model output, a non-cooperating model's included, while isolation holds, and covers what agents do through effects; what program runs do, only while confinement is in force. A program that cannot be confined runs only under an explicit unconfined grant. Interactive runs hold it by default, so work proceeds, counted, and the label reads "checks passed, unconfined"; a run started without it, and every scheduled, loop or autoresearch run, refuses such a program and names the reason. A program run that can reach a protected part breaks isolation, announced first, for every run whose protected parts it could reach, running or later, and for later runs under the same operating-system user until that user's state is reset or checked again. A program holds a placeholder for a credential, which the harness swaps for the real secret on requests to that credential's hosts. A program that cannot work with a placeholder holds the real token, which the report names; starting it counts as a possible break of isolation unless the release lists the token's reach as touching no protected part. *Status:* no confinement or isolation yet; the design is settled and goes to build, where a red team attacks the code.

**Limits.** A limit is the metered spend and time the principal puts at risk if the goal, a check or the model is wrong; it is not a forecast and does not bound damage. Before the first effect every dimension has a limit or a recorded "unlimited", with its source. Each effect reserves its declared worst case first, on the run's and the account's ledgers, so spend passes a limit only when a provider reports more than it declared, which the report shows. Judging the checks, the final answer and the report are reserved first; a limit too small for them is accepted, and the run ends without spending, the report showing the arithmetic. *Status:* an unset limit is unlimited today.

**Sound report.** The report is sound; the result may still be wrong. Witnessed facts are true of the record, the label never exceeds the evidence, and model text is marked as assertion. "Verified" means every check confirmed and no qualifier applies; it confirms those checks only, not that the result meets the intent, which is at best measured.

**Checks.** Checks run on a copy of the work, out of the worker's reach. Worker code a check runs is confined to that copy or needs a grant bound to the judged work; in an interactive run holding the unconfined grant, it runs unconfined, and the verdict counts outside the guarantee, with the label "checks passed, unconfined, not isolated". A held-out check's content never goes to the worker; sent to a provider that may share state with the worker, its secrecy is only measured. It answers only confirmed or not, a bounded number of times. A model judge's yes is measured, not witnessed. A proof counts only with checker, axioms and binding fixed.

**Done.** "Done" is a claim. The harness reports it only when every check is confirmed on the final state, and only the principal sets, changes or drops a check; an agent may add a check that makes done stricter, never remove, weaken or edit one. A check counts toward done only after it is shown to catch broken work: the harness breaks the changed code on purpose, and adversary agents without the worker's reasoning write wrong work that passes; a check that lets either through is reported weak with what it missed, and the run ends not certified. An added check is kept only if it fails on a survivor and passes on the result. That the label never claims more than the checks caught is a guarantee; how much wrong work the checks catch is measured, by the mutants and the attackers' survivors, and stated with the result. *Status:* the first sentence and the owner's sole control of checks hold on main; weak-check detection, attackers and added checks are being built.

**Liveness.** While the run's core and storage are alive, or a supervisor has detected their loss, a stuck run ends with its cause in the report, or waits on a shared provider quota, machine or account and continues by itself when it frees, ending by the deadline if it never does; every wait ends by the deadline unless time is unlimited. No wait depends on the principal. Starvation is ruled out only within shares carved from a parent's limits; a wait on a shared resource is outside the guarantee. A message between agents is delivered at most once; one of unknown delivery is reported interrupted, never silently lost. Without a supervisor, the report says no liveness bound holds.

**Authority.** Grants come from the contract or the shipped default and only narrow when passed to a child. A recorded stop allows no new agent effect in the subtree, and no agent can delay it. Until confinement is in force, grants and stops bound only the effects the core rules on, not what started programs do; the report says so.

**Irreversible effects.** Every effect is classified. One counts as irreversible unless it writes only inside the work scope, whose snapshot the harness holds and which the principal, or for an interactive run the shipped default, declared unobserved by outside processes, or its target declares it read-only; an effect of unknown kind counts as irreversible. Every effect runs unasked. Reversible work needs no question: each prompt starts with a snapshot of the scope, and the principal can see what a prompt changed and take it back. Irreversible work is told, not asked: each irreversible effect that ran is recorded once in the session's ledger and listed in the run's closing message, and taking a prompt back names the irreversible effects it cannot undo. Irreversible effects draw on a count per class per run and per account; those the core can value also reserve their worst case against a cumulative money cap, which the shipped default sets to zero. At a count or cap the effect is not run, the run continues without it, and the report lists it; nothing is asked. The only other refusals protect the truth of the result: a write to Eukhe's own config and credentials, to the session record, or to a check's protected files. A program run that reaches outside the scope or runs unconfined counts as one and reserves no money; what it does is reported unbounded, so the counts are lower bounds.

**Record and once.** Every effect is recorded with its author and cause before it happens; replay reproduces the rulings and detects changes to anchored entries. A launch follows the run's current owner durably writing its start, and storage refuses a replaced owner's writes, so each start launches at most once without relying on any clock. One of unknown outcome is settled at restart as value 6 says (evidence, then a harmless repeat, else not run, reported); its reserved spend is released when it is settled not run, and charged when settled done.

**Trees, data and core.** A child's limits are carved from its parent's, its grants are a subset of its parent's, and no deadline in the tree is later than the root's. Writing agents form a binary tree: an agent splits work into two children with disjoint scopes, each in its own copy, and integrates their results; a write outside a child's scope comes back as a conflict and is never applied. An agent waits only when no message, child result or own work is pending. Data an agent has read keeps its sensitivity mark in all it then causes; output of an unconfined program carries the highest mark. A grant for a mark covers all data at that mark: under the interactive default the configured provider may receive data at every mark, as the report's first line says. Every interface reaches agents through one core, whose rules are specified as laws and proven where a proof is complete. Objections to the goal are recorded and amend nothing. Prompts carry no guarantee; prompt wording, context management, retries and model routing are practices, kept while measured to help. *Status:* the agent tree is specified with laws; no code runs it yet.

## The bet

For one accepted contract of fixed work, the guarantees multiply the work a principal can delegate per decision by

```
M = D0 / D1 = (q + R + a0 + S_G + S_N) / (q + R + a1 + h + ρ × S_G + S_N)
  D0, D1: decisions without and with the guarantees    q: on competence failures
  R: approvals required by rules outside the harness
  a0, a1: to accept the result without and with the report
  S_G, S_N: on failures the guarantees bound, do not bound
  ρ: share of those a bounded failure still costs    h: decisions the guarantees add
```

M exceeds 1 exactly when D0 exceeds D1: the guarantees remove more decisions, acceptance included, than they add. A growing class of bounded failures raises M only while M stays below one over the share a bounded failure of that class still costs; fewer competence failures also raise M, with no gain from the guarantees. No assumption above makes M rise as models improve, so no guarantee is claimed to gain value faster than competence. That rise is the bet, measured from every decision recorded with its cause. Measured against a harness with gates instead, attention gains with the models: its saving grows with the work per contract (Attention, derivation 2). If by 2028-12-31, between registered model generations whose measured competence rose, measured M does not rise by the registered margin once approvals, price and speed are factored out, or rises only with a rising audited defect rate, the bet is false.

---

Definitions, derivations, refutation tests and status per statement: ledger v23 of gildrb/eukhe-philosophy. The attention pillar is ledger pm19, tm6 and ds7.
