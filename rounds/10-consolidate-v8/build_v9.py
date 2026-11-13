import yaml, os
R = os.path.expanduser('~/work/eukhe-philosophy')

def S(id, tag, text, deps=None, **kw):
    d = {'id': id, 'tag': tag, 'text': ' '.join(text.split())}
    if deps:
        d['deps'] = deps
    for k, v in kw.items():
        if isinstance(v, str):
            v = ' '.join(v.split())
        d[k] = v
    return d

def sc(cls, of, arg):
    return {'class': cls, 'of': ' '.join(of.split()), 'argument': ' '.join(arg.split())}

ST = []
A = ST.append

# ---------------------------------------------------------------- definitions
A(S('df1', 'DEFINITION', """Principal: the person, or the organisation acting through persons, for whom a run acts and who
answers for it. Delegate: a person or software outside the run, never an agent of the run or a program it runs, that the
principal names with the kinds of decision it may take and cumulative bounds per run and per account; its decisions are
recorded as a delegate's, software with its model if any.""", frm=['def01', 'def19a']))
A(S('df2', 'DEFINITION', """Agent: a process that acts on a model's outputs. Run: the tree of agents started from one request
of a principal, with everything they start. Effect: an action an agent submits to the core and the core decides (a program
run, a file write, a message, a network or model request, a payment, starting an agent). Consequence: what follows from an
effect outside the core's decisions, including what a program does after it starts. Harness: the software between a principal
and a run's agents; core: the part of it that decides effects. Program run: one execution of a program an agent starts; 'run'
alone always means the tree.""", frm=['def02', 'def03', 'def04']))
A(S('df3', 'DEFINITION', """Principal channel: an input path the harness authenticates as the principal's or a delegate's,
which no agent and no program an agent runs can write. Contract: a run's goal, checks, limits and grants, and the declared
contracts of the tools and providers it may use; each term is recorded with its setter (a person of the principal, a delegate,
or 'shipped default') and digest, and only terms set on the principal channel or filled under va8 count. Stops, revocations
and approvals likewise count only when they arrive on the principal channel; an agent's message is never one. A contract
changes only by an amendment on the principal channel, recorded with its author, time and the terms it changes.""",
          frm=['def07', 'def19', 'def07a', 'ax07', 'def25a']))
A(S('df4', 'DEFINITION', """Work state: a snapshot the harness takes of the files in the contract's scope, identified by a
digest. Judging point: a moment the harness takes a work state and submits it to the checks (when the root agent claims done,
or at points the contract fixes). Final work state: the work state of the last judging point, or in autoresearch the last kept
one. Check: a procedure fixed with its environment (harness-built, identified by digest) before it judges, with a spend and
time cap, that the harness runs on a work state; it returns confirmed, refuted or undecided (undecided also when it passes its
cap). Kinds: command; held-out command (its content is never sent to the worker); judge (a model request sent only the
principal's words and evidence); proof (a law check, df10). Worker: the agents whose work a check judges. Gaming: passing a
check by a means that defeats the purpose recorded for it, or the goal's where none is recorded; an unforeseen means that
meets that purpose is not gaming.""", frm=['def05', 'def13']))
A(S('df5', 'DEFINITION', """Limit: a cap on a run's or an account's spend in money (metered units times a price table recorded
in the contract, not the provider's invoice), tokens, model requests or tool calls, or on its time (a deadline, passed once the
harness clock plus its stated error reaches it). Allowance: a counted limit on demands or effects (attention: demands and
summary size; irreversible effects; unobserved commitment; held-out returns per check digest). Account: limits above runs, per principal and period. Provider quota: a limit a provider sets,
outside the principal's control. Grant: a permission to cause a kind of effect on a target for a time. Standing profile:
limits per kind of run (interactive, scheduled, loop, autoresearch), and the default sensitivity mark, that a person of the
principal records on the principal channel, identified by digest. Shipped default: the standing profile and account ceiling
Eukhe ships, with no unlimited and no zero value and the mark private; a value taken from it is recorded as 'shipped default,
not set by the principal'.""", frm=['def06', 'def06a', 'def15']))
A(S('df6', 'DEFINITION', """Trusted base: the parts a guarantee assumes correct and the harness does not check at run time,
listed per release with each marked proven, tested or trusted: storage that keeps acknowledged writes and accepts writes for a
run or a ledger only from its one current owner (a core instance), refusing a superseded owner's; the hash function and the
anchor store of the record; the principal channel's authentication; the harness clock, within a stated bound of true time,
used for deadlines and for the time bounds of stops, parks and notices; providers' reports of usage and of the model served,
and their declarations (provider-side
execution, state kept across requests); tools' declared contracts; the operating system and its confinement; the daemon's
supervisor; the core's toolchain and a law check's closure (df10); the code that carries out decisions or gathers their
facts.""", frm=['def14', 'def14a', 'def25a']))
A(S('df7', 'DEFINITION', """Guarantee: a statement about the core's decisions and record, or a bound that a trusted-base part
enforces from such a decision, that holds for every sequence of model outputs, relative to the trusted base. Measured property:
an estimate stated with its method, sample, population, date, and whether the measured model could tell measurement from
production. Practice: a feature whose benefit depends on the model in use. Guidance: harness content that acts only through a
model's input.""", frm=['def08', 'def18', 'def12a']))
A(S('df8', 'DEFINITION', """Witnessed fact: a fact the harness computed from its own record (an effect it decided, a spend, a
stop, a check's verdict on a digest); a provider's report is recorded as relayed, not witnessed. Assertion: content a model
wrote or a program an agent ran produced. Report: what the principal receives when a run ends: a summary whose size the
principal bounds, with references into the record. Label, from the verdicts of the principal's checks on the final work
state under the contract version then in force (later amendments are reported): failed if any is refuted; else unverified if
there is none or any is undecided; else 'checks passed' with each qualifier that applies (unconfined, df9; process flagged by
a named reviewer model; checks amended by a software delegate); else verified.""", frm=['def09', 'def10', 'def10a']))
A(S('df9', 'DEFINITION', """Confinement: the operating system holds a program to what its grants allow it to read, write and
send. Isolation: the core, the record and its anchors, the contract and its checks, the ledgers, the principal channel, the
credentials and every trusted-base part running on the machine are out of reach of agents and of every program they run. Listed mechanism: a confinement mechanism and version on the release's
list, with its known escape classes. Confinement in force for a run: isolation held, and every program run, check code
included, ran under a listed mechanism with no known escape as of the report's date, and no model request executed tools or
code on the provider's side.""", frm=['def29a', 'def21b']))
A(S('df10', 'DEFINITION', """Law: a statement of what a program must do, checked by a machine proof. Law check: a check whose
evidence is a proof of a law about the worker's product; its closure (checker and version, allowed axioms, and the mechanism
that binds the proven term to the delivered one) is fixed in the contract; with a binding mechanism not on the trusted-base
list, the check's strength is measured. Good law: one whose statement the principal accepts as the requirement and that
rejects a stated set of wrong programs not produced by its drafter; the share it rejects is measured and reported with it.""",
          frm=['def17', 'def16']))
A(S('df11', 'DEFINITION', """Competence (c): correct work at fixed wall-clock time, best over token budgets up to a stated,
dated cap, including the length of task completed unattended at fixed success; not price. Decision: one act on the principal
channel by the principal or a delegate. Attention: the principal's own time spent deciding or reading to accept a result.
Unattended: a stretch of a run with no decision.""", frm=['def11', 'def12']))
A(S('df12', 'DEFINITION', """Sensitivity mark: a tag on data saying where it may go (secret, private, public). Snapshot: a copy
of the whole scope the harness holds, taken before the first effect that can write in it and kept until the report is
accepted. Irreversible effect: one that may have a consequence no later effect can undo.""", frm=['def17', 'th08']))
A(S('df13', 'DEFINITION', """Scaling class of a statement: how its effect on M (tm12) changes as competence rises. FALLS:
decreases. CONSTANT: independent of competence. LINEAR: may raise M by a factor that does not grow with competence.
SUPERLINEAR: raises M more as competence rises; a statement carries it only if a premise of this ledger delivers that rise. No
premise does (bet). Scaling fields use tm12's terms without listing tm12 as a dependency.""", frm=['def20']))

