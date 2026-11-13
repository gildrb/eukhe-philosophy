# Round 17 (attack on v17): defects and repairs

Landed objections grouped by a blind clusterer into root defects; a defect's severity is the highest final severity of its members.

|defect|severity|statements|failure|objections|repair|
|---|---|---|---|---|---|
|K1|high|va8, df5|va8 forbids any filled term being zero by omission, while df5 and the shipped default fill allowances (the irreversible value cap included) with zero; only spec row sr169 makes the exception.|MAT072, LAW099, LOG002, FOR091, HOS126, DIM143|replace va8, replace df5|
|K8|high|tm8, ds2|tm8(i) requires that isolation keep the snapshot, but the shipped interactive default runs unconfined programs that break isolation, yet in-scope writes are still counted reversible.|FOR090|replace tm8|

## Edits

- replace va8 (K1): va8 forbade any filled term being zero by omission, contradicting df5, sr51, sr112 and sr133, which fill allowances with zero. The axiom now restricts the no-zero rule to limits and time or count bounds, and states that a filled allowance may be zero. The exception now lives in the axiom, not only in sr169. Paid by: The list of unset terms is shortened to bare nouns, which also drops 'every ... the contract fixes'. The cut is about as long as the added exception clause, and the df5 cut covers the rest.
- replace df5 (K1): va8 now states that a filled allowance may be zero, so the parenthetical naming the irreversible value cap is redundant and is dropped. The definition stays consistent with va8. Paid by: This edit is itself a cut: it deletes '(the irreversible value cap included)', which pays for the net addition in va8 and tm8.
- replace tm8 (K8): tm8(i) was narrowed. The snapshot condition holds only while isolation holds. From the first effect that breaks isolation (sr179), such as an unconfined program run under the shipped interactive default, whether later in-scope writes are reversible is outside the guarantee, and the report's first line says so. sr100 keeps those writes uncounted, so it no longer conflicts with the theorem. Paid by: (i) drops 'and its recorded setter' because the first line already names the setter. The allowance sentence drops 'the principal sets'. With the va8 and df5 cuts, this keeps the ledger no longer than before.

## Budget pass 1

- replace tm11: Move the program-run mark mechanism (confined join, unconfined highest mark) to spec row sr199; the guarantee keeps its pointer.
- replace df5: Delete the recording clause, a restatement of va8 (which records filled values as 'shipped default, not set by the principal'); D1's unlimited default stays.
- replace tm8: Shorten derivation step 2 to the steps that use deps; text, D17 declaration and conditions unchanged.
- moved sr199 Marks on program-run outputs (from tm11): A confined program run's sends, in-scope writes and returns carry at least the join of its agent's mark and its read grants' marks, and go only where that join is granted. An unconfined program run's returns and in-scope writes carry the highest mark (sr92); under the shipped interactive default the configured provider's highest-mark grant (sr120, sr197) lets model requests continue after such runs, and no other destination gains a grant from this.

Only high defects are repaired (stop rule M1); medium defects feed `backlog.md`.
