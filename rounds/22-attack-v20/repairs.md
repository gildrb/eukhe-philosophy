# Round 20 (attack on v20): defects and repairs

Landed objections grouped by a blind clusterer into root defects; a defect's severity is the highest final severity of its members.

|defect|severity|statements|failure|objections|repair|
|---|---|---|---|---|---|
|K4|high|tm4|tm4 says without condition that held-out check content never reaches a provider that may carry it to the worker, yet sr63 sends it to such a provider and only measures non-disclosure, and no dep supports a refusal.|FOR089, MAT074|replace tm4|
|K17|high|tm10, va6|tm10 and va6 say a recorded effect launches at most once while allowing a deduplicated relaunch and a late launch by a superseded owner, so 'at most once' holds per start record, not per effect.|LOG002, MAT071|replace tm10, replace va6, replace ds5|

## Edits

- replace tm4 (K4): Narrows the held-out guarantee to what sr63 delivers: content is never sent to the worker; sent to a provider the worker uses that does not declare no shared state, non-disclosure is only measured. Derivation now grounds that branch in va5 instead of citing a reason the claim could fail. Paid by: The unconfined-judging qualifier list is replaced by a reference to sr206 (which states 'unconfined' and 'not isolated'), and the sr12/sr63/sr75 citation is split rather than repeated.
- replace tm10 (K17): Narrows 'at most once' to what fencing delivers: one launch per acknowledged start record. A va6 further start makes the effect take hold at most once only relative to the declaration or answer relied on; without one, it launches at most once. A superseded owner's late launch is named. Paid by: Deleted the clause 'a superseded owner can launch no effect whose start it had not written', which the first sentence implies; shortened 'as relayed from its target' and 'the owner current at that acknowledgement'.
- replace va6 (K17): Removes the contradiction between 'one launch' and a permitted relaunch: an allowed effect authorises one launch per start, and a relaunch is a further start under the same ruling. Paid by: Paid by the tm10 cuts (deleted redundant superseded-owner clause and shortened phrases).
- replace ds5 (K17): ds5 relied on the per-effect 'at most once' claim; narrowed to one launch per start, per tm10. Paid by: Shorter than the phrase it replaces.

## Budget pass 1

- replace df1: Sub-appointment and recording detail lives in sr62 and sr157; keep only the references.
- replace df3: The sentence on agent-set terms restates va2; its recording detail (agent as setter) moves to sr213.
- replace df4: Held-out non-disclosure is stated in tm4; remove the restatement.
- replace df6: Mechanism details (one transmission per launch, clock uses) live in sr165 and sr33; keep references only.
- replace tm1: Shorten derivation; every dep still cited.
- replace tm2: Shorten derivation; every dep still cited.
- replace tm3: Shorten derivation; every dep still cited.
- replace tm4: Tighten the held-out provider clause and the derivation; conditions and every dep kept.
- replace tm5: Shorten derivation; every dep still cited.
- replace tm7: Shorten derivation; text (including the before-confinement clause) unchanged.
- replace tm8: Shorten derivation steps 3, 6, 7; text (D17 declaration and setter on first line) unchanged; every dep still cited.
- replace tm9: Shorten derivation; every dep still cited.
- replace tm10: Shorten derivation steps 2-4; text (no clock) unchanged; every dep still cited.
- replace tm11: Shorten derivation step 3; every dep still cited.
- moved sr213 Agent-set terms recorded (from df3): Terms an agent sets under va2 bind only the task it starts, inside its own task, and are recorded with the agent as setter (sr130); the report names their author.

Only high defects are repaired (stop rule M1); medium defects feed `backlog.md`.