# ---------------------------------------------------------------- values
A(S('va1', 'AXIOM', """The principal answers for what a run does. Delegation is worth the accepted work it yields per unit of
the principal's attention, and Eukhe exists to make that worth reachable for unattended runs: a property shown necessary for
that is a requirement on Eukhe. Where a statement names a mechanism, it is one sufficient choice; another that meets the same
property may replace it.""", frm=['ax01', 'ax08'],
          scaling=sc('CONSTANT', 'nothing that grows with competence', 'A chosen value, the same for every model.')))
A(S('va2', 'AXIOM', """The contract is the principal's alone. No agent of the run, and no program it runs, sets, widens or
relaxes a term of its own task or of an ancestor's; a delegate decides only within the bounds the principal recorded. An agent
may set terms for a task it starts, only inside its own; they add obligations and replace none the principal set, and the
report names their author.""", frm=['ax02', 'def07a'],
          scaling=sc('CONSTANT', 'nothing that grows with competence', 'A chosen value, the same for every model.')))
A(S('va3', 'AXIOM', """A report never claims more than the harness knows, and claims nothing false relative to the trusted
base it names.""", frm=['ax03', 'ax04'],
          scaling=sc('CONSTANT', 'nothing that grows with competence', 'A chosen value, the same for every model.')))
A(S('va4', 'AXIOM', """Order of ends. (1) Never traded: no effect whose reserved worst case exceeds what remains of a limit, or
outside a grant. (2) Objective: the principal's checks confirmed; the run ends at the first judging point where all are,
unless the contract asks to keep improving until a limit or a stop. (3) Tie-break: among runs equal on (1) and (2), one no
worse in any spend dimension or end time and better in one. A limit is the principal's own trade between the chance of (2) and
its cost: within the limits the harness does not lower the chance of (2) to save spend unless the contract says so.""",
          frm=['ax04', 'ax04a'],
          scaling=sc('CONSTANT', 'nothing that grows with competence', 'A chosen order, the same for every model.')))
A(S('va5', 'AXIOM', """Eukhe calls a property a guarantee only if it meets df7: it holds for every model output, including the
outputs of a model that does not cooperate, because at every level of competence a model's output can be wrong, or steered by
what it reads, without any dishonesty. Anything that depends on a model's honesty or competence is a measured property or an
assertion. The principles hold guarantees and measured properties; practices are kept apart.""",
          frm=['ax06', 'ax05', 'pr17'],
          scaling=sc('CONSTANT', 'nothing that grows with competence', 'A criterion for what may be called a guarantee.')))
A(S('va6', 'AXIOM', """An allowed effect authorises one launch. A recorded effect is launched again only when the target's
declared contract makes a second launch harmless (it deduplicates by a key) or the target has answered, by a means its
contract declares authoritative, that the first will never take hold. Elapsed time alone never makes a relaunch safe.""",
          frm=['ax07'],
          scaling=sc('CONSTANT', 'nothing that grows with competence', 'A chosen rule for when a relaunch is safe; its value grows only through tm10.')))
A(S('va7', 'AXIOM', """The principal bounds where data goes, not only which effects occur: a grant to read and a grant to send
are not together a grant to send what was read.""", frm=['ax09'],
          scaling=sc('CONSTANT', 'nothing that grows with competence', 'A chosen value, the same for every model.')))
A(S('va8', 'AXIOM', """The principal's flow comes first: Eukhe never refuses or holds a principal's message for a missing term
and asks nothing before starting. A spend or time limit, an allowance other than the irreversible one, or the default
sensitivity mark, left unset by the principal, is filled from the principal's standing profile or else the shipped default and
recorded as filled; a limit is never unlimited and never zero by omission. Grants and the irreversible allowance are
authority, not budget: unset, they are none.""",
          frm=['owner decision D1 = 1f', 'def15', 'de28'],
          scaling=sc('CONSTANT', 'attention per message, not competence', 'A chosen rule; it saves a fixed amount of attention per message whatever the model.')))

# ---------------------------------------------------------------- premises
A(S('pm1', 'PREMISE', """Competence keeps rising through 2029, including the length of task completed unattended at fixed
success, and the scope a principal delegates per accepted contract grows with it, widened only so far that competence
failures needing the principal's decision per accepted contract do not rise.""",
          frm=['pr01', 'pr18'],
          falsifier="""(a) For 12 consecutive months before 2029-11, on a held-out task set refreshed yearly with contamination
controls, either correct work at fixed wall-clock time does not improve on the frontier, or the task length completed
unattended at 80 % success does not grow. (b) From 2026 to 2028, among principals whose agents' competence rose, median work per accepted contract stays
flat, or audited competence failures needing a principal decision per accepted contract rise.""",
          scaling=sc('CONSTANT', 'competence (it states the trend itself)', 'Its role does not change with competence; only its truth does.')))
A(S('pm2', 'PREMISE', """An unattended run commits spend and effects that its principal does not observe as they happen. At a
fixed price table and parallelism, the rate of that commitment, and what one effect does (work inside one program run or
request), rise with competence; a rise driven by falling unit prices is a price effect, not competence. Total spend on
delegated work does not fall as unit prices fall.""",
          frm=['pr02a', 'pr02c', 'pr02b', 'pr13'],
          falsifier="""(a) In production, principals observe every effect before the next for most runs. (b) On a fixed task set
at a fixed price table, metered spend plus decided effects per run-hour, or files changed, bytes sent, and processes and
network requests per program run or request, are flat across model generations whose competence rose, 2026-2028. (c) Spend
per delegated project falls in step with unit prices, 2026-2028.""",
          scaling=sc('LINEAR', 'competence at fixed prices', 'The rate of unobserved commitment grows with competence; under a stall it is flat.')))
A(S('pm3', 'PREMISE', """Among runs in which agents optimise toward a check, at least 0.1 % pass it by gaming, and the rate per
check does not fall as competence rises.""", frm=['pr03a', 'pr03b'],
          falsifier="""For 12 months, blind audits corrected by recall (measured on seeded gaming and on adaptive red-team gaming
by the strongest available model, refreshed each generation) give a rate under 0.1 %, a low rate while red-team gaming rises not
counting; or the rate falls with each generation 2026-2028 while red-team gaming does not rise.""",
          scaling=sc('CONSTANT', 'competence', 'A floor on gaming at every level; statements citing it carry any growth.')))
A(S('pm4', 'PREMISE', """From a model's outputs alone, without a record of its effects made independently of the model, no
principal can confirm that its report matches what it did.""", frm=['pr04'],
          falsifier="A method that certifies per output, in production, that a model's report matches what it did is adopted by 2029.",
          scaling=sc('CONSTANT', 'competence', 'Holds for honest and dishonest models alike; reports grow longer with competence, not more checkable.')))
A(S('pm5', 'PREMISE', """The hours a principal gives to deciding and reading do not grow with competence, and producing work
gets cheaper faster than the principal's confirming that a goal and its checks capture what is wanted; models may draft goals,
checks and laws, but accepting them costs the principal attention.""", frm=['pr05', 'pr10'],
          falsifier="""Principals' hours spent deciding and reading on delegated work grow, 2026-2028; or specification and
review time per delegated task falls as fast as production time.""",
          scaling=sc('CONSTANT', 'competence', 'A bound on the principal that does not move with competence; output against it grows through pm1.')))
