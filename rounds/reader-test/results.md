# Reader test: results (text from ledger v9/v10)

Three fresh readers per run (`completion`, model "slow", stateless; prompt opens "You are a subagent. Don't run memo." and holds only the text and the 12 questions in `questions.md`). One fresh grader call per reader against the key (1 = every element of the key, nothing contradicting it). Raw prompts, answers, grades and each tested text: `answers.json`.

|run|bytes|R1|R2|R3|misread by two or more|fix before next run|
|---|---|---|---|---|---|---|
|run1|8189|10|8|9|Q2, Q3, Q7|Q2: "covers what agents do through effects" added to the definition of guarantee; Q3: "No label says the result meets the intent; that is at best measured" added to label; Q7: value 8 now says never unlimited, never zero, account ceiling binds all runs; key of Q1 made examples optional, key of Q2 dropped "relative to the trusted base" (no longer a term)|
|run2|8154|10|11|11|Q3|Q3: "Verified means every check confirmed and no qualifier applies"|
|run3|8193|10|11|10|Q2, Q8|Q8: "M exceeds 1 exactly when D0 exceeds D1: the guarantees remove more decisions, acceptance included, than they add"; Q2: scope paragraph opens with what guarantees are about|
|run4|8174|11|11|11|Q2|Q2: scope paragraph adds "cover what agents do through effects"|
|run5|8175|11|11|11|Q2|not fixed (request budget): Q2|

Final text (`proposed/PHILOSOPHY.md`, 8175 bytes): 11, 11, 11 of 12. Residue: Q2 (two readers answered from the scope paragraph and left out that a guarantee may be a bound a trusted part enforces, which the definition states); Q12 (one reader left out "wait or refuse"; the text says only "the declared safe default").
