# Philosophy

Eukhe is a harness: software between a principal and a run's agents. Ids cite `ledger/ledger.yaml` (v8), holding derivations, falsifiers and further conditions.

## Definitions

- **Principal**: the person or organisation a run acts for, who answers for it. **Delegate**: a person or software outside the run, named by the principal with recorded bounds (def01, def19a).
- **Agent**: a process acting on model outputs. **Run**: the tree of agents from one request (def02).
- **Effect**: an action an agent submits to the **core**, the harness part deciding it (program run, write, request, payment, new agent). **Consequence**: what follows outside the core's decisions, such as a running program's acts (def03, def04).
- **Contract**: a run's goal, checks, limits and grants, each naming its setter, set on the **principal channel**: an authenticated input no agent or program can write to (def07, def19).
- **Check**: a capped procedure, fixed before it judges, that the harness runs on a work snapshot; returns confirmed, refuted or undecided. Kinds: command, held-out command, judge (a model blind to the **worker**'s context; worker: the agents judged), law proof (def05).
- **Limit**: a cap on money (metered units times a recorded price), tokens, requests, tool calls or time, per run or per account. **Grant**: which effects are allowed, on what, for how long (def06, def06a).
- **Trusted base**: parts a guarantee assumes correct: storage, clocks, provider usage reports, tool contracts, operating system, toolchain, code carrying out decisions (def14).
- **Confinement**: the operating system holds each program agents or checks run to its grants. **Isolation**: record, contract, checks, ledgers and credentials are beyond agents' and programs' reach (de20, de21).
- **Guarantee**: a statement about the core's decisions and record, or a bound a trusted-base part enforces from them, that holds against agents acting through effects, for every model output, relative to the trusted base. **Measured property**: an estimate published with method, sample and date (def08).
- **Witnessed fact**: computed by the harness from its record. **Assertion**: produced by a model or program (def09).
- **Label**: failed if a check is refuted; else unverified if there is none or one is undecided; else "checks passed" with qualifiers, such as unconfined (confinement or isolation failed); else verified. "Verified" confirms those checks only (def10a, def29a).
- **Competence** (c): correct work at fixed wall-clock time (def12).
- **Decision**: an act on the principal channel. **Attention**: the principal's own time deciding or reading (def11).

## Assumptions

Values:

1. The principal answers for a run; delegation is worth accepted work per unit of attention (ax01).
2. Only the principal sets, widens or relaxes a term; an agent sets terms only for tasks it starts, inside its own (ax02).
3. A report never claims more than the harness knows (ax03).
4. Never traded: no effect whose reserved worst case exceeds the limit left or lies outside a grant; nothing false reported. Objective: checks confirmed; the run then ends, unless autoresearch is asked. Tie-break: cheaper (ax04).
5. A guarantee holds for a model that does not cooperate (ax06); any output can be wrong or steered (pr17).
6. An allowed effect authorises one launch (ax07).
7. Read and send grants do not grant sending what was read (ax09).

Bets; each id has a dated falsifier:

1. Competence rises through 2029 (pr01); scope per contract grows too (pr18).
2. Unattended runs spend unobserved (pr02a), faster with capability (pr02c); total spend does not fall with price (pr02b).
3. At least 0.1% of runs optimising toward a check game it (pr03a); the rate does not fall (pr03b).
4. A model's outputs cannot confirm its report (pr04); goals admit unintended readings; checks cover part of the intent (pr06).
5. A principal's hours do not grow (pr05); confirming intent cheapens slower than producing work (pr10).
6. Some effects are permanent (pr07); processes crash (pr08); resources are shared (pr09); clients upgrade apart (pr19); effects do more as capability rises (pr13).
7. Structural failures per contract do not fall (pr16); bounding them saves decisions net (pr14).
8. Confinement escapes are patched within 90 days (pr15).
9. Proofs are cheap to check (pr11a), easier to find (pr11b), cheaper to accept than code (pr11c).

## Statements

**1. Scope** (th19). Guarantees hold against the programs agents run, and worker code in checks, only while isolation holds and a listed mechanism confines them. A model request running provider-side tools is unconfined. Fit to intent is at best measured (th02). *Does:* reports each program's mechanism and any breach. *Status:* no confinement yet; isolation partial.

**2. Multiplier** (th12). For one accepted contract of fixed work, count decisions without guarantees (D0) and with (D1):

```
M = D0 / D1 = (q + a0 + S_G + S_N) / (q + a1 + h + k + ρ S_G + S_N)
```

q: decisions on competence failures. a0, a1: accepting the result, without and with. S_G, S_N: structural failures the guarantees bound, and do not. ρ < 1: share of decisions a bounded failure still costs. h: demands the harness makes. k: decisions setting terms. Delegates count in every term.

Guarantees multiply work delegable per decision by M. M > 1 exactly when h + k + a1 < (1 − ρ) S_G + a0 (pr14). A growing bounded class raises M only while M < 1/ρ. Whether M rises with competence is measured. *Does:* records each decision's cause (de27).

**3. Limits** (th03, de28, def15). A limit is the metered spend and time at risk if goal, check or model is wrong; not a forecast, not a bound on damage. *Does:*
- Each dimension (run and account) and the attention allowance names its setter: set or declared unlimited on the principal channel, or copied from a standing profile a person adopted.
- An unset dimension is zero, recorded unset and listed in the report (today: unlimited). No model or agent text enters a limit.
- A limit below the floor (one minimal request, final-answer reserve, one judging of every check) is accepted; the run ends at once, spends nothing, and reports the arithmetic.
- Effects, checks and the final answer reserve their declared worst case first (de01, de22); accounts have one ledger (th20).
- Spend passes a limit only by a provider-reported overrun, shown.

**4. Sound report** (th04, th18). Within scope, witnessed facts match the record, labels never exceed the evidence, assertions are marked. *Does:* a bounded summary listing each check's kind, drafter, acceptor and times judged (def10).

**5. Checks** (th05, th24c, th25c, th14). *Does:* runs checks out of the worker's reach, on a work copy. Held-out checks stay hidden from the worker and return only confirmed or not, a bounded number of times. Judges see only the principal's words and observed evidence. Proofs need checker, axioms and binding fixed.

**6. Attention** (th06, de09, de25, th21). *Does:* bounds questions, approvals and notices in count and size; no answer means the safe default, never yes. Bounds commitment since the last acknowledged summary; at the bound, runs park (pause, cause logged). Parks end within a bound, except one awaiting the principal under unlimited time.

**7. Authority** (th07, th11). *Does:* grants start at none, narrowing when passed down; child limits are carved from the parent's; a recorded stop allows no new effect in the subtree. Until confinement, both bound decided effects, not running programs.

**8. Irreversible** (th08, th26c, th28c). *Does:* an effect outside a harness-held snapshot, unless declared read-only, draws on a count per class and a money cap; so do unconfined runs unless granted (counts then lower bounds).

**9. Data** (de12). *Does:* marks data by source, private by default; an agent that read it marks all it emits; marked data goes only where granted. Covert channels are measured.

**10. Record** (th09, th10). *Does:* records each effect beforehand; replay detects alteration. Launches each effect at most once; an unknown outcome is reported interrupted, resent only as value 6 allows.

**11. Wrong goal** (th15, de14). *Does:* records agents' objections verbatim, amending nothing.

**12. Core** (th16, th13, de15). *Does:* routes every interface through the core; rests no guarantee on prompts; proves core rules as laws.

## Scaling

Value: effect on M as c rises (def20).

- **SUPERLINEAR**: none; no premise has h, k and ρ S_G grow slower than a bounded class.
- **LINEAR** in failures per contract of the class bounded (S_G): 3, 5, 7-10; in a1 as scope grows: 4; in h as output grows: 6; in reach on a wrong goal: 11; in runs per account: th20.
- **CONSTANT**: 1, 2, 12, values, de25, de28.
- If competence stalls (pr01), all are CONSTANT.

## Practices

Kept while measured to help (def18). FALLS: elicitation per model (pc01, pc05, pr12). CONSTANT: context (pc02), retries (pc03), routing (de18).
