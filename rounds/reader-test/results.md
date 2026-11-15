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

# Reader test: text from ledger v16

Same protocol; code `scripts/v2/reader.py`; raw prompts, answers, grades and each tested text in `answers-v16.json`. Keys of Q10 (the bet's falsifier) and Q12 (the safe default, now named) follow ledger v16.

|run|bytes|R1|R2|R3|misread by two or more|fix before next run|
|---|---|---|---|---|---|---|
|run1|10065|11|11|11|Q2|Question ambiguous: all three read "for what does a guarantee hold" as "for which model outputs" and answered that, omitting what a guarantee is about, though the scope paragraph now opens with it (statement about rulings and record, or a bound a trusted part enforces). Q2 now asks separately what a guarantee is about and for which outputs it holds; its key adds "while isolation holds" (ledger v16)|
|run2|10065|10|11|11|Q2|Question still ambiguous: all three gave every element asked and omitted "covers what agents do through effects", which the question did not ask. Q2 now asks what a guarantee covers. Q3 (one reader): "at best measured" moved from the label term into the sound-report paragraph, where readers answer from|
|run3|10061|12|11|12|none|Q1 (one reader): the effect term now says an agent, or the harness, submits it to the core|
|run4|10090|12|12|12|none|formula: the middle dot replaced by ×|
|run5|10092|11|12|12|none|Q8 (one reader): "of fixed work" restored in the bet's first sentence (ledger tm12)|
|run6|10106|12|12|12|none|core sentence matched to ds11: laws proven where a proof is complete|
|run7|10132|12|12|12|none|final|

Final text (`proposed/PHILOSOPHY.md`, 10132 bytes): 12, 12, 12 of 12 in runs 6 and 7.

# Reader test: text from ledger v22

Same protocol and questions; Q4's key follows v20's narrowing (each start launches at most once). Raw prompts, answers, grades and the tested text: `answers-v22.json`.

|run|bytes|R1|R2|R3|misread by two or more|fix before next run|
|---|---|---|---|---|---|---|
|run1|12831|12|12|12|none|final|

Final text (`proposed/PHILOSOPHY.md`, 12831 bytes): 12, 12, 12 of 12.
