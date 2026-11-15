# Rounds 18+: the owner's decisions after round 17 (confinement design settled, flow over refusal for unconfined
# runs, placeholder credentials, the agent tree) join the settled points the repairer, the budget pass and the
# backlog narrowing keep. Load after lib8.py. Stop rule M1 and the round driver are lib8's (full_round16).

SETTLED18 = SETTLED16 + """
- ds10, df9, df6 (owner decisions D4, D5, D19, after round 17): the confinement design is settled (trusted base for confinement: Eukhe's own processes, one binary with no plugins, and its launcher; provider CLIs, credential helpers, file tools and external tools are confined program runs); a program that cannot be confined runs only under an explicit unconfined grant, which the interactive shipped default holds, so the principal's work proceeds labelled and reported unconfined ('checks passed, unconfined'), never refused; a run started without that grant (the principal asked for confinement) and every scheduled, loop or autoresearch run refuse such a program with the reason (sr200). Confinement in force does not include isolation, which is a separate fact.
- df9 (owner decision D20): credentials reach programs as placeholders that the proxy swaps for the real secret on requests to the credential's hosts; a program that cannot work with a placeholder holds the real token, named in the report (sr201).
- ds7 (owner decision D21): writing agents form a binary tree of disjoint scopes whose parent integrates the results; an agent waits only when nothing is pending (sr202, spec AT1-AT14 with laws).
- tm6, va8 (owner decision D1, applied to D13 after round 18): the unobserved-commitment allowance goes with the limits: unlimited under the shipped default, recorded and stated on the report's first line, set by the principal or by the opt-in limits profile (sr205); no shipped finite commitment bound."""
REPAIR16_RULES = REPAIR16_RULES.replace(SETTLED16, SETTLED18)
SHRINK16_RULES = SHRINK16_RULES.replace(SETTLED16.replace('\n', ' '), SETTLED18.replace('\n', ' '))
NARROWING_RULES = NARROWING_RULES.replace(SETTLED16, SETTLED18)
assert SETTLED18 in REPAIR16_RULES and SETTLED18 in NARROWING_RULES and SETTLED18.replace('\n', ' ') in SHRINK16_RULES