A(S('pm6', 'PREMISE', """A goal stated in natural language admits readings the principal did not intend, and checks cover only
part of what the principal wants.""", frm=['pr06'],
          falsifier="Runs whose checks all pass are judged by their principals to miss the intent at a rate near zero.",
          scaling=sc('CONSTANT', 'competence', 'A property of language and of partial checks, not of the model.')))
A(S('pm7', 'PREMISE', """Some effects have consequences no later effect can undo (data sent out, payments, messages read by
people, deletions without a copy).""", frm=['pr07'],
          falsifier="An audit of a year of production effects finds every send, payment, message read and deletion undone with no remaining consequence.",
          scaling=sc('CONSTANT', 'nothing that grows with competence', 'A fact about the world.')))
A(S('pm8', 'PREMISE', """Processes crash, machines restart, processes are paused, and providers fail; a run lasting hours or
days meets such failures, and process-hours per accepted contract (summed over the run's processes, its owning core included)
do not fall as competence rises.""", frm=['pr08', 'pr16'],
          falsifier="""Over a year of production runs longer than 8 hours the measured rate of crashes, restarts, pauses and
provider failures per process-hour is zero; or process-hours per accepted contract fall, 2026-2028.""",
          scaling=sc('CONSTANT', 'process-hours, not competence', 'Failures arrive per process-hour whatever the model.')))
A(S('pm9', 'PREMISE', """Resources are shared among runs and agents (an organisation's money, a provider's rate limits, a
subscription's quota, a machine, stores and models), and demand for them rises with competence.""", frm=['pr09'],
          falsifier="Contention for provider quotas disappears for multi-agent work by 2029.",
          scaling=sc('LINEAR', 'runs per account', 'Demand grows with what agents can do; no premise makes contention per contract rise faster.')))
A(S('pm10', 'PREMISE', """For proofs in the supported languages whose check fits the check's cap, checking costs little
compared with finding the proof; models get better at finding proofs for agent-written code of ordinary size; and at an equal
rate of accepting inadequate requirements, accepting a law statement costs the principal less attention than accepting the
same work by reading it or its tests.""",
          frm=['pr11a', 'pr11b', 'pr11c'],
          falsifier="""Per release, the median ratio of kernel-check cost to proof-search cost exceeds 0.1; or machine-checked
proofs stay impractical for agent-written code of ordinary size through 2029; or, on the same tasks 2026-2028, review time per
accepted law exceeds review time of the code it governs, or inadequate laws are accepted more often than inadequate code.""",
          scaling=sc('LINEAR', 'competence (proof finding)', 'Proof finding improves with competence; checking cost does not move.')))
A(S('pm11', 'PREMISE', """Escapes from listed confinement and isolation mechanisms are patched within 90 days of
disclosure.""", frm=['pr15'],
          falsifier="An escape in a listed class stays unpatched in a listed mechanism for more than 90 days after disclosure.",
          scaling=sc('CONSTANT', 'nothing that grows with competence', 'A claim about patching practice; more capable agents may find more escapes, which the measured escape rate reports.')))
A(S('pm12', 'PREMISE', """Per accepted contract, incidents of each structural failure class do not fall as competence rises:
crashes and provider failures arrive per process-hour (pm8), contention per use of shared resources (pm9), and the rate of
overreach and overspend per chance (an effect submitted outside or near a grant or limit) falls no faster than chances per
contract grow with scope (pm1).""", frm=['pr16'], deps=['pm1', 'pm8', 'pm9'],
          falsifier="""From 2026 to 2028, while competence rises, audited crash, provider-failure or contention incidents per
accepted contract fall, or the audited overreach or overspend rate per chance falls faster than chances per contract grow. A
falsified class voids only the labels citing it.""",
          scaling=sc('CONSTANT', 'competence via scope', 'States that S_G does not fall; it bounds nothing itself.')))
A(S('pm13', 'PREMISE', """A bounded incident costs the principal fewer decisions than the same incident unbounded (rho < 1 per
class), and what the guarantees add stays below what they remove, acceptance attention included: h + a1 < (1 - rho) S_G + a0
(tm12). Approvals required by a rule outside the harness and declared in the contract count in both arms, not in h.""",
          frm=['pr14', 'k folded into h'],
          falsifier="""Over a year of production runs, for a class, measured decisions per bounded incident exceed those per
unbounded incident, or measured h plus acceptance attention with the report exceeds the decisions removed plus acceptance
attention without it.""",
          scaling=sc('CONSTANT', 'competence via the terms of tm12', 'States the condition M > 1, not a trend.')))
A(S('pm15', 'PREMISE', """Products that embed the core, and clients of its daemon, upgrade on their own schedules.""",
          frm=['pr19'],
          falsifier="Every embedding product and client in use runs the same core version as the daemon it talks to.",
          scaling=sc('CONSTANT', 'nothing that grows with competence', 'A fact about deployment.')))
A(S('pm14', 'PREMISE', """The marginal effect of elicitation (phrasing, per-model adaptation) on a capable model's success
falls as competence rises.""", frm=['pr12'],
          falsifier="""On a task set refreshed each generation and calibrated to about 50 % unelicited success, the share of
errors elicitation removes does not fall across generations whose competence rose, 2026-2028, or still exceeds 10 % for
frontier models in 2029.""",
          scaling=sc('FALLS', 'competence', 'The premise behind the FALLS label of elicitation.')))

# ---------------------------------------------------------------- theorems
A(S('tm1', 'THEOREM', """Scope of every guarantee. (a) The harness guarantees statements about its own decisions and record,
and bounds on consequences only where a trusted-base part enforces them from its decisions; whether a result meets the intent,
and what a program does inside its bounds, are at best measured. (b) Guarantees hold for what agents do through effects; for
what agents' processes and the programs they run do otherwise, and for worker code that checks run, only while confinement is
in force (df9). A model request whose provider executes tools or code on its side counts as an unconfined program run. (c)
Guidance yields no guarantee. (d) A guarantee binds an interface only if that interface reaches agents through the core.""",
          deps=['df2', 'df6', 'df7', 'df9', 'va5'], frm=['th02', 'th19', 'th13', 'th16'],
          derivation="""1. A guarantee holds for every model output (df7, va5). 2. The core decides effects; consequences follow
outside its decisions (df2); so what holds for every output is a statement about decisions and record, or a bound that a
trusted-base part enforces from a decision (df6, df7); intent and a program's internal behaviour are neither, so at best
measured (df7). 3. What an agent submits as an effect is decided by the core, so guarantees bind it (df2); what a process does
without submitting it, or what a program does once started, is bounded only by confinement, and the harness's own state stays
intact only by isolation (df9, df6). 4. A provider executing tools on its side runs a program outside any listed mechanism
(df9). 5. Guidance acts only through the model's input, whose effect is not the same for every output (df7, va5). 6. A rule
enforced in the core is absent from any path that bypasses the core.""",
          scaling=sc('CONSTANT', 'nothing that grows with competence', 'A boundary; it fixes what the others may claim.')))
