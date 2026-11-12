# proposed/PHILOSOPHY.md against Eukhe's PHILOSOPHY.md (e7196f6)

Longer than today's file (about 13 KB against 6 KB): every claim now carries its condition, and the scaling argument (statement 1) is new. The ledger is the place to cut further; each paragraph below maps to ledger ids.

## Traceability

|Paragraph|Ledger|
|---|---|
|Definitions 1-11|def01-def20|
|Values 1-7|ax01, ax02, ax03, ax04, ax06, ax07, ax09 (ax05, ax08 are rules of the ledger itself)|
|World 1-10|pr01, pr18; pr02a, pr02b, pr02c; pr03a, pr03b; pr04, pr17; pr05; pr06; pr07, pr08, pr09, pr19; pr13; pr11a, pr11b, pr11c; pr12|
|Statement 1|th12, pr14, pr16, de27|
|Statement 2|th02, th19, th22, de20, de21, pr15|
|Statement 3|th03, de01, de02, de22, de23, de28, th20|
|Statement 4|th04, th17, th18, def09, def10, de04|
|Statement 5|th05, th14, de03, de05, de30|
|Statement 6|th06, de09, de25|
|Statement 7|th07, de06, de07|
|Statement 8|th08, de08|
|Statement 9|th09, de10|
|Statement 10|th10, th21, th23, de11|
|Statement 11|th11, de12, de13|
|Statement 12|th15, de14|
|Statement 13|th16, de15, de16|
|Practices|th13, pc01-pc06, de18, de26|

## Cut

- "AGI is likely within a year": an undated forecast whose falsifier fires before the horizon. Replaced by a dated, saturation-proof premise (world 1) that no guarantee depends on.
- "Given enough budget, reaching a goal is easy" and "the budget decides the quality": refuted by their own falsifiers (quality saturates; some goals are out of reach).
- "Given enough budget, even a bad model eventually reaches the goal, and reaches it honestly": needs independent attempts, p > 0 and checks that reject every wrong result; the last contradicts the README's own limitation. Kept as a practice with its conditions (retries).
- "The same inputs give the same behavior on every machine": false for model outputs; pinning is engineering. Replay of the harness's decisions stays (statement 9).
- The comparisons with other harnesses, the "/goal is an anti-pattern" line, the open questions (now decisions), the ordered pillar list (replaced by constraints, objective and tie-break, value 4).
- "What stops mattering" as forecasts: prompts, workflows, context tricks and many tools move to Practices, kept while measured to help; context keeps its value.

## Sharpened

- Limits: from cost control to the metered amount put at risk if the goal, a check or the model is wrong (statement 3). Answers why limits matter when inference is cheap and models honest.
- Truthfulness: from "the agent's report is what happened" to a sound report relative to the record, inside a stated scope (statement 4). The result's fit to intent is the principal's.
- "Never exceeded": the metered spend, with overruns beyond a provider's declared maximum shown as deviations of the trusted base.
- "Exactly once": at most one launch per recorded effect, honest unknowns, resends only under a declared key within its window (statement 10, value 6).
- "State survives anything": survives a crash when storage keeps acknowledged writes, one fenced owner.
- Guarantees versus guidance: a guarantee is defined (holds for every model output, relative to a listed trusted base); guidance splits into elicitation (falls) and context (constant).
- Laws: a law check is admitted only with its closure fixed; a good law is one some wrong program fails.
- "Quick, cheap, good": stated as constraints (limits, grants, sound report), objective (checks confirmed), tie-break (no worse in any spend dimension or end time).
- The human: principal, delegates and the principal channel are defined; the principal is absent during the run, and every demand on attention is bounded.

## Added

- Statement 1, the bet as arithmetic: guarantees multiply the work delegated per decision, and the multiplier rises with competence under a stated condition.
- Scope (statement 2): every guarantee holds against programs only under confinement and isolation; today neither exists, so they come first.
- Attention allowance, irreversible allowance, bounded unobserved commitment, the data axiom (value 7), composition rule by rule, owner liveness, wrong goals (bounded, visible, contestable), the label "checks passed, unconfined", and the table of what serves weak and strong models.
