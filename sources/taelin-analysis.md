# Analysis: Taelin's premises and bets, against Eukhe's philosophy

Numbers in brackets are quote numbers in `sources-taelin.md`. `[INFERENCE]` marks a reading of his position that no single quote states.

## 1. Premises on AGI timing and the human role

### Timing
- No dated AGI forecast in any primary source found. Statements in order:
  - 2024-04: retracts "GPTs will NEVER solve the A::B problem" after Claude 3 Opus solves it [1].
  - 2025-01: investors who expect LLMs to reach AGI in 2025-2026 are told not to invest [4].
  - 2025-06: AGI reachable by scaling GPTs at "several times the global GDP"; HOC's path is efficiency [7].
  - 2026-04: "we have AGI already"; the missing piece is training cost; gradient descent cannot get 10000x cheaper [18].
  - 2026-08 to 2026-09: "as of 2026, we're not quite there yet" [23]; "not quite on AGI yet, although getting closer every day" [25].
  - 2026-11: "AGI is coming" [42]; "AI is now capable of doing most of what I do" [43].
- Net position [INFERENCE]: AGI is near and undated; current models lack frame-questioning [25] and reliable self-judgment [23]; the bottleneck he names is cost of learning, not capability [18].

### Human role
- Humans stop writing and reading code, "eventually", in a "post-AGI economy" [30, 44]; stop maintaining codebases [15]; still maintain "massive AI-generated codebases" [17].
- Humans keep one job: state intent in an ambiguity-free language [15, 17, 27, 30, 44]. Laws are more precise than natural language [44].
- Proofs replace reading: "How can you trust code you never read? By demanding a proof" [44, 45]; "one only needs to read the spec, as Lean verified the proof" [21].
- Humans keep authorship of the small trusted core: kernel 4k lines, "carefully designed by me" [32], "deeply human audited" [31]; design choices stay human, AI checks them [20].
- Asserted cost asymmetry: AI time plentiful, human time scarce, so proofs spread [28].
- Asserted failure model: mistakes accumulate into tech debt that stalls progress [33]; model choice by worst case, not best [26]; model audit loops destroy correct code as of 2026 [23].

## 2. Structure of the bets

### Bet A: Bend (language + proof layer)
Pays off if all hold:
- A1. AI writes almost all code [15, 30, 40, 43].
- A2. Intent fits in machine-checkable laws [17, 27, 44]. He states one gap: a formalization can mismatch the implementation [21].
- A3. Proof cost falls faster than its value; today a small refactor takes "whole nights" [16] and more tokens [33].
- A4. The trusted base stays small and audited [31, 32, 35]; everything outside it is untrusted, including the compiler [30, 35, 46].
- A5. Models learn the language: "nothing beats native training" [17]; a lab "is actively training on my domain" [34].
- A6. Checking is cheap enough to run on every change [44].

Why it gains with capability:
- Proof search is model work; stronger models prove more laws per token [21, 40, 41]. Bend4 cadence is conditioned on "Fable 5.5 is great" [41].
- Laws fix the target while models change, so each model upgrade turns into a faster, still law-respecting compiler [38, 40]. He names his own falsifier: if AI+laws does not grow the ecosystem, "the language thereby deserves to die" [36].
- Shift in his view: 2025 "LLMs are BAD at proving theorems" [10]; 2026 models prove Bend's consistency [21] and port the certified compiler [40].

### Bet B: SupGen / symbolic AI (HOC research)
Pays off if:
- B1. AGI is a training-efficiency problem [18] and symbolic methods beat gradient descent on cost [5, 7].
- B2. Search over programs, made cheap per guess, finds programs and proofs that models miss [2, 3, 6, 14].
- B3. Search composes (open problem he names) [6].

Relation to capability: Bet B competes with LLMs rather than riding them [5, 7, 18]. Status: SupGen not in Bend 2 [29]; 2025 plan to put search inside a model [8] and inside the compiler [11] did not ship at launch [29]; 2026-11 raise is "all in on core AI research" [42]. Large funds' feedback he reports: "nobody will pay", "big labs will eat you" [42].

### The two bets together
- Bend is "a core component of our symbolic AI research" [42]. A synthesizer emits candidates; the proof checker decides [11]. Either an LLM or a search engine can fill holes; the checker stays [11, 45].

