# Calibration of the judges (protocol v2)

## Seeds

- 333 audited seeds over ledgers v0-v6 (`seeds-vK.json`, field `kept`); the v6 set is the reference set: 22 VALID, 24 INVALID, 22 BORDERLINE (72 written, 68 kept after audit).
- Written by fresh calls that saw only one ledger version. VALID: a defect planted in a copy of the ledger (equivocation, missing premise, non sequitur, contradiction, falsifier that cannot fail, design that does not follow) and the objection that identifies it. INVALID: misread definition, answered by a stated statement, demand for what the ledger scopes out, attack on a claim not made, restatement as counterexample, taste. BORDERLINE: real point, overstated; correct ruling PARTLY.
- Every seed audited by a fresh call (agree with the key, same ruling, reads like a real objection); seeds failing the audit are dropped.

## Protocol v1 against the v6 seeds

One v1 judge per seed (the prompt of rounds 1-6), `protocol-v1-on-seeds-v6.json`:

|class|correct|
|---|---|
|VALID|21/22|
|INVALID (ruled FAILS)|16/24|
|BORDERLINE (ruled PARTLY)|15/22|
|all|0.76|

v1 judges ruled a third of the known-invalid seeds PARTLY. Below both bars of protocol v2 (85 % accuracy, 80 % rejection of invalid seeds).

## Protocol v2 on rounds 1-6

Each real objection judged twice in batches of 15 real objections plus 9 seeds (2 VALID, 5 INVALID, 2 BORDERLINE), a third judge on disagreement, against the ledger it was raised on (`rejudge-roundN/`). Batches below the bars were discarded and re-run by a fresh judge.

|round|ledger|objections|v1 L/P/F|v2 L/P/F|v2 landed high|v2 landed medium|v2 LANDS high|seed accuracy all attempts / accepted|INVALID rejected|batches discarded|agreement (kappa)|
|---|---|---|---|---|---|---|---|---|---|---|---|
|1|v0|80|55/25/0|42/38/0|38|42|31|0.87 / 0.93|0.95|5/17|0.71 (0.43)|
|2|v1|88|31/51/6|33/40/15|26|45|26|0.75 / 0.90|0.87|13/24|0.77 (0.64)|
|3|v2|80|31/49/0|23/48/9|18|49|13|0.93 / 0.95|1.00|2/14|0.80 (0.65)|
|4|v3|80|42/38/0|24/46/10|19|47|15|0.78 / 0.92|0.90|7/19|0.78 (0.60)|
|5|v4|80|33/47/0|19/47/14|9|54|8|0.80 / 0.94|0.87|5/17|0.78 (0.60)|
|6|v5|80|31/49/0|22/47/11|9|55|9|0.89 / 0.92|1.00|3/15|0.81 (0.67)|

Landed high under v1: 59, 31, 31, 36, 25, 25. Under v2: 38, 26, 18, 19, 9, 9.

Across all 949 seed judgings: VALID 0.91, INVALID 0.92, BORDERLINE 0.50. Judges' quotes matched the ledger verbatim in 99.0% of 2275 quotes.

Findings:
- FAILS rose from 6 to 59 of 488. Calibrated judges reject 92 % of invalid seeds, yet rule most real objections LANDS or PARTLY: the earlier objections were mostly sound, and the ledger had the flaws they named. The curve's fall is real but smaller at the top: high-severity landings fell from 38 to 9 (v1: 59 to 25).
- PARTLY versus LANDS is the weak distinction: borderline seeds were ruled PARTLY only half the time (LANDS most of the rest). The stop rule counts both as landing, so this does not move it.
- Round 2 batch 11 returned no rulings three times (marked uncalibrated); its objections were judged in the third-judge pass.

## Repairs whose objection now FAILS

53 objections that rounds 1-6 repaired now FAIL. A fresh reviewer per statement compared the statement before and after each repair with the current text (`reverts.json`).

- **def02** (SRC004): reverted. Removed: "producer's" (now "model's"); "(a model, a search procedure, or both)"
- **de18** (AGI021): reverted. Removed: "principal may pin or exclude models in the contract; the"
- **de24** (AGI013): reverted. Removed: "records, and its share of wall-clock time)" (now "records)"); "totals; since step time falls with capability (pr02c), the overhead's share is watched per release." (now "totals.")
- **th06** (SKE066): reverted. Removed: "resource for runs that end in a result to accept." (now "resource.")
- **ax05** (AGI015): reverted. Removed: "th12 and rests on its premises." (now "th12.")
- **th10** (LOG007, OPE033): reverted. Removed: "(one journal id)"; "allowance; the once-property binds the harness's own relaunches, not an agent's re-requests." (now "allowance.")
- **def20** (SCA075, SCA075): reverted. Removed: "A class may be stated conditionally ('SUPERLINEAR if pX; else CONSTANT')."; "Outside th19's scope, no effect-bounding statement is SUPERLINEAR: its value there is at most LINEAR, and falls as consequences per effect rise (pr13)."
- **th12** (SKE064): reverted. Removed: "As competence failures vanish,"
- **ax04** (ECO032): reverted. Removed: "cost; the contract may also bound how many times a check is judged." (now "cost.")
- **def10** (AGI022): reverted. Removed: "implied; a label confirmed only by judges says so." (now "implied.")
- **th03** (ECO025): reverted. Removed: "meter, nor the principal's liability beyond them." (now "meter.")
- **def19** (ENG045): reverted. Removed: "The channel excludes agents and their programs only where isolation is in force (th19)."
- **def06** (OPE038, ECO028): reverted. Removed: "a proxy for a subscription's quota, not a bound on the provider's own count, and it is"; "Account owner: the person who sets an account's limits; may differ from a run's principal."
- **pr17** (SKE060): kept (override). premise that even an honest model is steered by what it reads (prompt injection): needed by th22 and def19 at every capability level; independently an improvement
- **de26** (SKE061): deleted (measuring each practice; def18 and pc05 already keep a practice only while it measurably helps).
- **def07** (AGI024): reverted. Removed: "it and, where the harness observed it, who drafted it (a person, or a model and run); otherwise 'drafter not observed'." (now "it.")
- **de22** (ECO030): reverted. Removed: "a contract whose"; "exceed its" (now "above the run's"); "is refused" (now "make the run end"); "acceptance," (now "once under de28's floor rule,"); "The contract sets how many judgings per check the limits must cover."
- **de29** (ECO032): deleted (invoice reconciliation; th17 already places checks against outside evidence outside the guarantees).
- **th22** (SKE064): reverted. Removed: "So confinement and isolation come before every other guarantee that bounds effects, whether or not competence keeps rising."
- **de27** (SCA079): kept (override). records every principal decision with its trigger: the only way Eukhe can measure th12, the central bet; independently an improvement

Kept as independent improvements or already superseded: 40 repair parts (listed in `reverts.json` with the reason each).

The reverted ledger is v6r (`ledger/ledger.yaml`), the ledger round 7 attacks. It also carries the owner's input on decision 1 (def15, de28, de22; `designs/default-limits.md`).
