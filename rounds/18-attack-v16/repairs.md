# Round 16 (attack on v16): defects and repairs

Landed objections grouped by a blind clusterer into root defects; a defect's severity is the highest final severity of its members.

|defect|severity|statements|failure|objections|repair|
|---|---|---|---|---|---|
|K1|high|tm8, df7, ds2|tm8 rests in-scope reversibility on an unobserved declaration filled by the shipped interactive default, which df7 excludes as a basis for guarantees since it is not set on the principal channel (and it rests on an unstated empirical premise).|MAT070, HOS126, LOG002, DIM143, FOR087, AGI019, ENG046|replace df7, replace tm8, replace ds9|
|K3|high|df8, tm1, va3|df8 and tm1(b) protect entries anchored before an isolation loss against any held digest, while va3 protects only what a pre-loss notice and digest bind, so the two rules conflict.|LOG003, HOS123, MAT069|replace va3, replace df8, replace tm1|
|K13|high|tm8|Writes to the harness-owned copy for non-interactive runs fall outside the work scope by real location, so tm8 makes them irreversible and refuses them.|HOS124|replace tm8|
|K36|high|ds2, ds9|'Highest mark' provider grant is ambiguous between every mark and only default-derived marks (sr120 vs sr181).|HOS127|replace ds2, replace ds9|

## Edits

- replace df7 (K1): df7 admitted only declarations set on the principal channel, while tm8 rests on the observation declaration the shipped interactive default fills under va8 (owner decision D17). Guarantees are now relative to filled declarations too, each relative to its recorded setter. This narrows: a guarantee now rests on more stated declarations. tm9's 'a contract declaration' now covers a wrong filled declaration as well. Paid by: Cut 'Measured property: ... sr105.' wording kept; paid by deleting ds9's sentence on in-scope writes and by shortening tm8's citation list
- replace tm8 (K1, K13): K1: tm8 cited ds2, a DESIGN that is not among its deps. It now cites va8, and the reversibility claim is stated as relative to the filled declaration and its setter. Whether outside processes really observe the scope is named as outside the guarantee. K13: the non-interactive harness-owned copy (sr73) sits outside the scope by real location, so tm8 would have refused every write to it. Writes there are now not irreversible, only relative to the trusted base keeping outside processes away from the copy. Paid by: Citation list (sr45, sr54, sr85, sr139, sr171, sr195) shortened to (sr45, sr139, sr195); ds9's in-scope-writes sentence deleted
- replace va3 (K3): The ledger now has one rule for what stays protected after isolation is lost. Protected is what an anchor and a head digest bind, where the digest reached the principal on the principal channel before the first effect that could break isolation. sr179's notice is one such delivery, and a digest held from an earlier summary is another. Everything else, the 'not isolated' qualifier included, is unprotected. Paid by: Same length as before; 'a loss notice and' replaced by the parenthetical
- replace df8 (K3): df8 counted any held digest, including one handed over after the loss, which could bind a forged prefix. It now counts only a digest that reached the principal before the first effect that could break isolation, matching va3. Paid by: Wording otherwise unchanged; net growth paid by the ds9 deletion
- replace tm1 (K3): The tm1(b) exception is narrowed to the same pre-loss digest rule as df8 and va3. df8 is added to deps. Paid by: Derivation step 3 shortened
- replace ds2 (K36): 'The highest mark' had two meanings. The shipped interactive provider grant is now defined once: every mark except those derived from marks set on the principal channel above the default. sr197 brings sr51 and sr120 in line with that wording. Paid by: ds9's in-scope-writes sentence deleted
- replace ds9 (K36, K1): ds9's claim that principal-set marks leave only under principal-set grants did not hold for output of unconfined program runs, whose origin is unknown. That case is now named as outside the guarantee. The sentence saying in-scope writes reach outside observers only if the declaration is wrong is deleted: tm8 now places that question outside the guarantee. Paid by: Deleted sentence 'In-scope writes reach outside observers only if the unobserved declaration is wrong (tm8, tm9, sr100).'

## Moved to spec rows

- sr197 Shipped provider mark grant, one meaning (refines sr51, sr120, sr181) (basis ['ds2', 'ds9', 'tm11']): The shipped interactive provider grant covers every mark except data derived from a mark set on the principal channel above the default mark (sr181). In sr51 and sr120, 'the highest mark' reads so, and sr120's report line reads 'the provider may have received data at every mark not set by you'. Output of an unconfined program run is not known to be free of principal-set marks. Where such a run could read principal-marked data, the report's first line says that data may have reached the provider.

## Budget pass 1

- replace df3: Deleted a restatement: the earlier sentences already rule out an operator's declaration as a term (only terms set on the principal channel or filled under va8 count), and sr126 states it.
- replace df8: Shortened the pre-loss exception, which repeated va3, to a pointer to va3; va3 still holds the full condition.
- replace df10: Deleted a restatement: tm4 already states that a law check without a listed binding has measured strength.
- replace tm1: Shortened the restated pre-loss condition in (b) to the term df8 and va3 now carry; the condition is kept.
- replace tm3: Shortened the sentence on judging counts; sr194 holds the scope detail.
- replace tm4: Removed '(oracle files included)', which sr191 already holds, and shortened the derivation to the steps that use its deps.
- replace tm5: Moved the parked-run detail (what is held, notice bounds) to the sr04 and sr05 pointers, where it already sits.
- replace tm8: Deleted the closing sentence, which restates that (i) is relative to the declaration, and shortened the derivation. D17 is kept: the shipped interactive declaration, its setter on the report's first line, and no declaration for other kinds.
- replace ds2: Tightened the wording. The provider mark grant's exception now points to sr197 instead of repeating it. The settled content is kept: grant defaults per kind of run recorded as filled, the interactive list, D17, D18, other kinds get neither, and the no-provider report.
- replace ds8: Shortened the scaling argument; the same claims are kept.
- replace ds9: Deleted the clause on unconfined output, which restates sr197 (already in ds9's spec rows).
- replace ds10: Shortened the scaling argument.

Only high defects are repaired (stop rule M1); medium defects feed `backlog.md`.

Judging and clustering ran in one session; that session was lost during the repair, and the repair was re-run from the saved `verdicts.json` and `defects.json`.
