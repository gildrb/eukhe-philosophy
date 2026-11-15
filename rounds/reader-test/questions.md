# Reader test: questions and answer key

Text under test: `proposed/PHILOSOPHY.md` (from ledger v9 and later). Each reader gets only the text and the 12 questions (prompt in `answers.json`).

1. **Q:** What is an effect, and how does it differ from a consequence?
   - **Key:** An effect is an action an agent submits to the core, which decides it (e.g. program run, write, message, request, payment). A consequence follows outside the core's decisions, e.g. what a program does once started.
2. **Q:** What is a guarantee about, for which model outputs and under which condition does it hold, what does it cover, and when does it also cover what the programs agents run do?
   - **Key:** It is a statement about the core's decisions (rulings) and record, or a bound a trusted part enforces from a ruling; it holds for every model output (including a model that does not cooperate), while isolation holds, and covers what agents do through effects. It covers programs only while confinement is in force.
3. **Q:** What does the label "verified" tell the principal, and what does it not tell?
   - **Key:** Every check of the principal was confirmed and no qualifier (such as unconfined) applies. It confirms those checks only; it does not say the result meets the intent, which is at best measured.
4. **Q:** A run's owner is replaced (for example after a crash) while an effect it started is in flight. What does the harness guarantee about that effect, and does the guarantee rely on clocks?
   - **Key:** It launches at most once: a launch needs its start durably written by the current owner, and storage refuses the replaced owner's writes, so each start launches at most once (a further start only when the target deduplicates or answers that the first will never take hold). Its outcome is unknown, so it is reported interrupted, and its reserved spend stays held. No clock is relied on.
5. **Q:** What does a spend or time limit bound, and what does it not bound?
   - **Key:** The metered spend and time put at risk if the goal, a check or the model is wrong. It is not a forecast and does not bound damage.
6. **Q:** The principal sets a limit that cannot pay even for one judging of every check. What happens to the run?
   - **Key:** The limit is accepted; the run ends without spending, and the report shows the arithmetic.
7. **Q:** The principal sets no limit at all and sends a first message. What happens, and how is the limit recorded? What does the harness do today?
   - **Key:** The message is not refused and nothing is asked. Limits are opt-in: unless the principal's standing profile turns limits on, the shipped default leaves the limit unlimited ("until finished"), recorded and shown with that source, never silently, and the report says the run had no limit. Today an unset limit is unlimited too (the shown source is what is new).
8. **Q:** What does M measure, and when is M greater than 1?
   - **Key:** The factor by which the guarantees multiply the work a principal can delegate per decision, for one accepted contract of fixed work (D0/D1). M > 1 when the decisions the guarantees add plus acceptance with the report stay below what they remove (h + a1 < (1 - ρ) S_G + a0); the text may state it as "when D0 exceeds D1".
9. **Q:** Does a growing class of failures that the guarantees bound always raise M? Is it established that M rises as models improve?
   - **Key:** No: only while M stays below 1/ρ. Not established; it is the bet, measured.
10. **Q:** Is any guarantee claimed to gain value faster than competence? What would show the bet false?
    - **Key:** No. By 2028-12-31, between registered model generations whose measured competence rose, measured M does not rise by the registered margin (with approvals, price and speed factored out), or rises only with a rising audited defect rate.
11. **Q:** Name three things the harness does not guarantee.
    - **Key:** Any three of: that the result meets the intent; what programs do beyond the decided effects before confinement (or inside their bounds); damage (limits bound metered spend); anything through prompts or guidance; that M rises; a liveness bound without a supervisor.
12. **Q:** The harness asks the principal for an approval and nobody answers. What happens?
    - **Key:** The safe default applies: the step is refused and the run continues (or, if the contract asks, the run waits until its deadline); never a yes.
