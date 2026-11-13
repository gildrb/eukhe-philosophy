# Reader test: questions and answer key

Text under test: `proposed/PHILOSOPHY.md` (from ledger v9 and later). Each reader gets only the text and the 12 questions (prompt in `answers.json`).

1. **Q:** What is an effect, and how does it differ from a consequence?
   - **Key:** An effect is an action an agent submits to the core, which decides it (e.g. program run, write, message, request, payment). A consequence follows outside the core's decisions, e.g. what a program does once started.
2. **Q:** For what does a guarantee hold, and under which condition does it also cover what the programs agents run do?
   - **Key:** For every model output (including a model that does not cooperate), about the core's decisions and record or a bound a trusted part enforces; it covers what agents do through effects. It covers programs only while confinement is in force.
3. **Q:** What does the label "verified" tell the principal, and what does it not tell?
   - **Key:** Every check of the principal was confirmed and no qualifier (such as unconfined) applies. It confirms those checks only; it does not say the result meets the intent, which is at best measured.
4. **Q:** A run's owner is replaced (for example after a crash) while an effect it started is in flight. What does the harness guarantee about that effect, and does the guarantee rely on clocks?
   - **Key:** The effect launches at most once: launch needs the start durably written by the current owner, and storage refuses the replaced owner's writes. Its outcome is unknown, so it is reported interrupted, and its reserved spend stays held. No clock is relied on.
5. **Q:** What does a spend or time limit bound, and what does it not bound?
   - **Key:** The metered spend and time put at risk if the goal, a check or the model is wrong. It is not a forecast and does not bound damage.
6. **Q:** The principal sets a limit that cannot pay even for one judging of every check. What happens to the run?
   - **Key:** The limit is accepted; the run ends without spending, and the report shows the arithmetic.
7. **Q:** The principal sets no limit at all and sends a first message. What happens, and how is the limit recorded? What does the harness do today?
   - **Key:** The message is not refused and nothing is asked; the limit comes from the principal's standing profile, else the shipped default (never unlimited, never zero), recorded as "shipped default, not set by the principal"; the account ceiling binds all runs. Today an unset limit is unlimited.
8. **Q:** What does M measure, and when is M greater than 1?
   - **Key:** The factor by which the guarantees multiply the work a principal can delegate per decision, for one accepted contract of fixed work (D0/D1). M > 1 when the decisions the guarantees add plus acceptance with the report stay below what they remove (h + a1 < (1 - ρ) S_G + a0); the text may state it as "when D0 exceeds D1".
9. **Q:** Does a growing class of failures that the guarantees bound always raise M? Is it established that M rises as models improve?
   - **Key:** No: only while M stays below 1/ρ. Not established; it is the bet, measured.
10. **Q:** Is any guarantee claimed to gain value faster than competence? What would show the bet false?
    - **Key:** No. Measured M not rising between two model generations at least 12 months apart, on matched tasks with at least 200 accepted contracts each, by 2028-12-31.
11. **Q:** Name three things the harness does not guarantee.
    - **Key:** Any three of: that the result meets the intent; what programs do beyond the decided effects before confinement (or inside their bounds); damage (limits bound metered spend); anything through prompts or guidance; that M rises; a liveness bound without a supervisor.
12. **Q:** The harness asks the principal for an approval and nobody answers. What happens?
    - **Key:** The safe default applies: the step is refused and the run continues (or, if the contract asks, the run waits until its deadline); never a yes.