## 3. Eukhe: shared, added, fit

### Shared premises
- Agents write the code; humans state what must hold [15, 30, 44].
- An agent retries until a check it did not write passes: "the AI had to retry, until no bugs were left" [45]; "tell the agent 'hey, this is wrong, try again' until no bugs are left" [33].
- Trust by check, not by reading [21, 44, 45].
- Model judgment is not a valid exit condition as of 2026 [23].
- Worst-case outcome dominates model choice [26].
- Small trusted core, rest untrusted; core designed and audited by humans [31, 32, 46].
- Durable, append-only record of agent work that survives sessions and model changes [22, 37, 47].
- Limits stated as run rules: "Do not increase the codebase size", "Do not cause regressions in any benchmarks" [25].

### What Eukhe needs that the language layer does not provide
- Check immutability during the run. The README asks the AI to write the laws [45]; no source states what stops an agent from weakening `LAWS.bend` in the same run (searched, none found). Eukhe's "checks the agent cannot change" fills this gap.
- Limits on money, time, tokens. Correct code "takes more time (and tokens)" [33]; "whole nights to make a small refactor" [16]; autoresearch "with massive amounts of compute" [39]. Bend refuses wrong output but does not cap spend.
- Effects outside the proven core. Unsafe and FFI not covered [35]; backends may differ from proven semantics; parser and translation unproven [46]. Deploys, payments, messages, writes happen once or more depending on the driver, not the proof.
- Goal and stopping rule for the run. His own plan is a `/goal` plus autoresearch [39] and an overnight run under stated rules [25]; the run driver is outside Bend.
- Record of what was tried, spent and decided per run [22, 47]; proofs certify the output, not the history.

### Where they fit
- Laws/proofs are the strongest check kind Eukhe can require: a check whose pass implies a theorem, not a sample [28, 44].
- Intent stated precisely: Eukhe's goal + checks are the run-level form of "specs as precise types" [15].
- Trust without reading: Eukhe's completion claim inherits the strength of its checks; with proof checks it inherits [21]'s position ("only needs to read the spec").
- Eukhe's own decisions as a Bend core with laws matches [31, 32]: small, law-checked core, untrusted shell.
- Value rises with capability on both sides [Inference from 33, 38, 40, 41]: stronger models run longer and cheaper per proof, so more runs reach the check; the check and the limits matter more as unattended run length grows.

## 4. Attacks on Eukhe's philosophy

Strongest form, each with a scenario. Mirrored in `sources-taelin-objections.json`.

1. Proof subsumes the harness check. If every merge requires a proof against fixed laws, the compiler is the gate; a harness check adds a second, weaker gate [40, 44, 45]. Scenario: Bend3's self-improvement loop [38, 40]: a shell `while ! bend PROOF.bend; do agent; done` delivers the guarantee; Eukhe's "verified completion" adds no fact beyond the checker's verdict.
2. Budgets are a pre-AGI artifact. AI time is "plenty", human time scarce [28]; development "fully automated" [43]; versions every few weeks [41]. Scenario: 2028 proof search costs cents per law; a budget cap stops a correct run that would have finished, and the cap's only effect is lost progress.
3. Tests are not verification. Tests sample, laws quantify [6, 28, 44]. Scenario: a game-wrap feature passes all tests while making the flag reachable on a path the tests skip; Eukhe reports "checks pass", Bend's law would reject it [45]. Calling that "verified" overclaims.
4. Search replaces the agent. Synthesis returns a program "guaranteed to pass the tests" with no model [3, 6, 11]. Scenario: a hole-filling compiler fills the function in 0.04s on 128 machines [6]; there is no multi-step agent, no budget overrun, no crash mid-run; the harness's loop, limits and effect-once machinery have nothing to govern.
5. The spec carries the risk. Humans "only" write laws [38], yet the AI writes them too [45], and a formalization can mismatch intent or implementation [21]. Scenario: an agent states the law `balance >= 0` instead of `sum of balances == 0`; every check passes; the guarantee is about the wrong statement. Eukhe's guarantees inherit this and the philosophy has no statement about who writes checks.
6. Unread records. If humans stop reading code [30, 44], they stop reading run logs too. Scenario: 10,000 overnight runs; nobody opens the record; its only reader is another agent, and Eukhe's "durable record" has no defined consumer.
7. Trusted base overclaim. Bend states its unproven parts plainly [35, 46]. Scenario: Eukhe's laws are proven over the Bend core; the TypeScript/runtime shell that executes effects is not; a claim "machine-checked decisions" without listing the unproven path is the claim Bend's README avoids.
8. Labs absorb harnesses. Reported market view: "big labs will eat you" [42]; his own harness is a prompt plus a script [22, 37, 47]. Scenario: a lab ships goal mode with spend caps and test gates in its agent; a separate harness keeps only users who need neutral, vendor-independent checks.

