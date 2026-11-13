# Round 15 (attack on v15): defects and repairs

Landed objections grouped by a blind clusterer into root defects; a defect's severity is the highest final severity of its members.

|defect|severity|statements|failure|objections|repair|
|---|---|---|---|---|---|
|K1|medium|pm12|pm12 claims overreach and overspend incidents per contract do not fall, though a competent model told its grants and budget plausibly stops submitting them, and 'near a limit' is not an incident.|AGI010|replace pm12|
|K2|medium|tm10|tm10's at-most-once 'launch' is undefined at transport level, so trusted carrying-out code (SDK/proxy retries) can deliver an effect twice after one start write.|ENG049|replace tm10, replace df6, replace ds5|
|K3|medium|va1, pm1, tm12|'Work' and 'scope' have no unit, so pm1(b)'s falsifier and tm12's 'W equal in both arms' are undecidable.|MAT075|replace df11, replace pm1, replace va1, replace ds13, replace bet|
|K4|low|pm18, ds3|pm18 decides nothing: ds3 offers law checks the same way and keeps the same label whether pm18 holds or fails.|MIN119|replace pm18, replace ds3|
|K5|medium|tm5, tm7|tm5/tm7 rely on a supervisor detecting owner loss within a bound without ending live runs, which an asynchronous failure detector cannot deliver (false suspicion).|HIS057|replace tm5, replace ds7|
|K6|medium|tm2, tm9, tm5, tm4, tm6|Theorem conclusions (exclusive release/overrun paths, acceptance ending the snapshot, no starvation within shares) follow only from spec rows, not from their listed deps.|MAT069, FOR090|replace tm2, replace df12|
|K7|low|tm9|tm9's scaling 'of' names acceptance attention, which is not an effect on M (decisions), so the label is ill-formed under df13.|SCA085|replace tm9|
|K8|low|va8, df5|va8/sr160 forbid count bounds filled as zero by omission while df5/sr51/sr112 fill allowances with zero, leaving zero-filled allowances both allowed and forbidden.|HOS126|replace ds2|
|K9|low|df13|df13's voiding rule only covers labels that start LINEAR or SUPERLINEAR, giving no correct outcome (e.g. CONSTANT) for a FALLS label like ds14 whose premise is falsified.|SKE063|replace df13|
|K10|medium|df6, va6, df3|df6 trusts tools' declarations without condition, while va6 and its realisations refuse a generic tool's declaration (and df3 both lists and excludes operator declarations as terms), so whether a relaunch or read-only classification is allowed is contradictory.|MAT072, LOO131, LOG003|replace df6, replace ds8|
|K11|medium|tm9|tm9's list of breach sources (core, trusted base, contract declaration) omits a wrong or incomplete law or spec, so a breach by a proven core goes unattributed.|HIS060|replace tm9|
|K12|medium|tm8|tm8 claims its per-effect, per-target count defeats bundling, but one effect with irreversible fan-out (bulk send) counts once and no value cap applies.|LOO134, HIS053|replace tm8, replace ds8|
|K13|medium|tm7|tm7 lets check worker code of the ending judging run, even unconfined, after a stop, though no dep requires it and an undecided 'stopped' verdict would do.|LOG004|replace tm7, replace ds6|
|K14|medium|ds13|ds13 presents per-account M as the principal's judge although most accounts are underpowered by sr69, and it leaves unsaid who pays for the unguarded arm and audits.|ECO032|replace ds13|
|K15|medium|pm18|pm18 joins a trend claim and a level claim, so falsifying the trend withdraws law checks even where the level benefit still holds.|SKE064|replace pm18|
|K16|medium|df4, tm4|A check environment built at judging time from sources the worker can influence counts as 'fixed' by its digest, so tm4 reports no unprotected input.|ENG048|replace ds3, replace tm4|
|K17|medium|tm4|tm4 does not say how the harness decides that a check runs no worker code, so implicitly loaded work-state files can steer an unqualified verdict.|ENG046|replace ds3, replace tm4|
|K18|medium|va4, ds9, tm8|In-scope writes under the unobserved declaration are not sends, so marked data reaches outside observers (sync clients, servers) through allowed writes, against va4(1)'s data bound.|AGI023, LOO133|replace ds9|
|K19|high|df8, va3, tm9|df8 protects facts bound by an anchor taken while isolation held (even after a loss), while va3 and tm9 protect only facts anchored before the loss.|HOS121|replace df8, replace tm1|
|K20|medium|va8, tm8, tm9|The record retention term (sr124), filled by default, is not tied to acceptance, unsettled holds or later disclosures, so the snapshot and record that tm8 and tm9 rely on can be deleted.|OPE037, LAW102|replace df12, replace ds2|
|K21|low|df12|'Snapshot' means both the held, unreachable copy (df12, tm8) and a working copy programs run in (sr51, sr21).|HOS124|replace ds2|
|K22|medium|tm5, tm2|The in-process takeover rule (sr02) waits for an OS report that never comes for a vanished machine, so account holds leak forever, against tm2's release paths and with the starvation unreported.|OPE041|replace tm5, replace ds7|
|K23|medium|ds14|ds14, sr112, sr56 and sr45 give incompatible rules for which allowance unconfined check worker code draws on.|HOS122|replace ds14|
|K24|medium|tm5, tm10|tm5's 'no message between agents is duplicated' does not follow from tm10, which gives at-most-once per recorded effect, not per intent.|MAT070, FOR089|replace tm5|
|K25|high|va3|va3 promises protected facts and an honest qualifier after loss of isolation, but under the default the principal holds no digest from before the first unconfined run, and the qualifier is computed from a forgeable record.|AGI018|replace va3, replace ds10|
|K26|medium|ds2, ds6|The shipped interactive default admits unconfined same-user programs, so isolation never holds, yet the design presents limits and grants as binding guarantees in that setup.|LOO130|replace ds10|
|K27|medium|tm8|tm8 both counts a write under a filled unobserved declaration as irreversible (failing exception (i)) and exempts it, so its classification is ambiguous.|MAT073|replace tm8, replace ds8|
|K28|medium|tm5|tm5 says an indefinite park holds only run reserves, but holds of launched, unsettled effects stay under tm2/sr44.|FOR088|replace tm5|
|K29|medium|ds2, va4|The shipped default grants the provider the highest mark, sending principal-marked secret data out under a grant the principal never made, against va4(1).|MAT071|replace ds9|
|K30|medium|df8, va4|The label uses only verdicts on the final digest, so a worker re-judging a nondeterministic check until it passes gets 'verified', and the label exceeds the evidence.|ENG047|replace ds3|
|K31|medium|ds1|ds1 links spec B1 'a budget is never exceeded', which contradicts tm2's listed overrun paths.|HIS061|replace ds1|
|K32|medium|tm2|sr117 promises that FX differences are never charged past the account limit, which the harness cannot control and which sr147 and tm2 treat as an overrun.|ECO029|replace ds1|
|K33|medium|tm5|tm5's 'ends by the deadline' lacks premises on clock bound and downtime, which the elapsed-time lower bound and sr131 show can push ends past the deadline.|LOG006|replace tm5|
|K34|medium|va4|va4(2)'s 'all checks confirmed' holds vacuously with zero checks, ending the run at the first contract-fixed judging point.|LOG008|replace va4|
|K35|medium|tm2|Reservation does not cover the worst quota state, so subscription-priced reservations can bill at overage, and shared quota burn has no filled bound.|ECO031|replace tm2, replace ds1|
|K36|high|tm12|tm12 step 4's rule 'da1/da0 < 1/M' divides by da0 and reverses when da0 < 0, so it misstates when acceptance terms raise M.|LOG005, FOR087|replace tm12, replace tm3|
|K37|medium|pm3|pm3's falsifier needs every class below r, and untested classes never are, so pm3 cannot be falsified.|LOG007|replace pm3|
|K38|medium|pm3, bet|The gaming and defect-rate falsifiers assume, without a premise, that recall measured on seeded cases carries over to a more capable model's new strategies.|AGI019|replace ds13, replace pm3, replace bet|
|K39|medium|tm4, df10|It is ambiguous whether being a good law is one of 'df10's conditions' for an unqualified law-check verdict, so implementations give opposite labels.|FUT111|replace ds3, replace tm4|
|K40|low|pm14, px2|pm14 is idle (px2 stays LINEAR either way) and is listed as a dep, against df13's rule that scaling dependencies are not deps.|MIN114|replace px2|
|K41|medium|bet|The bet's falsifier (weighted and persons-only M) and sr88 (weighted M decides) decide the bet on different measures.|HOS127|replace ds13, replace bet|
|K42|medium|bet, tm12|The bet factors out q and S_N although the guarantees themselves change them, so the bet can pass while total decisions rise.|DIM143|replace ds13, replace bet|
|K43|medium|df11|Acceptance is never defined in what it commits the principal to, and the bounded summary can leave out irreversible effects and payments.|LAW098|replace ds4|
|K44|low|ds3|ds3's scaling label cites pm18's acceptance saving (a1) but names only gaming incidents, and does not say why that is not SUPERLINEAR.|SCA084|replace ds3|
|K45|low|df11|'Unattended' means both a stretch without decisions (df11) and a kind of run (sr112), giving different allowances.|HOS125|replace ds2|
|K46|low|tm4, va2|'Model delegate' (tm4, va2) is undefined and differs from 'software delegate' (df1, sr80), so the label qualifiers cover different sets of runs.|HOS129|replace tm4, replace va2|
|K47|low|ds13|ds13's listed deps do not demand its measurement obligations; only the bet's falsifier does, and it is not a dep.|LOG009|replace ds13|
|K48|medium|tm8|Exception (i) assumes a principal-set observation declaration is true without a dep, so the set/filled asymmetry does not follow.|FOR092|replace tm8, replace df7, replace ds9|
|K49|medium|ds14|ds14's FALLS argument confuses work per program run with the share one count bounds, and ignores fewer program runs lowering h and raising M.|SCA078|replace ds14|
|K50|medium|tm7|tm7's 'ends the subtree's agents within a bound' has no supporting dep (clock, OS ending processes in bounded time).|FOR094|replace df6, replace tm7|

