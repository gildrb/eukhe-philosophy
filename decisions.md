# Decisions for the owner

Axioms and bets the ledger cannot derive. Each: the question, the options, what follows for specs and laws. Ids point to `ledger/ledger.yaml`.

## Values

1. **Unset limits (def15, de28).** Must every spend and time dimension be set or declared unlimited before a run starts?
   - Yes (fail-safe, ledger default): B1 changes ("a dimension without a limit is unlimited" becomes "refused at acceptance"); a law `contract_refuses_unset` (a contract with an unset dimension is refused, state unchanged). `/loop` and autoresearch need an explicit `unlimited`.
   - No (today): unset means unlimited; th03(f) then holds only per set dimension, and the summary must say which dimensions were unlimited.
2. **Label when programs are unconfined (def10, th19).** Today every run is unconfined.
   - "checks passed, unconfined" until confinement exists (ledger default, follows from ax03): V4, V10 and `verify_label_is_spec` change; every built `verified` becomes the new label; exit code under V10 unchanged or changed is a further choice.
   - Keep `verified` and state "unconfined" in the summary only: weaker; the label alone over-claims under th19.
3. **Model judges (th05, def10).** May a judge's yes count toward the top label?
   - Yes, and the label lists "judge" among the confirming kinds (ledger default).
   - No: a judge can only refute (a model's verdict makes a run stricter, never more permissive); runs whose only checks are judges end unverified. Strongest against judge collusion; costs every run without a command or proof check.
4. **Irreversible effects (th08, de08).** Who declares read-only operations, and what is the allowance?
   - Tool contracts declare read-only operations; everything else reaching outside a harness-held snapshot is irreversible; allowance per class as a count, plus a currency cap for money-moving effects; unset is zero (ledger default). With no confinement, every program run with network or outside writes needs the allowance or an explicit "unconfined runs" grant: today's `bash` becomes a granted class.
   - Count only effects with a declared class; undeclared effects are approved per call: closer to today's approvals, but an agent can route around the count.
5. **No principal present (de09, de23).** When a decision needs the principal: wait (park, deadline runs), refuse and continue, or end the run? The ledger fixes "never a yes"; the rest is a contract field with a default to choose.
6. **Autoresearch past confirmation (ax04).** Default stop at the first confirmed judging point, with a contract option to keep improving until a limit or a stop (ledger), or keep improving by default for autoresearch only.
7. **Tie-break (ax04 (4)).** Less spend before an earlier end (ledger), the reverse, or a per-contract order.
8. **Software delegates on the principal channel (def19).** Allowed with cumulative bounds (ledger), or persons only. Software delegates make unattended approval possible and are steerable by what they read (pr17).
9. **Producer neutrality.** Is it a value that the contract, checks, limits and record stay independent of the model vendor and of whether the producer is a model or a search procedure (def02)? The ledger assumes yes; a vendor-specific harness would not need th16's separation.

## Bets (premises the owner accepts or rejects)

10. **Competence keeps rising through 2029 (pr01).** No guarantee needs it; it decides only whether the multiplier M of th12 rises or stays constant. The ledger keeps a dated, saturation-proof falsifier; the alternative is to state no forecast at all.
11. **The multiplier condition (th12).** M rises with competence only while unbounded failures (content gaming, gaps between checks and intent) do not outgrow the fall in competence failures. The bet is that held-out checks and law checks (th05, th14) move enough failures from unbounded to bounded. If not, Eukhe's value is constant, not rising.
12. **Law checks lower acceptance attention (pr11b, pr11c).** If accepting a law costs less than reading the work, law checks raise the ceiling of th12; if not, they stay a core-only tool.
13. **Confinement holds (pr15).** Every guarantee beyond effects rests on the listed confinement mechanism. Which mechanism (per OS), and is building it before the planned security, record and orchestration pillars the right order (th22)?
14. **Attention is the binding resource (th06).** If accepted, an attention allowance (de09) and a bound on unobserved commitment (de25) become requirements; both are gaps today.