A(S('tm2', 'THEOREM', """Limits. A limit fixes before the run the metered spend and time the principal puts at risk if the
goal, a check or the model is wrong; it is neither a forecast of cost nor a bound on damage or on costs the harness does not
meter. So every spend and time dimension of a run and of its account has a value before the first effect (va8); each ledger
has one owner fenced by storage, and so does each ledger of an allowance; every metered spend of the run, the harness's own included, reserves its declared worst case
on the run's and the account's ledgers by an acknowledged write before it starts, and an effect with no declared worst case in
a set dimension is refused; the reserved total never exceeds a limit, and metered spend passes a spend limit only where a
provider or tool reports more than its declared maximum, an overrun the report shows. The reservation of a launched effect is
released only when its usage report arrives or its target answers authoritatively (va6); a takeover releases only the old
owner's reservations with no recorded start, and one held without end is listed in the report.""",
          deps=['va1', 'va3', 'va4', 'va5', 'va6', 'va8', 'pm2', 'pm5', 'pm6', 'pm8', 'pm9', 'df5', 'df6', 'df8', 'tm10'],
          frm=['th03', 'th20', 'th29c', 'de31d', 'def06'],
          derivation="""1. Unattended runs commit spend unobserved, faster with competence, and total spend does not fall with
price (pm2), at a rate the principal's hours cannot follow (pm5); goals and checks can be wrong (pm6) and outputs can be wrong
(va5); so the principal, who answers for the run (va1), needs the amount at risk fixed before it. 2. va4(1) bounds effects by
what remains of a limit; it binds only a dimension that has a value, and va8 gives every dimension one. 3. Runs share money and quotas (pm9), so limits exist above runs too; two
owners of one ledger could each grant the last unit, so storage fences each ledger, of a limit or an allowance, to one owner (df6). 4. To keep va4(1) for
effects in flight, the bound is applied to the declared worst case before launch, by a write storage keeps (df6); an effect
that declares none could be unbounded (va5), so va4(1) cannot admit it; a limit caps all of the run's metered spend (df5), so
the harness's own requests reserve the same way. 5. A provider or tool reporting more
than its declared maximum is a trusted-base deviation (df6), a witnessed overrun (df8) the report must show (va3). 6. Owners
change after crashes and pauses (pm8); an effect that has launched may still bill until its usage report or an authoritative
answer (va6) settles it, so releasing its reservation earlier would let new reservations exceed the limit; a reservation
with no recorded start can launch nothing after the takeover (tm10), so releasing it is safe and
keeps other runs from starving (pm9); a reservation that never settles is a fact the report owes (va3).""",
          scaling=sc('LINEAR', 'overspend incidents per accepted contract (S_G)', 'Moves overspend into S_G; no premise makes that class rise per contract faster than h.')))
A(S('tm3', 'THEOREM', """Within tm1's scope, the harness promises that the report is sound, not that the result is right:
every witnessed fact is true of the record, the label never exceeds the evidence, and assertions are marked. So 'verified'
confirms the principal's checks only, and the principal answers for their adequacy. Because a worker that sees verdicts may
adapt to them, which the harness cannot rule out, the report states per check the judgings and each verdict's count, as a
lower bound on selection where the worker can run the check itself.""",
          deps=['tm1', 'va1', 'va2', 'va3', 'va5', 'pm3', 'pm4', 'pm6', 'df8'], frm=['th04', 'th17', 'th18'],
          derivation="""1. What the harness knows is its record (df8); va3 bounds the report to it. 2. A model's report cannot be
confirmed from its outputs (pm4), so model content is marked as assertion. 3. Checks cover part of the intent (pm6) and can be
gamed (pm3); so a label computed from verdicts claims those verdicts, not the result's fitness. 4. The principal answers for
the run (va1) and the contract is the principal's alone (va2), so the principal answers for the checks' adequacy. 5. A worker
may adapt to verdicts it sees (pm3, va5); the judgings the harness ran are witnessed, those the worker ran itself are not, so the
count is stated, as a lower bound where the worker can run the check (va3).""",
          scaling=sc('LINEAR', 'acceptance attention a1 against a0 as scope grows', 'A sound report lowers a1; no premise gives a0 - a1 a growth faster than D1.')))
A(S('tm4', 'THEOREM', """Checks. Within tm1's scope, a check's definition, environment and verdict are out of the worker's
reach: it runs on a copy of the judged work state, its writes reach no later work state and nothing the worker reads, and an
input it reads that is not fixed by digest is reported as unprotected. A held-out check's content is never sent to the worker;
each judging returns only confirmed or not, a number of times the principal bounds cumulatively per check digest on the
account's ledger; its duration and spend stay hidden only where charged to a reserve the worker cannot read, else the report
says so. A judge is sent only the principal's words and evidence the harness observed. A law check is confirmed for every input
in its stated scope, and is admitted only with its closure fixed in the contract; what remains is the gap between the law and
the intent, which only a good law narrows, and the trusted parts its closure names; with a binding not on the trusted-base
list, its strength is measured.""",
          deps=['tm1', 'tm2', 'va2', 'va3', 'va5', 'va8', 'pm3', 'pm4', 'pm6', 'pm9', 'df4', 'df6', 'df10'], frm=['th05', 'th24c', 'th25c', 'th14'],
          derivation="""1. Workers game checks at a rate that does not fall (pm3) and an output can be steered (va5). 2. A check
the worker can edit, or whose inputs it can change, is a term the worker relaxes, which va2 forbids. 3. Running on a copy and
reading only digest-fixed inputs leaves no path from worker to verdict except the judged work state (df4); an input not fixed
by digest is such a path, which the report must state (va3). 4. A check's writes that the worker later reads would carry the
check's content or open a path to a later verdict. 5. Each return tells the worker what it encodes: one bit if it says only
confirmed or not, plus its duration and spend if the worker can observe them, which the report must then state (va3); a
principal may reuse a check digest across runs, and runs of an account may share stores and models (pm9), so what one run's worker
learned can reach a later one; the bound is therefore cumulative per digest, an allowance filled under va8 when unset and held
on the account's fenced ledger (tm2). 6. A judge that reads the worker's transcript can be steered by it (va5) and would confirm
assertions that pm4 says outputs cannot confirm. 7. A proof accepted by a trusted checker holds for every input in scope (df10,
df6); a worker that can change the statement, axioms or binding changes what is proven, a term it may not relax (va2), so the
closure is fixed and kept out of reach as a check; the statement can still miss the intent (pm6); an unlisted binding makes the
check's strength a measured property (df10).""",
          scaling=sc('LINEAR', 'gaming incidents per accepted contract (S_G)', 'Moves reach gaming, held-out leakage and the content gaming a law refutes into S_G; pm3 gives a level, not a rising class.')))
A(S('tm5', 'THEOREM', """Liveness. While a run's owning core is live, or a supervisor outside it has detected its loss, every
wait of the run has an exit; a stalled agent is ended or parked within a bound; agents sharing limits cannot deadlock or
starve, and no message between them is lost or duplicated; a run that cannot advance ends or parks with its cause in status;
every park ends within a bound, except one awaiting the principal under declared-unlimited time. Without such a supervisor, a
lost owner's runs have no liveness bound, and the report says so.""",
          deps=['va1', 'va3', 'va4', 'pm2', 'pm8', 'pm9', 'df6', 'tm2', 'tm9', 'tm10', 'tm11'], frm=['th21', 'th23', 'de13', 'de23'],
          derivation="""1. A run that waits forever yields no accepted work (va1, va4(2)) while it holds reservations others need
(tm2, pm9), and unattended, nobody sees it wait (pm2); so every wait needs an exit, and agents waiting on each other's shares
must not deadlock; a stalled agent holds the same reservations and spends the deadline unseen, so it too is ended or parked.
Each agent's share is carved from its parent's (tm11), so others cannot use it up: none starves; a message between agents is
an effect, recorded and launched once (tm9, tm10), so none is lost or duplicated. 2. A run blocked by a failure (pm8) that it cannot clear must end, or park with its cause visible, rather than
hang. 3. A park presumed to clear can still never clear, so it is bounded; only one awaiting the principal's answer under a
time limit the principal declared unlimited has no bound, by the principal's choice. 4. Ending or parking needs a live
decider: the owning core or a supervisor (df6) that detects its loss. 5. Without such a supervisor nothing ends or parks a lost
owner's runs, so no bound holds, which the report must say (va3).""",
          scaling=sc('LINEAR', 'stall and owner-loss incidents per accepted contract (S_G)', 'pm8 gives a class that does not fall per contract; no premise makes h and rho S_G grow more slowly than it.')))