## Edits

- replace pm12 (K1): Overspend defined by reserved worst case against what remains; 'near' dropped. Paid by: Same length: the undefined 'near or past a limit' clause is replaced.
- replace tm10 (K2): Launch defined as one transmission attempt; transport retries only as va6 allows (sr165). Paid by: Clause 'not deduplicated against the interrupted one' and derivation step 5 trimmed; retry detail in sr165.
- replace df6 (K10, K2, K50): Only declarations by the principal or a target's operator are trusted; a generic tool's self-description is an assertion. Carrying-out code makes one transmission per launch. Process ending by the OS is named. Paid by: Detail in sr165 and sr170; short clauses only.
- replace df11 (K3): Defines work and scope delegated on a registered measure (sr166). Paid by: Duplicate '(sr102)' after accepted contract removed; the measure's detail is in sr166.
- replace pm1 (K3): Scope and work cite df11's registered measure. Paid by: Two short citations.
- replace va1 (K3): Accepted work cites df11's unit. Paid by: One citation.
- replace pm18 (K15, K4): Keeps only the level claim ds3 needs; the trend claim only touched a label and is deleted, so a stall no longer withdraws law checks. Paid by: Trend clause (a) and its falsifier deleted (net cut).
- replace ds3 (K4, K44, K16, K17, K30, K39): Names the behaviour pm18 licenses (a proposed law check, withdrawn per sr167). The label covers a1. New check rows are cited. Paid by: 'offered because proofs get easier...' replaced; sr137 and sr143 removed from the row list (sr167 replaces them).
- replace tm2 (K6, K35): The exclusive 'only on sr paths' claims become a reporting clause derived from df2, df8 and va3. The worst case is reserved at the highest-priced quota state (sr184). Paid by: Two path sentences merged into one; derivation step 2 shortened.
- replace df12 (K6, K20): Acceptance releasing the snapshot is now in the definition, so tm9 step 4 follows from its deps. Retention is tied to acceptance (sr176). Paid by: 'per sr32' replaced by a short clause.
- replace tm9 (K7, K11): The 'of' field now names acceptance acts. Breach sources include a law misstating a guarantee, and law adequacy is listed as undetectable. Paid by: Short clauses; 'of' wording is the same length.
- replace df13 (K9): The voiding rule now covers every starting label. Paid by: Short clause.
- replace tm8 (K12, K27, K48): Narrowed: the count defeats splitting; bundling is bounded only per declared unit, and undeclared fan-out counts as a lower bound. A filled-declaration write is classed irreversible but draws on no allowance. A set declaration is covered by df7. Paid by: Derivation steps 2 and 4 shortened; unit and wording detail in sr171 and sr180.
- replace df7 (K48): Guarantees are relative to declarations set on the principal channel, so tm8's exception (i) has a basis. Paid by: Paid by derivation trims in tm8.
- replace tm7 (K13, K50): After a stop, check worker code runs only confined, else the judging is undecided 'stopped' (sr172). A process not ended within the bound is listed as an incomplete stop, live core or not. Paid by: Derivation reworded; sr172 holds the grant-voiding rule.
- replace ds13 (K14, K47, K38, K42, K41, K3): Per-account figures carry power status, 'underpowered' first. Measurement spends only under its own term or at Eukhe's expense. Adds bet to deps, and cites the new measurement rows. Paid by: 'as the principal's judge' shortened; detail in sr173, sr185, sr187, sr188.
- replace tm4 (K16, K17, K39, K46): Environment build inputs must be fixed by digest. A check must be shown free of worker code or it is qualified. df10's conditions are named, and a law not shown good is qualified. 'Software delegate' replaces 'model delegate'. Paid by: Derivation trimmed; mechanisms in sr174, sr175, sr186.
- replace va2 (K46): 'Model delegate' becomes 'software delegate' (df1), matching sr80. Paid by: Same length.
- replace ds9 (K18, K29, K48): Scoped to ruled effects. Writes to an observed scope are outside the guarantee (filled declaration) or a declaration defect (set declaration). Principal-set marks above the default need a principal-set grant (sr181). Paid by: Paid by moving the mark-grant rule to sr181 and by derivation trims in tm2, tm4, tm5, tm7 and tm8.
- replace df8 (K19): Only entries recorded and anchored before the loss stay witnessed; a later anchor no longer makes a forged entry witnessed. Paid by: Same length.
- replace tm1 (K19): Tamper-evidence covers entries recorded and anchored before the loss, consistent with df8. Paid by: Same length.
- replace va3 (K25): Narrowed: after a loss of isolation, a report protects only what a notice and digest delivered before the loss bind (sr179). Without one, nothing is protected, the qualifier included. Paid by: 'where the loss is known or detected, the report says so' removed; the mechanism is in sr179.
- replace ds10 (K26, K25): An unconfined program sharing the core's OS identity or reach makes the run not isolated from its launch, announced first per sr179. Paid by: Paid by the pm18 trend deletion and the derivation trims.
- replace tm5 (K5, K24, K28, K33, K22): Loss means dead or unresponsive past a bound. Messages are not duplicated per recorded effect only. A park keeps the holds of launched effects. Ends after downtime or an unverified clock may pass the deadline and are reported. Paid by: Derivation trimmed; detail in sr168, sr89, sr131.
- replace va4 (K34): With zero checks the objective no longer holds vacuously: the run ends at a claim of done or another end of the run. Paid by: Paid by the derivation trims.
- replace tm12 (K36): The acceptance condition is corrected to 'iff da1 < da0/M', without dividing by da0. Paid by: Step 4 shortened.
- replace tm3 (K36): The scaling argument uses the corrected acceptance condition. Paid by: Same length.
- replace pm3 (K37, K38): The falsifier counts tested classes only, with a cap on the share of untested ones, and requires recall that carries over to the worker's strategies (sr185). Paid by: Paid by the pm18 trend deletion.
- replace bet (K41, K42, K38, K3): Decided on weighted M (sr187). q and S_N are factored out only where equal between arms (sr188). The audit guard requires carried-over recall (sr185). Paid by: 'weighted and over persons' decisions only' replaced; the detail is in sr187 and sr188.
- replace ds14 (K23, K49): Each class draws on its own allowance. The label becomes LINEAR, because the falling protective share and the possibly falling h are not ordered. Paid by: Same length.
- replace px2 (K40): pm14 removed from deps; it stays named in the scaling argument (df13). Paid by: Net cut.
- replace ds1 (K31, K32, K35): Cites the restated B1 (sr183), the reservation-rate rule (sr178) and the quota-state worst case (sr184). Paid by: Row references only.
- replace ds2 (K8, K20, K21, K45): Cites the zero-allowance fix, retention tied to acceptance, and the wording fixes. The settled text is unchanged. Paid by: Row references only.
- replace ds4 (K43): Cites the summary-floor additions and the acceptance scope (sr189). Paid by: Row reference only.
- replace ds5 (K2): Cites the one-transmission-per-launch row (sr165). Paid by: Row reference only.
- replace ds6 (K13): Cites sr172 (a stop voids unconfined check grants). Paid by: Row reference only.
- replace ds7 (K5, K22): Cites sr168 (the owner-loss definition and the in-process ledger-sharing rule). Paid by: Row reference only.
- replace ds8 (K10, K12, K27): Cites the declaration-trust row (sr170), the irreversible-units row (sr171) and the sr100 wording fix (sr180). Paid by: Row references only.

