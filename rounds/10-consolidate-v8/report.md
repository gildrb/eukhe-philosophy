# Consolidation: ledger v8 to v9

Rounds 1-8 did not converge: repairs added conditions faster than statements were cut (66 KB at v6r, 98 KB at v8; about 100 medium landings per round at that size). This phase cut the ledger to a hard budget before any further round.

## Budget and result

|kind|budget|v8|v9|
|---|---|---|---|
|THEOREM|at most 12|27|12|
|PREMISE|at most 20|23 (one retagged AXIOM)|15|
|AXIOM (values)|at most 8|11|8|
|DEFINITION|only terms other statements use|29|13|
|DESIGN|grouped per decision|30|13|
|PRACTICE||5|1|
|statements||125|62|
|ledger view (bytes, what attackers and judges read)||97033|65864|
|ledger.yaml (bytes, with history)||113549|69345|
|spec rows to write (moved detail)||0|28|

## Method

1. Grouped v8 statements by the Eukhe decision they drive: core and scope, budgets, checks and labels, record and once, authority and grants, attention and liveness, irreversibility, data, confinement, wrong goals, the bet.
2. Per group kept one or two statements; the rest became clauses of those statements or spec rows (`spec-rows.md`, sr ids: summary format, park bounds, key semantics, price tables, compatibility window, approval binding, and the like).
3. Merged premises that did the same work (pr02a, pr02b, pr02c and pr13 into pm2; pr03a and pr03b into pm3; pr05 and pr10 into pm5; pr11a-c into pm10; pr01 and pr18 into pm1).
4. Recorded every cut and merge with its destination: `map.md` (125 rows, none unmapped).
5. Support audit: two fresh blind auditors per pass, one rebuilding every theorem and design from its listed dependencies (with the dependency graph), one checking every v8 statement's content and support against v9 and the spec rows. Findings were repaired and a fresh pair audited again.

|audit pass|derivations (high / medium / low)|coverage (high / medium / low)|
|---|---|---|
|1|1 / 14 / 15|7 / 14 / 4|
|2|0 / 0 / 0 (+22 unrated)|1 / 8 / 8|
|3|1 / 10 / 11|0 / 2 / 15|
|4|0 / 0 / 0 (+18 unrated)|0 / 6 / 9|
|5|0 / 5 / 8|0 / 3 / 8|

## Open points settled in v9

- **Clock under the lease that fences a superseded owner.** v9 does not rely on time: tm10 rests on storage that accepts writes only from the current owner, so a superseded owner can write no new start and launch no new effect; a start it wrote before the takeover may still launch late and is reported interrupted. va6 never relaunches on elapsed time; key windows counted on the harness clock do not make a relaunch safe (sr01). The lease clock, its rate bound and the launch-delay bound are gone from the trusted base. The harness clock stays trusted only for deadlines and for the time bounds of stops, parks, notices and owner-loss detection (df6, sr33).
- **Billing after a lapsed lease.** A launched effect's reservation is released only by its usage report or an authoritative answer from its target; no change of owner releases it; a takeover releases only reservations with no recorded start (tm2, sr02). One that never settles stays held and is listed in the report.
- **Grants before confinement.** Until confinement is in force, grants and stops bound only the effects the core decides: not what programs already started do, nor where a decided effect lands while an unconfined program runs; the report says so (tm7).
- **The symbol k.** Dropped: the decisions spent setting terms the guarantees need are part of h (tm12, pm13).
- **Unset limits (owner's decision D1 = 1f).** va8: no message is refused or held for a missing term and nothing is asked before starting; an unset spend or time limit, attention or commitment allowance, or default mark takes the principal's standing profile, else the shipped default, recorded as "shipped default, not set by the principal"; never zero, never unlimited by omission. df5 defines the shipped default (no unlimited and no zero value); ds2 states acceptance, the account ceiling as the bound across runs, the first report line naming each limit's source, and that the source never changes the label; the floor rule applies only to a limit the principal sets. Grants and the irreversible allowance are authority, not budget, and stay none when unset.

## Scaling

No statement carries SUPERLINEAR: no premise of v8 or v9 delivers it. The bet is stated apart from the statements (`bet` in the ledger): M rises with competence; status not derived; needed: S_G grows while h and rho S_G grow more slowly than (1 - rho) S_G, with M below 1/rho; measurement through ds13 (every principal decision recorded with its cause); falsifier: by 2028-12-31, across two model generations at least 12 months apart, on matched task classes with at least 200 accepted contracts each, measured M does not rise.

Notes on the audit table: passes 2 and 4 of the derivation auditor returned findings without severities; its summaries state no high finding in pass 4 and list only medium and low issues in pass 2. Every finding of passes 1-4 was repaired or answered in the next version; the 8 medium findings of pass 5 were repaired (tm4 reuse as a possibility, pm9 stores and models, tm5 stalled agents, starvation and messages, tm6 per account, tm12 equal-arms condition, ds6 stop or end with teardown, ds7 deps, ds13 comparison arm) and that text is v9; round 9 is its next audit. Pass files: `audit-pass1.json` to `audit-pass5.json`.

Size: the ledger view fell from 97 KB to 66 KB and statements from 125 to 62. The audits added back derivation steps and conditions (the view was 52 KB after the first cut); every addition answered a lost condition or a missing premise, and 28 spec rows hold detail that left the ledger. From round 9 on, the repairer works under the hard budget (`scripts/v2/lib6.py`: caps, no growth in view bytes, detail to spec rows, a shrink pass when over).

Sources: `build_v9.py` (the statements as written), `spec_rows_v9.py` (spec rows and the map).