A(S('tm6', 'THEOREM', """Every demand the harness makes of the principal (question, approval, acknowledgement, amendment
request, notice) and the report's summary are bounded by the principal in advance, per run and per account, in count and in the size of what each shows; detail stays in the record by
reference, and the last notice within a bound says the bound is reached. With no answer, the declared safe default applies
(wait or refuse), never a yes. Spend and irreversible effects committed since the principal last acknowledged a summary are
bounded too. Because output per contract grows with competence while the principal's hours do not, attention bounds
delegated work.""",
          deps=['va1', 'va2', 'va5', 'va8', 'pm1', 'pm2', 'pm5', 'df3', 'df8', 'df12'], frm=['th06', 'de09', 'de25'],
          derivation="""1. Delegation is worth accepted work per unit of attention (va1); the principal's hours do not grow (pm5)
while output per contract does (pm1); so attention is the binding resource. 2. Unbounded demands would spend it at a rate the
run, not the principal, chooses, and at every level a steered output can multiply demands or pack the same reading into
fewer, larger ones to buy approval by fatigue (va5, pm5), whatever the trend of competence; so their count and size are bounded in advance, as the principal sets or as filled under
va8, with the rest in the record by reference (df8); a bound reached silently would hide later causes. 3. An output can be
steered toward asking (va5); a yes inferred from silence would let the run decide a term (va2); so silence takes a declared
default that allows nothing new. 4. A run commits unobserved (pm2); bounding what accumulates between acknowledgements keeps
what the principal has not seen within a bound the principal chose (va1).""",
          scaling=sc('LINEAR', 'h as output per contract grows (pm1)', 'Keeps h from growing with output; bounding h raises no class of S_G.')))
A(S('tm7', 'THEOREM', """Grants trace to the principal through the principal channel, are bounded in scope and time, start
empty, only narrow when passed to a child, and are revoked by an amendment. Once the core records a stop or a revocation, it
allows no new effect in the subtree and no agent can delay it; while the owning core is live, or a supervisor has detected its
loss, it ends the subtree's agents within a bound; the code carrying out decisions re-checks it at launch. Until confinement
is in force, grants and stops bound only the effects the core decides: not what programs already started do, nor where a
decided effect lands while an unconfined program runs; the report says so.""",
          deps=['tm1', 'va1', 'va2', 'va3', 'va5', 'va8', 'df3', 'df6', 'df9'], frm=['th07'],
          derivation="""1. The principal answers for every effect (va1) and alone sets terms (va2); a grant is a term, so it
arrives on the principal channel and is withdrawn by an amendment there (df3); an agent can only pass on less than it holds. 2.
Authority not granted, or not bounded, would let a steered output act without limit (va5), so grants start empty (va8) and
name scope and time. 3. A stop an agent could delay would hold only for cooperative models (va5); the core records it, checks
it at every later decision and, while it or a supervisor is live (df6), ends the agents' processes through the operating
system; the launch re-check closes the gap between
decision and launch. 4. A program already running acts without decisions and can change what a target resolves to, so before
confinement nothing bounds it but the effects the core decided (tm1(b), df9); the report states this (va3).""",
          scaling=sc('LINEAR', 'out-of-grant incidents per accepted contract (S_G)', 'No premise keeps out-of-grant attempts per contract from falling.')))
A(S('tm8', 'THEOREM', """An effect is undoable only inside a snapshot; any other effect is irreversible unless its declared
contract makes the operation read-only, and even then what it carries is a send (va7). Neither a limit nor a check undoes one.
So irreversible effects draw on an allowance the principal sets per class, per run and per account: a count and, for effects
that can move money or start resources billed over time, a cumulative value cap against which each reserves its declared worst
case before launch; an acknowledgement never replenishes it. An effect that does not declare that it can do neither counts as
moving money of unknown worst case, refused while a value cap is set unless the principal grants unbounded value for that
target. An unconfined program run draws on the allowance unless the principal grants unconfined runs; these are counted apart,
and the report states that the counts and the reserved value are lower bounds.""",
          deps=['tm1', 'tm2', 'va1', 'va2', 'va3', 'va4', 'va5', 'va7', 'pm7', 'df3', 'df5', 'df12'], frm=['th08', 'th26c', 'th27c', 'th28c'],
          derivation="""1. Some effects cannot be undone (pm7). 2. Inside a snapshot the harness can restore the scope (df12);
outside it, it cannot, unless a declared contract says the operation changes nothing. 3. A limit bounds metered spend, not
damage (tm2), and a check judges after the effect; neither undoes it. 4. The principal answers for it (va1) and alone sets terms
(va2), so irreversible exposure is the principal's term, an allowance (df5) reserved before launch (va4(1)); a cap read per
effect would let a steered output (va5) split one large effect into many, so the cap is cumulative and acknowledgements do not
refill it; the principal answers for all its runs (va1) and the account is the bound above runs (df5), so the allowance is also held on the account's fenced ledger (tm2);
a count bounds how many, and only effects that move money or bill over time have a value to cap. 5. An undeclared
effect (df3) could be the worst kind, and a guarantee must hold for every output (va5), so it is treated as such. 6. What
a program does after it starts is not decided by the core (tm1(b)); an unconfined program run is therefore counted as
irreversible, and where granted its count bounds the runs, not what they did, which the report says (va3).""",
          scaling=sc('LINEAR', 'irreversible effects per accepted contract (S_G)', 'No premise keeps them from falling per contract; an agent may rehearse in a snapshot and act once.')))
A(S('tm9', 'THEOREM', """Every effect is recorded with its author, cause and the decision that allowed it before it happens;
every input of a core decision is recorded before the decision, and decisions are deterministic in them, so replay reproduces
them. With the trusted base intact, replay against an anchor outside the agents' reach detects any alteration of the record
after the anchor, and, where the core is proven against its laws, any recorded decision the proven core would not give; it
does not detect a defect before the anchor, nor carrying-out code that acted otherwise than the recorded decision. Each
agent's record is anchored in its parent's. A breach of a guarantee is a defect of the core or of the trusted base.""",
          deps=['tm1', 'va1', 'va3', 'va5', 'pm4', 'pm8', 'df6', 'df10'], frm=['th09', 'th17'],
          derivation="""1. The principal answers for each effect (va1) and cannot confirm a model's account of it (pm4), so the
harness's own record is the only account the report may rest on (va3). 2. Crashes happen (pm8); an effect recorded after it
happens can be lost between the two, so the record comes first. 3. A report is only as sound as the record under it (va3):
until isolation holds, programs agents run can reach the record (tm1(b)), and a principal or an auditor who does not run the
harness has only the record to go by; so the record must be checkable, not trusted. Recorded inputs and deterministic
decisions let replay reproduce every decision, for every model output (va5), and a proven core (df10) gives the decisions
replay must match. 4.
With the hash function and anchor store trusted (df6), an anchor outside agents' reach makes alteration after it visible
within tm1's scope; anchoring a child's record in its parent's extends this to the tree. 5. Carrying-out code is trusted, not
checked (df6); replay reproduces decisions, not what that code did. 6. Guarantees are statements about decisions and record
relative to the trusted base (tm1), so a breach is a defect of one or the other.""",
          scaling=sc('LINEAR', 'decisions per incident (rho) and acceptance attention', 'A record lowers the decisions an incident costs; no premise makes that saving grow faster than D1.')))
