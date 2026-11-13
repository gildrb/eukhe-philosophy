# Reader test: results

Three fresh readers per run (`completion`, model "slow", stateless; prompt opens "You are a subagent. Don't run memo." and holds only the text and the questions). Grading: one "slow" grader call per reader against the key in `questions.md` (1 = every element of the key, nothing contradicting it), spot-checked by hand. Raw outputs, prompts and the exact texts tested: `answers.json`.

## Run 1 (draft, 9208 bytes)

|Q|R1|R2|R3|
|---|---|---|---|
|1|1|1|1|
|2|0|0|0|
|3|1|0|1|
|4|1|1|1|
|5|1|1|1|
|6|1|1|1|
|7|1|1|1|
|8|1|1|1|
|9|1|1|1|
|10|1|1|1|
|11|1|1|1|
|12|1|1|1|
|total|11|10|11|

Misreadings:
- Q2, readers 1-3: none said that a guarantee holds against agents acting through effects. The draft put that clause only in statement 1; readers answered from the definition of guarantee, which lacked it. Misread by 3 of 3: fixed.
- Q3, reader 2: omitted that "verified" also means no qualifier applied. 1 of 3: not fixed.

## Fix

- Definition of guarantee: now "holds against agents acting through effects, for every model output, relative to the trusted base". Statement 1 now opens with the condition for programs only, so the clause is stated once.

## Run 2 (final text, 8998 bytes)

|Q|R1|R2|R3|
|---|---|---|---|
|1|1|1|1|
|2|1|1|1|
|3|1|1|1|
|4|1|1|1|
|5|1|1|1|
|6|1|1|1|
|7|1|1|1|
|8|1|1|1|
|9|1|1|1|
|10|1|1|1|
|11|1|1|1|
|12|1|1|1|
|total|12|12|12|

No misreadings.

## Edits between run 1 and run 2 besides the fix

Trims to reach 9 KB (wording only; conditions cut from the text stay in the ledger under the ids cited beside them), and two terms used before definition were defined: core (def04) and worker (def05). Two run-2 attempts on intermediate texts are kept in `answers.json` (`superseded_run2_attempts`): scores [11, 12, 12] and [12, 12, 11]; each had one single-reader miss (Q7: attached "recorded unset and listed in the report" to today's behaviour; Q3: omitted the qualifier clause). The Q7 sentence was reordered ("zero, recorded unset and listed in the report (today: unlimited)") before the final run.