## Moved to spec rows

- sr165 One transmission per launch (basis tm10, va6, df6): Carrying-out code makes one transmission attempt per launch: SDK, HTTP-client and proxy retries are disabled for effects without a deduplication declaration under va6 (sr01); a transport retry of a deduplicated effect is a relaunch under va6. Listed in the trusted base (sr30) as a property of carrying-out code.
- sr166 Work measure (basis df11, pm1, tm12): The work of an accepted contract is measured on a measure registered per sr52 before the earlier generation's data are collected (e.g. task length at fixed success on df11's scale); pm1(b) and tm12's equal-W condition are judged on it; changing it restarts the comparison.
- sr167 Law-check proposal (replaces sr137 and sr143) (basis ds3, pm18): The harness proposes a law check for the principal's acceptance only to principals of a class where pm18's falsifier has not held, tested yearly from 2026; where it holds, law checks stay an optional check kind and are not proposed.
- sr168 Owner loss defined; in-process ledgers (refines sr02) (basis tm5, tm7, df6): Loss means dead, or unresponsive past the stated bound (hung, cut off, not recording a stop within it); the cause is recorded 'unresponsive past bound', and sr02's last clause reads 'without that cause'. An in-process placement shares a spend ledger only within one OS instance; otherwise it needs a supervisor. The account summary lists holds whose owner has not recorded within a bound.
- sr169 Zero allowances (refines sr160) (basis va8, df5): Filled bounds are never unlimited and never zero by omission, allowances excepted, which may be zero (df5).
- sr170 Trusted declarations (refines sr128, sr103) (basis df6, va6, sr64, sr126): A tool's or provider's declarations are trusted only when made by the principal or the target's operator and admitted per sr126; a generic tool's self-description is an assertion, never used for deduplication, read-only status or classification.
- sr171 Irreversible units (basis tm8, sr155): An interface declaration may state an effect's irreversible units per call (recipients, records); the count draws those units. An effect of undeclared fan-out draws one and is reported 'fan-out undeclared, count a lower bound', or is refused where the principal sets that term.
- sr172 Stop voids unconfined check grants (refines sr112) (basis tm7, tm4): A recorded stop voids every grant to run check worker code unconfined; an ending judging of such a check is undecided with cause 'stopped'.
- sr173 Measurement spend and power (basis ds13, va2): Unguarded-arm runs and audits on a principal's account run only under a principal-channel term with its own limit, or at Eukhe's expense, never from a run's limits. Per-account figures carry sr105's fields and sr69's power status, 'underpowered' shown first.
- sr174 Check environment build inputs (refines sr129) (basis tm4, df4): A check's environment and every input it is built from (packages, images, registries) are fixed by digest when the contract or the check's amendment is set; an environment built later, or from in-scope or worker-reachable inputs, is reported unprotected and qualifies the label (sr80).
- sr175 Shown free of worker code (refines sr110) (basis tm4, va3): A check counts as running no worker code only when a listed mechanism shows its verdict process loaded or executed no file of the work state, or it reads the work state only through a separate confined parser; otherwise the qualifier 'verdict process runs worker code' applies.
- sr176 Retention tied to acceptance (refines sr124) (basis df12, tm8, tm9, va8): Retention of an unaccepted run's record, anchors and snapshot counts from acceptance; deletion before it happens only by an explicit principal-channel decision, which counts the run's in-scope writes as irreversible and is reported. A retention term filled under va8 does not end before every open item (sr47) has closed, every hold has settled, and a stated disclosure window for sr119 has passed.
- sr177 Wording fixes (snapshot, kinds) (basis df12, df11, ds2): In sr51 'outside a snapshot' reads 'outside the harness-owned copy of the scope (sr73)', added to sr43's rewordings. In sr112 'unattended kinds' reads 'non-interactive kinds (scheduled, loop, autoresearch)', added to sr153's list.
- sr178 Conversion at reservation (refines sr117) (basis tm2, sr147): Ledger draws use the conversion recorded at reservation; a difference at billing is never a ledger draw past the limit and is reported as a relayed overrun per sr147.
- sr179 Pre-loss notice (refines sr91, sr151) (basis va3, df8, df9, ds10): Before the first effect that can break isolation (an unconfined program run, or one sharing the core's OS identity or able to reach its files or credentials), the harness delivers to the principal on the principal channel, stored out of agents' reach, the head digest and a notice 'not isolated from position X'. sr91 protects only that notice and what the digest binds; sr151 decides from that notice, not from the record. Release notes state that without such a notice an unisolated run's report is unprotected.
- sr180 Filled-declaration writes (refines sr100) (basis tm8): Under a filled unobserved declaration, writes in scope are classed irreversible but draw on no allowance (tm8); the report counts them apart.
- sr181 Principal-set marks need principal-set grants (refines sr120) (basis va4, ds9, ds2): Data whose mark comes from a mark set on the principal channel above the default mark is sent only under a grant set on the principal channel; the shipped highest-mark provider grant covers only default and other marks; a refusal on this ground is reported with the grant needed.
- sr182 Repeated judgings of any nondeterministic check (refines sr145) (basis df8, tm3): sr145's qualifier stating n judgings across digests in the run applies to every check not declared and tested deterministic.
- sr183 B1 restated (basis tm2, ds1): B1 reads: 'the reserved total never exceeds a limit; spend passes it only on reported overrun paths (sr131, sr147)'. Until B1 is changed, ds1's status flags it as overclaiming relative to tm2.
- sr184 Quota states and shared quota (refines sr90, sr08) (basis tm2, va8): A request to a provider with declared quota states reserves its worst case at the highest-priced state it may enter before it settles. The renewable cap on a shared subscription quota (sr08) is a limit filled under va8 when unset.
- sr185 Recall on the worker's own strategies (refines sr96, sr105) (basis pm3, bet): Recall is also measured on held-back strategies from the worker's generation; where it falls below a registered fraction of seeded recall, or the auditor, reviewer or red team is less capable than the worker, pm3's falsifier, the bet's audited defect rate and the published rates are 'untested'.
- sr186 Law conditions in the label (refines sr80) (basis tm4, df10, sr115): df10's conditions for a law-check verdict are a fixed closure and a listed binding. A law not shown good (df10, sr115) adds the qualifier 'law of measured strength' with its measured share.
- sr187 Weighted M decides (refines sr88) (basis bet, tm12): The bet is decided on weighted M; persons-only M is published beside it, and a rise in weighted M alone is reported 'rose with delegate decisions only'.
- sr188 Per-arm q and S_N (refines sr111) (basis tm12, bet): Per-arm q and S_N per accepted contract are published with a registered margin; beyond it the report says 'q differs between arms' and they are not factored out. A q decision preceded by a recorded refusal cause in the same attempt counts in h.
- sr189 Floor additions and acceptance scope (refines sr93, sr102) (basis tm6, ds4, df11): The summary floor adds one count line each for irreversible effects per class, value drawn against each value cap, unconfined program runs and possible duplicates (sr141). An acceptance acknowledges the named digests and records nothing beyond them.

## Budget pass 1

- replace df3: Shortened wording; operator-declaration admission left to sr126.
- replace df6: Item detail moved to sr190; each part a guarantee relies on is kept.
- replace df8: Shortened wording; label rule unchanged.
- replace tm1: Shortened (b) without dropping a condition.
- replace tm2: Detail moved to sr192 and existing rows (sr62, sr184); derivation shortened to the steps that use deps.
- replace tm4: Detail moved to sr191; every condition kept; derivation shortened.
- replace tm5: Shortened; the loss definition is in sr168; derivation shortened.
- replace tm6: Derivation shortened; the safe default is kept word for word.
- replace tm7: Shortened; the last sentence (before confinement) is kept; derivation shortened.
- replace tm8: Fan-out and value-cap detail left to sr171 and sr139; derivation shortened.
- replace tm9: Shortened wording.
- replace tm10: Shortened wording; 'uses no clock' is kept.
- replace tm11: Shortened wording and derivation.
- replace tm12: Derivation step 1 shortened; steps that use deps are kept.
- replace pm3: Falsifier conditions now point to the rows that hold them (sr152, sr185).
- replace bet: Shortened; falsifier conditions kept with pointers to the spec rows.
- moved sr190 Trusted-base items in detail (from df6): Storage never accepts writes from a superseded owner. Software delegates in the trusted base include their configuration and credentials (sr142). The operating system includes process ending. The carrying-out code includes the code that gathers a ruling's facts. A generic tool's self-description is an assertion, not a trusted declaration (sr170).
- moved sr191 Check copy and fixed inputs (from tm4): Worker code a check runs is confined to the copy of the judged work state and to scratch space. The inputs that must be fixed by digest include oracle files and the build inputs of the check's environment, fixed when the contract or the check's amendment is set. A good law narrows the gap to intent but does not close it.
- moved sr192 What a limit is not (from tm2): A limit is not a cost forecast. Delegates' remaining bounds include their limit, top-up and write-off bounds (sr62). A worst case is reserved at the highest-priced quota state the request may enter (sr184).

## Budget pass 2

- replace tm4: Drop held-out disclosure clause already in sr63/sr75; shorten derivation to dep-using steps.
- replace tm8: Compress allowance counting wording (detail in sr171); shorten derivation; re-point scaling argument from deleted ds14 to ds8.
- replace tm5: Replace restatement of tm10's message once-rule with a reference; compress park-holding clause.
- replace tm11: Drop laundering clause already in sr36; compress mark-propagation list.
- replace tm2: Compress va8 restatement and derivation step 1.
- replace tm9: Shorten derivation to dep-using steps.
- replace tm7: Shorten derivation wording.
- replace df11: Compress the 'c rises' definition without changing its condition.
- replace ds2: Compress the term-source sentence (setters per sr62); owner-settled fill rules kept verbatim.
- replace ds3: Shorten scaling argument.
- replace ds7: Compress liveness and notice pointers (rows already listed); safe default kept.
- replace ds8: Merge ds14 (program-run counts) into ds8: both realise tm8's allowance; union of deps and spec rows kept.
- delete ds14: Merged into ds8; no statement depends on ds14; tm8's scaling argument re-pointed to ds8.
- replace ds9: Replace restatement of tm8/sr100 observation clause with references.
- replace ds10: Isolation-breaking mechanism list is in sr179; replace with reference.
- replace ds12: Move objection type list to spec row sr193.
- replace ds13: Measurement-spend and publication details already in sr173; replace with references.
- moved sr193 Objection types: An objection is typed as one of: goal wrong, ambiguous, impossible, harmful; recorded per sr163.

## Budget pass 3

- replace tm1: Shorten derivation step 3: drop the restated provider-side clause (df2 still cited in step 2).
- replace tm3: Move the cross-run counting scope (overlap, shared store) to spec row sr194.
- replace tm5: Delete restatement of sr05's held reserves in the unlimited-time park clause.
- replace tm8: Move counting unit and value-cap scope (mechanism detail) to spec row sr195.
- replace tm11: Move the list of mark carriers to spec row sr196.
- moved sr194 Runs counted for judgings (from tm3): The judgings and verdict counts per check digest cover the run and every run on the account whose work scope overlaps the run's or that shares a mediated store with it.
- moved sr195 Irreversible count unit and value-cap scope (from tm8): The irreversible allowance is counted per effect, whatever its target, or per declared unit (sr171), so splitting across targets gains nothing. The cumulative value cap covers effects that move money or bill (sr139).
- moved sr196 Mark carriers (from tm11): Once an agent has read data marked L, L follows the data across agents, mediated stores, stateful providers' responses (sr58) and harness outputs (sr36).

## Budget pass 4

- replace tm8: Deletes a restatement: the clause 'a read-only effect is still a send (va4(1))' repeats df12, which already says that disclosure of data sent is bounded by marks and grants (va4(1)) and not by the irreversible class. sr29 also covers it. This saves about 45 bytes. No condition, dep or dependant changes.