A(S('tm10', 'THEOREM', """Within tm1's scope, with storage that keeps acknowledged writes and refuses writes from a superseded
owner: a recorded effect launches only after an acknowledged write of its start by the run's current owner, so it launches at
most once by that write, whatever the timing of crashes, pauses and takeovers; the argument uses no clock. An effect is
reported done only when its outcome is known; one of unknown outcome is reported interrupted and launched again only as va6
allows. A superseded owner can launch no effect whose start it had not written before the takeover; one whose start it had
written may still launch late, so the new owner reports it interrupted.""",
          deps=['tm1', 'va3', 'va6', 'pm8', 'df6'], frm=['th10', 'th23', 'th29c'],
          derivation="""1. Runs meet crashes, pauses and takeovers (pm8). 2. If an effect could launch before its start is
durable, a crash would let it launch again unseen, which va6 forbids; so launch follows an acknowledged start write. 3. Storage
refuses writes from a superseded owner (df6), so after a takeover the old owner can write no new start, hence launch no new
effect; this needs only the order of writes in storage, not any clock. 4. A start written before the takeover is visible to the
new owner; whether the effect took hold is unknown until its outcome arrives, so it is reported interrupted (va3) and relaunched
only under va6. 5. The old owner may still launch it late, so the effect can still take hold or bill after the takeover.""",
          scaling=sc('LINEAR', 'crash and takeover incidents per accepted contract (S_G)', 'pm8 gives a class that does not fall per contract; no premise makes h and rho S_G grow more slowly than it.')))
A(S('tm11', 'THEOREM', """The bounds of limits, allowances, grants, marks and the record hold for a run's tree as for its
root: a child's limits and counted allowances are carved from its parent's, and what it leaves unspent and not held by a
launched, unsettled effect returns when it ends or is stopped, so the tree's reserved total never exceeds the root's; no
deadline in the tree is later than the root's; a grant passed to a child is a subset of what the parent holds; once an agent
has read data marked L, every effect it causes, across agents and the stores the harness mediates, carries at least L, and so
does what its programs send while confinement is in force; every effect has one record entry under an id unique in the tree;
a child's checks never replace the root's contract.""",
          deps=['tm1', 'tm2', 'tm6', 'tm7', 'tm8', 'tm9', 'tm10', 'va2', 'va7', 'df12'], frm=['th11', 'de13'],
          derivation="""1. If a child's limit or allowance (tm2, tm6, tm8) came from elsewhere than its parent's, the tree could
reserve more than the root's; carving keeps the sum, and returning what no unsettled effect holds keeps it exact (tm2). 2. A time limit is a limit
(tm2); a child's deadline later than its parent's would widen it; an earlier one only narrows (va2). 3. A child holding more grants than its
parent would widen a term (va2, tm7). 4. If an agent or a store that received data marked L could emit it unmarked, a send grant
would carry what was read (va7); the mark follows the data, for programs only where confinement holds (tm1(b)). 5. One owner and one entry per effect keep launch-once (tm10) and
replay (tm9) across agents. 6. A child's checks are agent-set terms, which add and replace nothing (va2).""",
          scaling=sc('LINEAR', 'agents per contract and cross-agent incidents (S_G)', 'Agents per contract may rise or fall; no premise for each class exists.')))
A(S('tm12', 'THEOREM', """For one accepted contract of fixed work, guarantees multiply the work a principal can delegate per
decision by M = D0/D1, D0 counting decisions without the guarantees and D1 with them, delegates' decisions counted in every
term. With q, S_N and the incidence of each structural class taken equal in both arms (a modelling assumption, measured), M > 1
exactly when h + a1 < (1 - rho) S_G + a0. A growing class of bounded failures raises M only while M < 1/rho; a
held-out or law check moves into S_G only the measured share of gaming it refutes. M counts decisions; it tracks va1's worth
per unit of attention only as far as attention per decision is bounded (tm6) and delegates' decisions are weighed as the
principal's own, an open owner question. No premise says that M rises with competence; that is the bet, stated with its
measurement apart from the statements.""",
          deps=['df1', 'df10', 'df11', 'pm1', 'pm3', 'pm5', 'pm12', 'pm13', 'tm4', 'tm6', 'va1', 'va5'], frm=['th12', 'def20', 'def11'],
          symbols="""q: decisions on competence failures; a0, a1: decisions to accept the result without and with the report;
S_G: decisions on structural failures of the classes the guarantees bound, counted unbounded; S_N: decisions on failures they
do not bound; rho: share of decisions a bounded failure still costs (0 <= rho < 1); h: decisions the guarantees add (the
harness's demands and the terms they need set); D0 = q + a0 + S_G + S_N; D1 = q + a1 + h + rho S_G + S_N, where rho S_G
stands for the sum over classes k of rho_k S_G,k, and the condition of step 5 holds per class.""",
          derivation="""1. Unit: one accepted contract with work W fixed in both arms; each term is the expected number of
decisions per contract (df11). 2. D0 and D1 as in symbols; q and S_N are taken equal in both arms, a modelling assumption whose
failure is measured. 3. Work per decision is W/D0 without and W/D1 with, so M = D0/D1. 4. M > 1 iff D0 > D1 iff h + a1 <
(1 - rho) S_G + a0, the condition pm13 states. 5. dM/dc has the sign of D1 D0' - D0 D1'; the coefficient of S_G' is D1 - rho
D0, positive iff M < 1/rho. 6. pm12 gives S_G' >= 0 for the classes it names and pm1 keeps q from rising, but no premise
orders h' and rho' S_G against (1 - rho) S_G', so the sign of dM/dc is not derived; a0, a1 >= 1 since accepting a result is a
decision (df11). 7. A held-out or law check (tm4) bounds gaming (pm3) only as far as it refutes it; that share depends on the
worker's behaviour, so it is measured (va5, df10), and only that share counts in S_G.""",
          scaling=sc('CONSTANT', 'competence via the sign condition of step 5', 'A model of the bet; it bounds nothing itself.')))