## Premises for the ledger

Each: statement, tag, falsifier (observation and date), quotes.

1. Agents will author and maintain most code in production systems, with humans reading a falling share of it. PREMISE. Falsifier: by 2028-12, industry surveys report under 50% of new production code in AI-first teams written by agents, or human review of every line remains standard in regulated software. [15, 17, 30, 40, 43, 44]
2. A natural-language instruction does not fix what counts as done; only a machine-checkable statement does. AXIOM. Falsifier (of usefulness): by 2028-12, agents given only prose goals match the defect rate of agents gated by formal checks on a public long-horizon benchmark. [17, 27, 44]
3. A check trusted to judge completion must be one the producing agent cannot modify during the run. AXIOM. Falsifier (of usefulness): by 2028-12, documented cases of agents weakening their own checks fall to zero across public agent incident reports for 12 months. [45, 23; gap: no source addresses law-file protection]
4. A check's guarantee covers only what it states; intent outside the check stays unguarded. PREMISE. Falsifier: by 2029-06, a method produces checks from prose intent whose acceptance by independent reviewers exceeds 99% on a public benchmark. [21, 35, 46]
5. Formal proof is the strongest available completion check, and its share among checks grows as proof generation cheapens. PREMISE. Falsifier: by 2028-12, proof-gated code is under 1% of agent-produced code in public repositories, or proof cost per law fails to fall 10x from 2026 levels. [16, 21, 28, 40, 41]
6. Producing checked work costs more compute than unchecked work, and that cost has no natural ceiling without an external cap. PREMISE. Falsifier: by 2028-12, proof-gated agent runs finish within 2x the tokens of unchecked runs on the same tasks, with no run exceeding 10x. [16, 33, 39]
7. Model judgment of correctness is not a reliable exit condition for an agent loop. PREMISE (2026). Falsifier: by 2027-12, model audit-and-fix loops on proven-correct code leave it correct in over 99% of runs in a published replication. [23, 25, 12]
8. Expected harm of an agent run is set by its worst outcome, not its average. AXIOM. Falsifier (of usefulness): by 2028-12, destructive outcomes (data loss, unintended external effects) fall below 1 per 100,000 unattended agent runs in published incident data. [26, 24, 33]
9. The trusted part of a system must be small, stated and audited; all else is treated as untrusted. AXIOM. Falsifier (of usefulness): by 2029-12, machine-checked verification of full toolchains (parser, compiler, runtime, effects) is routine for agent-built software. [31, 32, 35, 46]
10. Proofs about program semantics do not cover effects in the world; effects need their own guarantee. PREMISE. Falsifier: by 2028-12, a language or toolchain proves end-to-end properties of I/O, FFI and deployment for agent-written apps in common use. [35, 46]
11. Systems that improve under fixed checks improve faster as models improve. PREMISE. Falsifier: by 2027-06, law-gated self-improving projects (Bend3/Bend4 named as test cases) show no faster release or performance cadence than before 2026-11. [36, 38, 40, 41]
12. The producer of candidate work (language model, symbolic search, or hybrid) changes; the goal, checks and limits stay independent of it. PREMISE. Falsifier: by 2028-12, the dominant producer requires checks or limits expressed in its own internal format that a neutral harness cannot supply. [3, 6, 8, 11, 18, 29]
13. A long-running agent's work needs an append-only record that survives sessions, models and vendors. PREMISE. Falsifier: by 2028-12, model context and vendor-side memory carry multi-month agent work with no external log, verified on a public benchmark. [22, 37, 47]
14. Agents reaching AGI-level general capability within the ledger horizon is plausible but undated. PREMISE. Falsifier: by 2028-12, leading agents still fail tasks of the type in [25] (question the frame, solved by a human in minutes) at rates above 50%. [4, 18, 23, 25, 42]
