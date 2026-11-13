# Philosophy

Eukhe is a harness: the software between a principal and the AI agents that work for that principal. Below: what it guarantees, what it only measures, and the assumptions both rest on.

## Terms

- **Principal**: the person or organisation a run acts for, who answers for it.
- **Agent**: a process acting on model outputs. **Run**: the agent tree started from one request.
- **Effect**: an action an agent submits to the **core**, the part of the harness that decides it (program run, write, message, request, payment). A **consequence** follows outside the core's decisions, such as what a program does once started.
- **Contract**: a run's goal, checks, limits and grants, set through an input no agent or program can write; each term records its setter.
- **Check**: a fixed, capped procedure the harness runs on a snapshot of the work, returning confirmed, refuted or undecided. A held-out check is never shown to the agents it judges.
- **Limit**: a cap on money, tokens, requests, tool calls or time, per run or per account. **Grant**: permission for a kind of effect on a target for a time.
- **Confinement in force**: the operating system holds every program the agents or checks run to its grants, and the record, contract, checks and credentials are out of their reach.
- **Guarantee**: a statement about the core's decisions and record, or a bound a trusted part enforces from them, that holds for every model output and covers what agents do through effects. **Measured property**: an estimate published with method, sample and date.
- **Label**: failed if a check is refuted; else unverified if there is no check or one is undecided; else "checks passed" with qualifiers such as "unconfined"; else verified. No label says the result meets the intent; that is at best measured.

## Values

1. The principal answers for a run. Delegation is worth the accepted work it yields per unit of the principal's attention.
2. The contract is the principal's alone. An agent never sets, widens or relaxes a term; it sets terms only for tasks it starts, inside its own.
3. A report never claims more than the harness knows.
4. First, never traded: no effect whose worst case exceeds the limit left, or outside a grant. Then the checks confirmed. Then cheaper or sooner.
5. A guarantee holds for a model that does not cooperate. Any model's output can be wrong, or steered by what it reads, without dishonesty.
6. An allowed effect is launched once. It is launched again only when the target deduplicates it or answers that the first will never take hold.
7. Permission to read and permission to send are not permission to send what was read.
8. No message is refused or held for a missing term, and nothing is asked before starting. An unset limit takes the principal's standing profile, else the shipped default (never unlimited, never zero), recorded as "shipped default, not set by the principal"; the account ceiling binds all runs. Unset grants are none.

## Assumptions (each with a dated refutation test)

1. Models keep getting more competent through 2029, and principals delegate larger tasks.
2. Unattended runs spend and act unobserved, faster as models improve; cheaper inference does not lower total spend.
3. At least 0.1 % of runs that optimise toward a check pass it by gaming, and the rate does not fall.
4. A model's outputs alone cannot confirm its account of what it did.
5. A principal's hours do not grow; confirming intent gets cheaper more slowly than producing work.
6. Goals admit unintended readings; checks cover part of the intent.
7. Some effects cannot be undone. Processes crash and pause. Resources are shared.
8. Proofs are cheap to check and getting easier to find. Confinement escapes are patched within 90 days.

## Guarantees and what Eukhe does

**Scope.** Guarantees are about the core's decisions and record and cover what agents do through effects; what programs do, only while confinement is in force. *Status:* no confinement yet.

**Limits.** A limit is the metered spend and time the principal puts at risk if the goal, a check or the model is wrong; it is not a forecast and does not bound damage. Every limit has a value and a recorded source before the first effect. Each effect reserves its declared worst case first, so spend passes a limit only when a provider reports more than it declared, which the report shows. One judging of every check, the final answer and the report are reserved first; a limit too small for them is accepted, and the run ends without spending, the report showing the arithmetic. *Status:* today an unset limit is unlimited.

**Sound report.** The report is sound; the result may still be wrong. Facts the harness witnessed are true of its record, the label never exceeds the evidence, and model text is marked as assertion. "Verified" means every check confirmed and no qualifier applies; it confirms those checks only.

**Checks.** Checks run on a copy of the work, out of the agents' reach. A held-out check answers only confirmed or not, a bounded number of times. A proof counts only with checker, axioms and binding fixed.

**Liveness.** While the run's core, or a supervisor watching it, is alive, every wait has an exit, agents cannot deadlock, and a stuck run ends or pauses with its cause shown. Without a supervisor, the report says no such bound holds.

**Attention.** Questions, approvals, notices and the summary are bounded in count and size in advance. With no answer, the declared safe default applies, never a yes. Spend since the last acknowledged summary is bounded; at the bound the run pauses.

**Authority.** Grants start at none and only narrow when passed to a child. A recorded stop allows no new effect in the subtree, and no agent can delay it. Until confinement is in force, grants and stops bound only the effects the core decides, not programs already running.

**Irreversible effects.** An effect outside a snapshot the harness holds is irreversible unless declared read-only, and draws on a count per class and a cumulative money cap only the principal raises. Unconfined program runs count too, as lower bounds.

**Record and once.** Every effect is recorded with its author and cause before it happens; replay reproduces every decision. An effect launches only after the run's current owner durably writes its start, and storage refuses a replaced owner's writes, so it launches at most once without relying on any clock. One of unknown outcome is reported interrupted; its reserved spend stays held.

**Trees and core.** A child's limits are carved from its parent's, its grants are a subset of its parent's, and data it has read keeps its sensitivity mark in all it sends. Every interface reaches agents through one core, whose rules are specified and proven as laws. Objections to the goal are recorded and amend nothing. Prompts carry no guarantee; prompt wording, context management, retries and model routing are practices, kept while measured to help.

## The bet

For one accepted contract of fixed work, the guarantees multiply the work a principal can delegate per decision by

```
M = D0 / D1 = (q + a0 + S_G + S_N) / (q + a1 + h + ρ·S_G + S_N)
  D0, D1: decisions without and with the guarantees    q: on competence failures
  a0, a1: to accept the result without and with the report
  S_G, S_N: on failures the guarantees bound, do not bound
  ρ: share of those a bounded failure still costs    h: decisions the guarantees add
```

M exceeds 1 exactly when D0 exceeds D1: the guarantees remove more decisions, acceptance included, than they add. A growing class of bounded failures raises M only while M stays below one over the share a bounded failure still costs. No assumption above makes M rise as models improve, so no guarantee is claimed to gain value faster than competence. That rise is the bet, measured from every decision recorded with its cause. If by 2028-12-31 measured M does not rise between two model generations 12 months apart or more, on matched tasks with at least 200 accepted contracts each, the bet is false.

---

Definitions, derivations, refutation tests and status per statement: `ledger/ledger.yaml`.
