# Reader test: questions and answer key

Text under test: `proposed/PHILOSOPHY.md`. Each reader gets only the text and the 12 questions (prompt in `answers.json`).

1. **Q:** What is an effect, and how does it differ from a consequence?
   - **Key:** An effect is an action an agent submits to the core, which decides it (program run, write, request, payment, new agent). A consequence follows outside the core's decisions, e.g. what a program does after it starts.
   - **Ledger:** def03
2. **Q:** Against what does a guarantee hold, relative to what, and under which conditions does it hold against the programs agents run?
   - **Key:** Against agents acting through effects, for every model output, relative to the trusted base (storage, clocks, provider usage reports, tool contracts, operating system, toolchain, code carrying out decisions). Against programs (and worker code in checks) only while isolation holds and a listed mechanism confines them.
   - **Ledger:** def08, def14, th19
3. **Q:** What does the label "verified" tell the principal, and what does it not tell?
   - **Key:** Every check of the contract was confirmed and no qualifier applies (e.g. confinement and isolation held). It confirms those checks only; it does not say the result meets the intent, which is at best measured.
   - **Ledger:** def10a, def29a, th02, th04
4. **Q:** A run ends with one check refuted and another undecided. What is its label?
   - **Key:** Failed (a refuted check takes precedence).
   - **Ledger:** def10a
5. **Q:** What does a spend or time limit bound, and what does it not bound?
   - **Key:** The metered spend and time put at risk if the goal, a check or the model is wrong. It is not a forecast of cost and does not bound damage (nor unmetered cost).
   - **Ledger:** th03
6. **Q:** The principal sets a limit that cannot pay even for one judging of every check. What happens to the run?
   - **Key:** If it is below the floor (one minimal request, the final-answer reserve, one judging of every check), the contract is still accepted; the run ends at once, spends nothing, and its report states the arithmetic.
   - **Ledger:** de28, de22
7. **Q:** A spend dimension was neither set, nor declared unlimited, nor copied from an adopted profile. What value does it take under this text, and what does the harness do today?
   - **Key:** Zero, recorded as unset and listed in the report (so the run ends at once). Today an unset dimension is unlimited.
   - **Ledger:** de28, def15
8. **Q:** What does M measure, and exactly when is M greater than 1?
   - **Key:** The factor by which guarantees multiply the work a principal can delegate per decision (D0/D1, per accepted contract of fixed work). M > 1 exactly when h + k + a1 < (1 - rho) S_G + a0.
   - **Ledger:** th12, pr14
9. **Q:** Does a growing class of failures that the guarantees bound always raise M? Is it established that M rises with competence?
   - **Key:** No: it raises M only while M < 1/rho. Whether M rises with competence is measured, not established (no premise gives it).
   - **Ledger:** th12, def20
10. **Q:** Which principles are SUPERLINEAR in competence, and why? What happens to the scaling classes if competence stalls?
   - **Key:** None; no premise says h, k and rho S_G grow more slowly than a bounded class. If competence stalls (pr01 false), all are CONSTANT.
   - **Ledger:** def20, pr01
11. **Q:** Name three things the harness does not guarantee.
   - **Key:** Any three of: that the result meets the intent (at best measured); what programs do inside or, before confinement, beyond their bounds (grants and stops bound decided effects, not running programs); damage or unmetered cost (limits); covert channels (measured); anything against programs while isolation/confinement fail; that M rises.
   - **Ledger:** th02, th03, th07, th19, de12, th12
12. **Q:** The harness asks the principal for an approval and nobody answers. What happens?
   - **Key:** The pre-declared safe default applies (wait or refuse), never a yes.
   - **Ledger:** de09