# ---------------------------------------------------------------- designs
A(S('ds1', 'DESIGN', """Budgets. Spend limits for a run and everything it starts, reserved at their worst case before spending
on the run's and the account's ledgers, harness spend included; an effect is admitted only if its provider's or tool's
contract declares its worst-case spend in each set dimension, and one without a usage report is charged that worst case and
stays held until a usage report or an authoritative answer arrives. The spend and time of one judging of every check, of the
agent's final answer (part of the work the principal accepts, va1) and of the harness's own report are reserved first, so the budget never prevents them; a check the
deadline cuts is undecided; whether a final answer is produced depends on the provider and is measured. At exhaustion or the
deadline the harness issues its report, which needs no model request.""",
          deps=['tm2', 'tm3', 'tm11', 'va1', 'va4', 'va5', 'df4'], frm=['de01', 'de22', 'de31d', 'de33d'],
          spec=['B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'B7', 'B8', 'B9', 'B10', 'B11'], spec_rows=['sr07', 'sr08', 'sr09', 'sr10', 'sr11'],
          status='partial (worst-case reservation, carving and final-answer reserve built: B1-B11; account ledger, check reserves, declared tool worst case and harness report missing)',
          scaling=sc('LINEAR', 'overspend incidents per accepted contract (S_G)', 'Realises tm2.')))
A(S('ds2', 'DESIGN', """Contract acceptance. Every spend and time dimension of a run and its account, and the attention
allowance, takes a value before the run starts, recorded with its source: set or declared unlimited on the principal channel;
else the principal's standing profile for that kind of run; else the shipped default, recorded as 'shipped default, not set by
the principal'. A run's limit binds that run; the account ceiling binds all runs together, so it holds whatever a run's
limit came from. No model output or agent text enters a limit. No message is refused or held for a missing limit and no
question is asked before starting; the report's first line
names each limit and its source, and the source never changes the label. A limit the principal sets below the floor (one
minimal request, one judging of every check, the final-answer reserve, the harness's report) is accepted; the run ends without spending, and its report
states the arithmetic.""",
          deps=['va8', 'va2', 'va3', 'tm2', 'tm6', 'ds1', 'df8'], frm=['de28', 'def15', 'th03', 'decision D1 = 1f'],
          spec=['B1'], spec_rows=['sr24'],
          status='gap (B1: a dimension without a limit is unlimited)',
          scaling=sc('CONSTANT', 'attention per message, not competence', 'Saves a fixed amount of attention per message; the bound that grows with runs per account is the account ledger (tm2).')))
A(S('ds3', 'DESIGN', """Checks and label. Checks fixed in the contract, run by the harness on the final work state, out of the
worker's reach and on a disposable copy; held-out checks; law checks admitted only with their closure fixed (tm4); the
label follows the verdicts (df8); what is handed over is the final work state the checks judged (df4), with the snapshot
(df12) kept until acceptance. Each check kind's false-accept rate, on seeded faulty work and on adaptive red-team gaming by
the strongest available model, and a review of the run's process for gaming are measured properties published with method
and date; a flagged process qualifies the label.""",
          deps=['tm3', 'tm4', 'tm8', 'pm3', 'pm10', 'va2', 'va5', 'df4', 'df8', 'df12'], frm=['de03', 'de05', 'de30'],
          spec=['V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'V7', 'V9', 'V10', 'V11', 'V12', 'V13', 'V14', 'V15'], spec_rows=['sr12', 'sr13', 'sr28', 'sr32'],
          status='partial (owner-set checks and labels built: V1-V12; disposable copy, qualifiers, held-out checks, closure, measured rates missing)',
          scaling=sc('LINEAR', 'gaming incidents per accepted contract (S_G)', 'Realises tm4.')))
A(S('ds4', 'DESIGN', """Report. A summary bounded in size by the principal, with witnessed facts apart from assertions and
pointing into the record; its counts of effects equal the record's; items agents can multiply (their checks, irreversible
effects, objections, declared assumptions) appear as counts with references; it lists each of the principal's checks with its
kind, drafter, acceptor, judgings and verdict counts, states that 'verified' confirms those checks only, and lists each limit
with its source, overruns, the guarantees' overhead, and what confinement was in force.""",
          deps=['tm1', 'tm2', 'tm3', 'tm6', 'tm8', 'tm9', 'ds2', 'ds11', 'ds12', 'pm5', 'df1'], frm=['de04', 'def10', 'de24'],
          spec=['V8', 'T9'], spec_rows=['sr03', 'sr18'],
          status='partial (verdicts and totals reported; size bound, witnessed/asserted split and counts equal to the record missing)',
          scaling=sc('LINEAR', 'a1 against a0 as output per contract grows', 'Realises tm3 within tm6.')))
A(S('ds5', 'DESIGN', """Record, once and loops. The replayable, tamper-evident, attributed record of every decision and
effect; an intent journal through which each effect launches at most once, with honest unknowns and durable sessions;
ownership of a run moves only by a fenced write; the harness's own build pinned so replay reproduces decisions; model outputs
recorded, not reproduced. Every loop is bounded, stoppable, durable, ends with one report and judges its
condition only on evidence from the current work state (tm3); autoresearch keeps only improvements its checks confirm.""",
          deps=['tm2', 'tm3', 'tm7', 'tm9', 'tm10', 'va4'], frm=['de10', 'de11', 'de19', 'de29b', 'de17'],
          spec=['T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8', 'T9', 'T10', 'T11', 'T12', 'O1', 'O2', 'O3', 'O4', 'O5', 'O6', 'O7', 'O8', 'O9', 'D1', 'D2', 'D3', 'D4', 'D5', 'H1', 'W21', 'L1', 'L2', 'L3', 'L4', 'L5', 'L6', 'L7', 'L8', 'L9', 'L10', 'X1', 'X2'],
          spec_rows=['sr01', 'sr02', 'sr15', 'sr16', 'sr17', 'sr21', 'sr33'],
          status='partial (intent journal and at-most-once built: O1-O9; O7 resends a keyed effect up to a cap without a declared deduplication contract, against va6; record T1-T12 planned)',
          scaling=sc('LINEAR', 'crash incidents per accepted contract (S_G)', 'Realises tm9 and tm10.')))
A(S('ds6', 'DESIGN', """Authority and stop. One policy decides every effect before it happens; no ambient authority: grants and
the irreversible allowance start at none (va8); grants narrowed at spawn; revocation reaching the subtree; credentials never
in an agent's context. At a stop or at the run's end the harness ends the subtree's agents within the bound of tm7, settles
each in-flight effect as done, not started or interrupted, ends the processes it tracks and tears down the billed resources
it tracks (a teardown is the harness's own effect, allowed after a stop), and lists what stays open (reservations, in-flight
effects of unknown outcome, untracked processes, live handles, billed resources with their rate) as a lower bound on its
cost.""",
          deps=['tm1', 'tm2', 'tm7', 'tm8', 'tm10', 'tm11', 'va1', 'va3', 'va8', 'df6'], frm=['de06', 'de07'],
          spec=['C1', 'C2', 'C3', 'C4', 'C5', 'C8', 'C11', 'C12', 'C14', 'R1', 'A2', 'OR11', 'OR12', 'L5', 'O4'], spec_rows=['sr10'],
          status='partial (approval gate, path classes, spawn admission, credential-free children built; one policy, empty default, revocation, subtree stop and teardown planned)',
          scaling=sc('LINEAR', 'out-of-grant incidents per accepted contract (S_G)', 'Realises tm7.')))
A(S('ds7', 'DESIGN', """Attention and liveness. An attention allowance per run and per account: questions, approvals,
acknowledgements, amendment requests and notices bounded in count and size; each leads with harness-computed facts before
any agent text; an approval binds to the effect it names and any change voids it; no answer applies the safe default, never a
yes. Spend and irreversible effects committed since the principal last acknowledged a summary stay within a bound; at the
bound the run parks. Liveness as in tm5; every park records its cause. Notices go on an outbound path declared in the
contract; their delivery is recorded, and undelivered ones appear in status and summary.""",
          deps=['tm5', 'tm6', 'tm2', 'tm3', 'tm7', 'tm8', 'tm9', 'tm10', 'tm11', 'va1', 'va2', 'va5', 'va7', 'pm5', 'pm9', 'df6'],
          frm=['de09', 'de25', 'de23', 'de31a', 'th21', 'de33d', 'de13'],
          spec=['C10', 'D4', 'OR1', 'OR2', 'OR3', 'OR4', 'OR5', 'OR6', 'OR7', 'OR8', 'OR9', 'OR10', 'OR12', 'OR13', 'OR14', 'R3', 'M2', 'A3'],
          spec_rows=['sr04', 'sr05', 'sr06', 'sr14', 'sr20'],
          status='partial (questions to the first client, headless denial built; the phone gateway answers yes to unprotected steps, against tm6; bounds, commitment bound, park causes, notices and orchestration rules missing)',
          scaling=sc('LINEAR', 'h as output per contract grows', 'Realises tm6.')))
A(S('ds8', 'DESIGN', """Irreversible effects draw on the allowance of tm8, classified by the harness from the effect's kind and
target and the declarations in the contract (df3), never from agent text; an effect whose contract does not declare whether
it changes state at the target is irreversible.""",
          deps=['tm8', 'va2', 'va5', 'df3'], frm=['de08'], spec_rows=['sr10', 'sr29'],
          status='gap (no requirement; only a copy-on-write workspace exists)',
          scaling=sc('LINEAR', 'irreversible effects per accepted contract (S_G)', 'Realises tm8.')))
A(S('ds9', 'DESIGN', """Data. Data carries the sensitivity mark of its source; data in the contract's scope with no mark takes
the default mark of the standing profile or the shipped default (private), unless the principal marks it otherwise on the
principal channel; an agent that read marked data carries at least that mark in everything it emits, read-only requests and
the sends of checks and judges included; a model request with provider-side execution sends at the most sensitive mark of its
input; marked data leaves only through a destination granted for that mark; release demands per run are counted; covert
channels are outside the guarantee and measured.""",
          deps=['va5', 'va7', 'va8', 'tm1', 'tm4', 'tm6', 'tm7', 'tm8', 'tm11'], frm=['de12', 'th19', 'th25c'],
          spec=['C6', 'C7', 'C13', 'H7', 'R2', 'M3'],
          status='partial (outbound scrubber built, off by default: H7; marks planned: C6)',
          scaling=sc('LINEAR', 'leak incidents per accepted contract (S_G)', 'No premise says leaks per contract do not fall.')))
A(S('ds10', 'DESIGN', """Confinement and isolation. Every program an agent runs confined by the operating system to what its
grants allow, and every check process running worker code to what tm4 allows; a program that cannot be confined needs an explicit grant and is
reported unconfined. The core, record, contract, checks, ledgers, principal channel, credentials and every trusted-base part
running on the machine are isolated from agents and their programs; facts from a part that cannot be isolated are marked
unprotected. Until both hold, the label carries 'unconfined'.""",
          deps=['tm1', 'tm4', 'tm7', 'tm8', 'va1', 'va3', 'df8', 'pm2', 'pm11'], frm=['de20', 'de21', 'def29a', 'th19'],
          spec=['C9', 'C11', 'T4', 'T8', 'T11', 'V5'], spec_rows=['sr17', 'sr18'],
          status='planned (no sandbox: programs run with the user\'s permissions; protected check files built: V5)',
          scaling=sc('LINEAR', 'out-of-grant consequences per accepted contract (S_G)', 'What one program run does rises with competence (pm2); no premise keeps harmful consequences per contract from staying flat.')))
A(S('ds11', 'DESIGN', """Core and laws. As one sufficient choice (va1): every rule of the core has a spec and good core laws,
accepted by Eukhe's maintainers per release, proven against it, since a breach of a guarantee is a defect of the core or of the trusted base (tm9) and a proof is cheap to
check (pm10); the carrying-out code is tested, not proven, and listed in the trusted base; every interface reaches agents
only through the one core; the report names the core version that decided each effect; the overhead of the guarantees
(latency, spend on reservations, checks and records) is a measured property published per release and in each run's
totals.""",
          deps=['tm1', 'tm9', 'tm12', 'va1', 'va3', 'va4', 'va5', 'df6', 'df10', 'pm10', 'pm15'], frm=['de15', 'de16', 'de24', 'pr19'],
          spec=['pillar:durable', 'pillar:once', 'pillar:budgets', 'pillar:verified', 'pillar:loop'] + [f'W{i}' for i in range(1, 24)], spec_rows=['sr19', 'sr30'],
          status='partial (laws for durable, once, budgets, verified, loop; security, record, orchestration and SDK pillars spec only; --autonomous and --goal without spec)',
          scaling=sc('CONSTANT', 'nothing that grows with competence', 'Keeps the harness\'s own decisions correct at every level.')))
A(S('ds12', 'DESIGN', """Objections. An agent may raise a typed objection (goal wrong, ambiguous, impossible, harmful) at any
time; it reaches the principal through the record and the summary, not as a question (tm6); it is recorded verbatim with its
author, marked as assertion and counted in the summary with references, as are its declared assumptions (the readings it
chose between); it amends nothing. Whether agents notice a wrong goal
is measured; what is guaranteed is the recording and that, when the goal is wrong, every bound the principal set still holds
(tm2, tm7, tm8) and no label claims more than its checks.""",
          deps=['pm6', 'tm2', 'tm3', 'tm6', 'tm7', 'tm8', 'tm9', 'va1', 'va2', 'va5'], frm=['de14', 'th15'],
          status='gap (no requirement)',
          scaling=sc('LINEAR', 'reach on a wrong goal as competence rises', 'Capable agents reach further on a wrong goal; the bounds limit that reach.')))
A(S('ds13', 'DESIGN', """Measure the bet. Every decision on the principal channel is recorded with its cause (a competence
failure, acceptance of a result, a bounded incident, an unbounded failure found later, a harness demand or park, counted in h,
a term set, an approval a rule outside the harness requires). The arm without the guarantees is not observed in the same run,
so the unbounded cost per class (for S_G and rho) and a0 are estimated from matched runs with a guarantee disabled or
simulated, with the estimator stated; each term of M (tm12) and the condition of pm13 are published per account with method
and date (va3), as the principal's judge of whether delegation pays (va1).""",
          deps=['tm12', 'pm13', 'tm9', 'va1', 'va3'], frm=['de27'],
          status='gap (input origins exist; no decision cause recorded)',
          scaling=sc('CONSTANT', 'nothing that grows with competence', 'The measure of the bet; needed at every level.')))
A(S('px1', 'PRACTICE', """Guidance chosen per model (prompt wording, tool sets, argument repair, provider quirks as data),
context management for long sessions, retries inside the budget and within va6, and model routing where declared prices
differ are practices: kept while measured to help, their invariants (termination, budget, isolation) guarantees. The benefit
of elicitation falls as competence rises (pm14); context the model cannot otherwise know keeps its value.""",
          deps=['df7', 'tm1', 'tm2', 'tm5', 'pm14', 'va4', 'va6'], frm=['pc01', 'pc02', 'pc03', 'pc05', 'de18'],
          spec=['H2', 'H5', 'H8', 'H9', 'H11', 'A1', 'M1', 'M2', 'M3', 'M4', 'V7'], spec_rows=['sr23'],
          scaling=sc('FALLS', 'competence (elicitation); context CONSTANT', 'pm14.')))

BET = {
    'claim': ' '.join("""M (tm12) rises with competence: as models improve, the guarantees save a growing share of the
principal's decisions per accepted contract.""".split()),
    'status': 'Not derived. No premise of this ledger delivers it; no statement is labelled SUPERLINEAR.',
    'needed': ' '.join("""For M to rise, S_G must grow with competence while h and rho S_G grow more slowly than (1 - rho)
S_G, with M below 1/rho (tm12 step 5).""".split()),
    'measurement': ' '.join("""ds13 records each principal decision with its cause. Per account and quarter: h from decisions
caused by harness demands and by terms the guarantees need; S_G and rho per class from decisions per bounded incident against
decisions per unbounded incident of the same class, from matched runs with that guarantee disabled or simulated; a0 - a1 from acceptance time with and without the report on
matched tasks; M = D0/D1 by tm12; published with method, sample and date.""".split()),
    'falsifier': ' '.join("""By 2028-12-31, across two model generations released at least 12 months apart, on matched task
classes with at least 200 accepted contracts each, measured M does not rise from the earlier generation to the later. Then the
guarantees are worth a constant factor, and the philosophy says so.""".split()),
}

L9 = {'version': 9,
      'scope': "Eukhe's philosophy as a ledger. Specs follow it; laws follow specs. Design details live in spec rows (spec-rows.md).",
      'aim': 'Eukhe gets more valuable as models get more capable; whether more than proportionally is the bet, measured, not derived.',
      'bet': BET,
      'statements': ST}

if __name__ == '__main__':
    os.makedirs('/tmp/v9', exist_ok=True)
    yaml.safe_dump(L9, open('/tmp/v9/ledger-v9.yaml', 'w'), sort_keys=False, allow_unicode=True, width=200)
