# Round 22 (attack on v21): defects and repairs

Landed objections grouped by a blind clusterer into root defects; a defect's severity is the highest final severity of its members.

|defect|severity|statements|failure|objections|repair|
|---|---|---|---|---|---|
|K8|high|df9|df9's real-token exception lets a confined program reach trusted-base parts hosted remotely (anchor store, principal channel) and break isolation with no notice.|AGI018|replace df9|
|K13|high|ds9, df12, tm11|ds9 decides what may leave by where a mark came from (principal-set), but df12 and tm11 track only the mark's level, so the rule cannot be computed and shipped grants let principal-marked data out.|LOG001, MAT076|replace ds9, replace tm11|

## Edits

- replace df9 (K8): Narrows isolation: a real token (sr201) is excepted from 'cannot read credentials' only when the release's trusted list shows it reaches no trusted-base part, and trusted-base parts reachable through a held credential count wherever hosted. A program run holding any other real token breaks isolation by definition, so the anchor-store / chat-gateway counterexample is no longer labelled isolated. The notice trigger is the new spec row sr214. Paid by: Dropped 'running or later' (sr210 covers it) and 'that identity is reset or attested per' → 'reset or attested'; tightened the listed-mechanism and confinement-in-force sentences; 'a ruled write of content that processes outside the run execute' → 'a ruled write that outside processes execute'.
- replace ds9 (K13): Option (b): the rule that principal-set marks need principal-set grants cannot be computed from df12's level-only marks, and the shipped grant contradicts it. Weakened: data leaves only through a destination granted for its level. The origin of a mark is not tracked, so the shipped interactive provider grant may send principal-marked data to that provider, which is reported. The origin rule (sr181) is deleted by sr215, not given a new tracking mechanism. Paid by: Removed the origin clause 'and data marked there above the default mark only under a grant set there (sr181, sr197)'; spec_rows sr181 and sr197 replaced by sr215; tm11's mark sentences shortened (see the tm11 edit).
- replace tm11 (K13): States that marks propagate as levels only, with no origin, so tm11 no longer suggests a provenance distinction that ds9 or sr197 could rely on. Program-run detail now cites the rows (sr196, sr199) instead of being restated. Paid by: Dropped 'across agents and stores' and the sentence on program runs' marks; both are in sr196 and sr199, now cited in place.

## Moved to spec rows

- sr214 Real tokens and remote trusted-base parts (refines sr179, sr201, sr210) (basis df9, df6, va3, tm1): Starting a program run that holds a real token (sr201) is an effect that can break isolation, and the pre-loss notice (sr179) comes first. The exception is when the release's trusted list shows the token's scope reaches no trusted-base part and not the principal channel's service (examples: the anchor store, ledger backends, the channel's messaging service, registries that check environments are built from). In sr179 and sr210, trusted-base parts reachable through a credential a run holds count wherever they are hosted; 'on the machine' reads so. The report names each such token and its listed or unlisted scope.
- sr215 Marks are levels; origin not tracked (replaces sr181 and sr197's exception) (basis df12, tm11, ds9, va2, va3, ds2): A mark is a level only (df12). A grant for a level covers all data at that level, whatever set the mark. Under the shipped interactive provider grant at the highest mark (owner decision D18), data the principal marked above the default may reach the configured provider through ruled model requests, whether an agent read it directly or through unconfined program output. The report's first line says 'the provider may have received data at every mark, yours included'. A principal who wants marked data kept from that provider sets the provider's grant on the principal channel below that level (va2). sr181 is deleted; sr197's exception for principal-set marks is deleted and its report line reads as above; sr199 stands.

## Budget pass 1

- replace df9: Deletes a restatement: the clause that content executed outside sr211's classes is outside the guarantee already appears word for word in sr211, which df9 lists among its spec rows. Also drops a duplicate sr119 citation, since the same sentence cites sr119 again. Saves 74 bytes.
- replace tm2: Drops 'relayed,' from the sr147 citation; sr147 already says the departure is reported as relayed. Saves 9 bytes. Every condition and dep is unchanged.
- replace tm3: Drops '(tm12 step 4)' from the scaling argument; df13 says scaling fields use tm12's terms without listing tm12. Saves 14 bytes.
- replace tm5: Drops two redundant citations. sr71 refines sr35, which stays cited, and sr71 is still listed under ds7. 'tm2;' is dropped from the parenthesis because tm2 stays a dep and step 1 of the derivation uses it. Saves 11 bytes.
- replace tm8: Drops citations the remaining ones already cover. sr139 refines sr45, and sr208 cites sr113. Both sr45 and sr113 stay listed under ds8. Saves 13 bytes. Every condition is kept, including the D17 interactive shipped-default declaration.
- replace tm12: Moves the counting rule 'not caused by a crash' out of the S_G symbol list. sr144 already holds it: owner loss caused by a crash counts as a crash, and S_G still cites sr144 for one class per incident. Saves 22 bytes. The M condition and derivation are unchanged.

Only high defects are repaired (stop rule M1); medium defects feed `backlog.md`.
