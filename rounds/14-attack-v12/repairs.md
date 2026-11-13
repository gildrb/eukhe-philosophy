# Round 12 (attack on v12): defects and repairs

Landed objections grouped by a blind clusterer into root defects; a defect's severity is the highest final severity of its members.

|defect|severity|statements|failure|objections|repair|
|---|---|---|---|---|---|
|K1|high|va4, df2, tm4|va4(1) forbids any allowed effect outside a grant while df2 exempts harness effects (checks, judge sends, teardowns) from grants, so the ledger rules both ways on them, including on whether a check's worker code or a judge's send needs a grant.|HOS123, MAT071, LOG001|replace va4, replace df2, replace tm4|
|K2|medium|pm3|pm3 claims a non-zero gaming share 'at every level of competence' with a falsifier that cannot test it (absence of evidence, qualifying runs vanish), and tm4 does not need it beyond va5.|LOG006, AGI011|replace pm3, replace tm4, replace ds3|
|K3|medium|va2, tm4|tm4's unconditional claim that check definitions are out of the worker's reach is false when worker text sways a model delegate allowed to amend checks, which va2 permits.|LOG003|replace tm4|
|K4|medium|tm12, bet|M counts decisions including delegates', so it can move opposite to va1's worth per unit of the principal's attention, and the bet's sign depends on an open question.|AGI012|replace tm12, replace ds13|
|K5|medium|pm14|pm14's falsifier, on task sets recalibrated to 50% success, measures relative headroom rather than elicitation's marginal effect on the principal's tasks.|HIS061|replace pm14|
|K6|medium|ds2|ds2's list of value sources leaves out delegate-set terms, yet va2, sr46 and ds2 itself assume they exist.|HOS129|replace ds2|
|K7|low|tm3, ds4, tm12|The LINEAR labels of tm3 and ds4 rest on an a0/a1 growth condition that tm12 never derives, so the label cannot be checked.|SCA083|replace tm3, replace tm12, replace ds4|
|K8|medium|tm8, va8, sr73|tm8 counts every unconfined program run as irreversible against finite or zero shipped caps, which conflicts with the shipped interactive default (va8/sr73) admitting them freely.|DIM139, LOG002|replace va8, replace tm8|
|K9|medium|tm8|A per-program-run irreversible count can't tell harmless runs from harmful ones, so as program runs multiply (pm16) it either blocks work or bounds nothing.|AGI016|replace tm8|
|K10|low|sr67a|sr67a has no content and is redundant.|MIN120|delete sr67a|
|K11|medium|sr57, sr77, tm5|After restarts with no outside time reference, the monotonic elapsed-time measure resets on each crash, so the deadline and the park bound may never be reached.|OPE037|replace tm5, replace ds5|
|K12|medium|df5, sr07, sr08|No rule prices quota units that turn into billed overage, so the money limit is either vacuous or binds on money never charged.|ECO031|replace ds1|
|K13|medium|sr18, sr78, df8|sr18 and sr78 report record facts as witnessed while df8 says they are unprotected without isolation, which ds10 says does not hold today.|LAW097|replace ds4, replace ds10|
|K14|medium|va8, sr73, va3|The shipped interactive default admits unconfined programs, so isolation never holds and the report cannot meet the unconditional va3, yet its qualifier does not say the record and ledgers are exposed.|AGI018|replace va3|
|K15|medium|sr36, sr78|sr36 records a written file's mark from the writer's read grants even for unconfined programs that read beyond them, so the recorded marks and sr78's witnessed list are false.|LOO135|replace ds9|
|K16|medium|pm13|pm13 is stated in counted acts but its text and falsifier add attention time to counts, so its truth depends on the unit.|MAT077|replace pm13|
|K17|medium|df11|'Unattended' is defined as having no decision, delegate decisions included, so a deciding software delegate makes a run 'attended' although no person observes, breaking pm2, tm6, sr84 and pm1's measure.|MAT078, HOS127|replace df11|
|K18|medium|pm5|pm5's falsifier ('falls as fast as') fires when both rates are flat, voiding the premise in the world where it plainly holds.|SKE063|replace pm5|
|K19|medium|tm6, ds4|No rule says which mandated report items must appear inside the principal-bounded summary, so a small bound can push decisive facts out of what is read.|DIM147|replace tm6, replace ds4|
|K20|medium|tm2, df5|tm2 claims a limit fixes the money at risk, but metering by a dated price table lets real cost diverge without any overrun being reported.|ENG049|replace ds1|
|K21|medium|bet, sr69|As models learn to tell the unguarded arm from production, every class comes out 'not supported', so the bet becomes untestable exactly when pm1 holds.|AGI010|replace bet|
|K22|medium|pm1, df11|pm1(a) compares c across yearly refreshed task sets with no linking method, so 'c rises' is undefined.|HIS056|replace pm1|
|K23|low|ds6|ds6 claims 'no ambient authority' while the shipped default runs programs unconfined with the user's full permissions.|HIS054|replace ds6|
|K24|medium|tm6, ds7|'With no answer, the safe default applies' fixes neither when an answer counts as absent nor what happens to a late answer.|OPE039, DIM149|replace tm6, replace ds7|
|K25|medium|sr41, sr48, df7|Measured escape and false-accept rates assume the measuring model performs at full strength; sandbagging goes undetected and unrecorded.|AGI020|replace df7, replace ds10|
|K26|medium|df3|df3 builds isolation into the definition of the principal channel, so without isolation no principal channel exists and every term or stop the principal set drops out.|MAT072|replace df3|
|K27|medium|px1|px1's FALLS label rests on pm14, which does not cover tool sets or argument repair.|SCA084|replace pm14, replace px1, replace px2|
|K28|low|px1, px2|px1 and px2 map to identical spec items with opposite scaling labels.|MIN116|replace px1, replace px2|
|K29|medium|tm8, df12, tm10|tm8(i) counts in-scope writes reversible by the snapshot, but a superseded owner's late launch can land after acceptance has discarded the snapshot.|OPE035|replace df12, replace tm8, replace ds5|
|K30|low|df8|A judge's verdict is both a witnessed fact and an assertion under df8's definitions.|HOS130|replace df8|
|K31|medium|sr84, tm6|The commitment bound resets when a summary is acknowledged rather than at the record position it covers, so unseen commitment is wiped.|OPE036|replace tm6, replace ds7|
|K32|low|df13|df13's voiding rule produces FALLS labels from observation, which FALLS's definition ('by a premise') excludes, and LINEAR arguments say 'may fall' against LINEAR's 'may raise M'.|MAT076, FOR096|replace df13|
|K33|medium|df9|'No escape on the escape-class list in force' is ambiguous: one reading can never be met, the other cannot be witnessed.|MAT073|replace df9|
|K34|low|df2, df6, df9, df13, tm2|'Ledger' is undefined and used both for the philosophy document and for fenced spend stores.|HOS125|replace df2, replace df5, replace df13|
|K35|medium|df6, df9, sr19|In the in-process placement, agent-invoked host tools run inside the trusted base, so isolation is unattainable yet may still be reported as held.|ENG050|replace df6, replace ds10|
|K36|medium|tm9|tm9's derivation assumes rulings are deterministic without any dep stating it, and the parent-anchoring clause is not derived.|FOR093|replace tm9, replace ds5, replace ds11|
|K37|medium|df5, sr75, tm4|An account defined per period conflicts with sr75's lifetime, never-renewed held-out allowance, so the cumulative leak bound resets.|LOO134, HOS128|replace df5|
|K38|medium|tm11, va4, ds9|Output of an unconfined program comes back to the agent unmarked and takes the default mark, letting secret data be sent by ruled effects against va4(1).|DIM140|replace tm11, replace ds9|
|K39|low|pm18, ds3|pm18 claims ds3 carries its trend, but no label cites pm18, and cheaper proofs do not imply a larger bounded share.|SCA085|replace ds3|
|K40|medium|bet|The bet equates 'pm1 falsified' with 'competence did not rise', though pm1(b) can fire while competence rises.|MAT075|replace bet|
|K41|medium|bet|The bet's falsifier has an ambiguous quantifier over generation pairs and a deadline before pm1's window closes.|HIS055|replace bet|
|K42|high|sr77, tm2|sr77 releases launched in-flight holds at a park bound, a release path tm2 forbids, which reopens late-billing overspend.|HOS124|replace ds5|
|K43|medium|tm2|tm2 step 6 releases account holds after a takeover without the needed ordering (fence the run owner first), which comes from no dep.|FOR090|replace tm2|
|K44|high|tm8|tm8(i) accepts a declared or default-filled 'unobserved' scope as reversible, but the declaration does not show that no outside process acted, so irreversible effects go uncounted.|ENG045, LOO131, FOR088|replace tm8|
|K45|medium|pm4|pm4's falsifier (adoption of a method) cannot refute its impossibility claim, so it is not empirical.|LOG005|replace pm4|
|K46|low|pm18|pm18 joins two independent predictions (proof search, acceptance cost) whose falsifier lets success on one hide failure on the other.|HIS058|replace pm18|
|K47|low|tm12|tm12's text uses the aggregate rho in the class-growth condition where step 5 gives the per-class rho_k.|LOG009|replace tm12|
|K48|medium|tm5|tm5 claims agents waiting on each other are ended or parked within a bound, but no derivation step or dep yields it.|FOR091|replace tm5|
|K49|medium|df6, tm5, tm7|'Owner' means both a fenced core instance and any party a wait depends on, storage included, so takeover rules cannot apply to storage.|HOS126|replace tm5, replace tm7, replace ds7|
|K50|medium|df2, df3|df2's definition of agent captures software delegates (and the core), conflicting with df3's 'no agent can write the principal channel'.|HOS122|replace df2, replace df3|
|K51|medium|tm4, sr48|Independence of judge, reviewer and red team is defined by channels only; same-weights collusion is not addressed, and the measured false-accept rate does not cover it.|AGI019|replace ds3|
|K52|medium|tm9, df11|Acceptance, which releases the snapshot and resets bounds, is not bound to a report or work state, and no principal-held anchor covers it.|LAW098|replace df11, replace tm9, replace ds5|
|K53|low|df7, tm1|df7 defines a guarantee through tm1's scope while tm1 derives that scope from df7, so the isolation restriction is stipulated rather than derived.|FOR092|replace df2, replace df7, replace tm1|

## Edits

- replace va4 (K1): Scope the grant clause to agent-submitted effects; harness effects bound by limits, marks and record. Paid by: pm15 deleted; pm5 shortened
- replace df2 (K1, K50, K53, K34): Agent excludes harness and delegates; check worker code exception; rulings computed only from protected state; 'this philosophy' for sense A. Paid by: pm15 deleted
- replace df3 (K26, K50): Channel defined by authentication; integrity against agents holds only under isolation. Paid by: text otherwise unchanged; pm15 deleted
- replace df5 (K37, K34): Account allowances per period unless lifetime; define spend ledger. Paid by: pm5 shortened; tm4 derivation trimmed
- replace df6 (K35): In-process host tools executing agent content make the run not isolated (sr98). Paid by: pm15 deleted
- replace df7 (K53, K25): Define guarantee via isolation directly; record measuring instrument's recall. Paid by: removal of tm1 cross-reference
- replace df8 (K30): Judge verdict: the fact of its reply is witnessed, its truth measured. Paid by: tm11 derivation trimmed
- replace df9 (K33): Confinement in force: no disclosed, unfixed escape; known classes outside guarantee and measured. Paid by: tm8 derivation trimmed
- replace df11 (K17, K52): Unattended means no decision by a person; acceptance names digests. Paid by: tm9 sentence on parent anchoring removed
- replace df12 (K29): Snapshot outlives superseded owners' unsettled starts in scope. Paid by: tm8 text trimmed
- replace df13 (K32, K34): FALLS covers observed falsifications, marked; 'this philosophy'. Paid by: same length
- replace va3 (K14): Scope to tm1; outside it only anchored facts are protected. Paid by: pm15 deleted
- replace va8 (K8): Interactive default holds up to the program-run count; names unbounded billed reach outside rulings. Paid by: pm5 shortened
- replace pm1 (K22): Compared pairs scored on the same sealed set or a registered linking model. Paid by: pm5 shortened
- replace pm3 (K2): Drop 'every level'; falsifier on confidence bound in ordinary audits; tm4 reach rules now rest on va5. Paid by: shorter text
- replace pm4 (K45): Falsifier aligned with the outputs-only claim. Paid by: similar length
- replace pm5 (K18): Drop the unused rate clause whose falsifier could void the bounded-hours claim tm6 needs. Paid by: is itself a cut
- replace pm13 (K16): Counted acts in text and falsifier; attention time published apart. Paid by: shorter falsifier
- replace pm14 (K5, K27): Stated on the principal's tasks; fixed set decides, recalibrated set reported. Paid by: similar length
- replace pm18 (K46): Acceptance branch fires on 'not lower than'. Paid by: same length
- delete pm15 (): Pays for additions; its content is sr19's stated basis, cited by ds11 directly. Paid by: is a cut
- delete sr67a (K10): Empty row; sr67 already cites sr57.
- replace tm1 (K53): Step 3 now sourced: rulings computed only from protected state (df2, df9). Paid by: shorter step 3
- replace tm2 (K43): Account hold release only after the run ledger's owner is fenced and shows no start. Paid by: removed 'releasable after a takeover' and the old takeover clause
- replace tm3 (K7): Scaling argument restated against da1/da0 < 1/M. Paid by: shorter derivation
- replace tm4 (K2, K3, K1): Reach rules from va5; model-delegate amendment exception; grant for unconfined check code tied to va4(1). Paid by: derivation trimmed
- replace tm5 (K48, K49, K11): Mutual waits and stalls bounded only by deadline/escalation; 'dependencies' not 'owners'; storage loss per sr101. Paid by: removed underived 'within a bound' claims
- replace tm6 (K19, K24, K31): Summary floor; answer window as a term with late answers as new decisions; commitment counted from the covered record position. Paid by: details moved to sr93, sr95, sr99; pm15 deleted
- replace tm7 (K49): 'Owners ... storage included' replaced by named dependencies. Paid by: same length
- replace tm8 (K8, K9, K29, K44): Value cap binds ruled billing only; unconfined billed reach reported unbounded; filled unobserved declaration narrowed; snapshot outlives late launches; h term from count top-ups. Paid by: derivation trimmed; details to sr97, sr100
- replace tm9 (K36, K52): Determinism a stated condition (sr67); parent anchoring moved to ds5; acceptance bound to digests with a post-acceptance head digest. Paid by: parent-anchoring sentence removed
- replace tm11 (K38): Unconfined program output and writes take the highest mark. Paid by: derivation trimmed
- replace tm12 (K4, K7, K47): Registered delegate weighting with persons-only M beside; per-class rho_k; acceptance-term condition. Paid by: symbols trimmed; open-question sentence removed
- replace bet (K21, K40, K41): Registered pairs and combining rule; 'not supported' published as not shown; pm1(a) vs pm1(b) separated. Paid by: pm15 deleted
- replace ds1 (K12, K20): Cite quota-overage pricing and unpriced served-model rows. Paid by: status shortened
- replace ds2 (K6): Delegate-set terms are a valid source. Paid by: trimmed repeated wording
- replace ds3 (K39, K2, K51): Scaling argument names pm18 without a rise in S_G; cite sr87, sr96. Paid by: status shortened
- replace ds4 (K7, K13, K19): Scaling against da1/da0 < 1/M; cite summary floor and isolation-conditioned witnessed facts. Paid by: status shortened
- replace ds5 (K36, K11, K42, K29, K52): Parent anchoring placed here; cite clock, snapshot and acceptance rows. Paid by: status shortened
- replace ds6 (K23): 'No ambient authority' scoped to rulings; unconfined OS authority disclosed. Paid by: status shortened
- replace ds7 (K24, K31, K49): Answer window; commitment from covered record position; storage loss row. Paid by: deps trimmed; status shortened
- replace ds9 (K38, K15): Unconfined outputs and writes take the highest mark. Paid by: text reworded within length
- replace ds10 (K13, K25, K35): Cite isolation-conditioned facts, recall/population, in-process host tools. Paid by: status shortened
- replace ds11 (K36): Determinism as design obligation; pm15 basis folded into sr19. Paid by: pm15 dep removed
- replace ds13 (K4): Cite delegate-weighting registration. Paid by: none needed (row id only)
- replace px1 (K27, K28): Narrowed to prompt wording per model (what pm14 covers); spec mapping moved to px2 so no id has two labels. Paid by: spec list removed
- replace px2 (K27, K28): Takes tool sets and argument repair as LINEAR; sole owner of the shared spec ids. Paid by: px1 spec list removed

## Moved to spec rows

- sr87 Gaming audits (replaces sr82) (basis pm3, tm4): pm3 is tested on ordinary production audits with seeded recall; whether the model could tell measurement from production is recorded per audit, not required for inclusion; the upper confidence bound and r are registered in advance.
- sr88 Delegate weighting registered (basis tm12, bet, va1): Before the earlier generation's data are collected, register the weight of a delegate's decision in M (unit, zero, or measured attention per delegate decision); the bet is decided on it, and M over persons' decisions only is published beside it.
- sr89 Elapsed time across restarts (replaces sr77) (basis tm2, tm5, sr57): The monotonic lower bound on elapsed time is persisted in the record and accumulated across restarts for both the deadline and 'clock unverified' park bounds; restarts per run are capped, after which the run ends with its report. At the park bound the run releases holds other than its run reserves and the holds of launched, unsettled effects, which stay held and are listed (tm2).
- sr90 Quota exhaustion billing (basis df5, tm2, sr29, sr54): A provider declares whether quota exhaustion bills; its units are priced per quota state, the switch recorded as relayed; a provider that does not declare is a billing host of unknown worst case (sr54).
- sr91 Report facts without isolation (refines sr18, sr78) (basis va3, df8, tm1): sr18 and sr78 facts are witnessed only while isolation held, else marked unprotected, 'no breach detected' included. Outside isolation the report treats as protected only the 'not isolated' qualifier and a digest the principal holds, anchored before the first unconfined program run, and says the record and spend ledgers were exposed.
- sr92 Marks from unconfined program runs (refines sr36, sr78) (basis tm11, va4): Output an unconfined program run returns to an agent carries the highest mark; a file it last wrote is recorded 'mark unknown' and treated as the highest mark until the principal marks it; sr78 lists such files as 'mark unknown'.
- sr93 Summary floor (basis tm6, va3): The summary always holds the label with its qualifiers and one count line each for overruns, unended holds, incomplete stops, term sources, detected breaches and lower-bound counts; a bound below this floor is raised to it and the report says so.
- sr94 Unpriced served model (basis tm2, df5, sr07): The served model is recorded on every model request; a usage report whose model or unit class has no price-table row is charged its reserved worst case and reported as an overrun or trusted-base deviation.
- sr95 Answer window (basis tm6, va8, sr33): Each demand's answer window is a term set on the principal channel or filled per kind of run under va8, timed by the harness clock (sr33); at its close the safe default applies; an answer recorded later is a new decision reported late and applies only to a resubmitted effect.
- sr96 Instrument recall and population (refines sr41, sr48, sr80) (basis df7, tm4, df9): Escape and false-accept rates are published as lower bounds with recall on seeded known cases. False-accept rates are measured per (worker family, judge family) pair, including gaming produced by the worker family; where the run's pairing was not measured, the qualifier says 'rate measured on a different population'.
- sr97 Snapshot past late launches (refines sr32) (basis df12, tm8, tm10): While a start in scope written by a superseded owner is unsettled, the snapshot is kept past acceptance, and the report lists such starts as possibly landing after hand-over.
- sr98 In-process host tools (refines sr19) (basis df6, df9): In the in-process placement every host tool or callback declares whether it executes agent-supplied content; any that does makes the run not isolated, and the label is qualified (sr80).
- sr99 Commitment counted from record position (replaces sr84) (basis tm6): The commitment bounds count from the record position (head digest) the acknowledged summary names; commitment after it stays counted until a summary covering it is acknowledged.
- sr100 Interactive default: observation and program-run count (refines sr73, sr51) (basis va8, tm8): Under the filled 'unobserved' declaration the report's first line says writes in the live scope are not counted as irreversible and are reversible only if no undeclared observer acted. The shipped program-run count is sized from measured session data and reviewed per release (sr60); when reached, the run parks with a notice (sr04).
- sr101 Storage loss (refines sr02) (basis tm5, tm7, df6): 'Owner' means df6's sense only. A supervisor detecting storage loss ends or parks dependent runs outside the record; the report, once it can be written, says so.
- sr102 Acceptance binding (basis df11, tm9, df12): An acceptance names the report's, the final work state's and the contract version's digests; the principal is given the head digest after the acceptance entry, and only then is the snapshot released.

## Budget pass 1

- replace df2: Shortened the harness-effect clause. Meaning is unchanged.
- replace df3: Tightened the setter and agent-term wording. Meaning is unchanged.
- replace df5: Moved the price-table, allowance-kind and lifetime details to sr07, sr65 and sr75. The shipped-default clause the owner settled is kept word for word.
- replace df6: Moved the sub-details of the trusted-base list to sr103: the person-credential rule, the provider declaration contents, the embedding product and host tools. The storage-fencing clause that tm10 needs is kept unchanged.
- replace df7: Moved the field list of a measured property to sr105.
- replace va8: Moved the interactive program-run count and its park to sr100, where they are already written. The owner-settled content is kept: profile-or-default filling, never zero or unlimited by omission, no refusal, no question before starting, narrower unattended grants.
- replace pm1: Moved the method for scoring generation pairs to sr106.
- replace tm1: Shortened the derivation to the steps that use deps. The text is unchanged.
- replace tm2: Merged the three overrun cases into one sentence and shortened the derivation. Every condition is kept: worst-case reservation, refusal when no worst case is declared, release paths, fenced release of unstarted holds, reported unended holds and overruns.
- replace tm3: Shortened the derivation. The text is unchanged.
- replace tm4: Tightened the text and the derivation. Every condition is kept: copy, digest-fixed inputs, the grant for unconfined worker code, held-out lifetime returns, measured judges, the law-check closure.
- replace tm5: Dropped the pointer to tighter design bounds (sr34 stays under ds7). Merged derivation steps.
- replace tm6: Replaced the restated summary floor with a pointer to sr93. Shortened the derivation. The owner-settled safe default is kept: refuse and continue, or wait if the contract asks, never a yes.
- replace tm7: Shortened the derivation. The text is kept, including the owner-settled rule that before confinement grants and stops bound only the effects the core rules on.
- replace tm8: Moved the scope of the value cap to the spec rows it already cites (sr45, sr54, sr85). Shortened the derivation. Exceptions (i) and (ii) and the filled-declaration caveat are kept.
- replace tm9: Tightened the text and the derivation. All claims about detection and its limits are kept.
- replace tm11: Tightened the marks sentences and the derivation. All mark-propagation conditions are kept.
- replace tm12: Dropped the sentence on persons-only M, which sr88 already states. Shortened derivation steps 6 to 9. Step numbering is kept so the references to 'tm12 step 5' still hold.
- replace pm16: Shortened the falsifier's list of measures. The list moved to sr106.
- replace bet: Moved the outcome rules (not supported, untested, judging at the delegated scope) to sr104. The claim and the falsifier are kept.
- moved sr103 Trusted-base list contents: Each listed part is marked proven, tested or trusted. The principal channel's authentication includes that a credential authenticated as a person's acts only for that person. Providers' declarations include provider-side execution and state kept across requests. In the in-process placement the list includes the embedding product; a host tool that executes agent-supplied content makes the run not isolated (sr98).
- moved sr104 Bet outcomes: An outcome 'not supported' is published the same way as a failed bet, as not shown to rise. If c did not rise between the compared generations, the outcome is untested and LINEAR labels stand as upper bounds. If only pm1(b) fails, the bet is judged at the scope actually delegated, and the report says that scope did not grow.
- moved sr105 Measured property fields: A measured property is stated with its method, sample, population and date, and whether the measured model could tell measurement from production. Where a model does the measuring, it also states the instrument's recall on seeded known cases.
- moved sr106 Scoring generations and commitment measures: Each pair of frontier generations is scored on the same sealed, contamination-controlled task set, or through a registered linking model. Commitment rate is metered spend plus effects ruled on per run-hour. What one effect does is files changed, bytes sent, and processes and network requests per program run or request.

## Budget pass 2

- replace df7: Field list of a measured property moved to sr105, which already holds it.
- replace df11: The digests an acceptance names are already in sr102; the definition now points to it.
- replace df13: Wording shortened; every class definition and the voiding rule are unchanged.
- replace pm3: The rule on telling measurement from production is a restatement of sr87, which keeps it.
- replace pm12: Removed the voiding sentence, which repeats df13's voiding rule.
- replace pm13: The publication rule for attention time is in sr52 already.
- replace pm14: Moved the recalibrated-set reporting detail to the new spec row sr107.
- replace tm1: Derivation shortened to the steps that use deps; text unchanged.
- replace tm2: Hold-release wording shortened, with the mechanisms pointed to sr38 and sr53. The fencing condition stays. Derivation shortened.
- replace tm4: Wording shortened; every reach condition stays. Derivation cut to the steps that use deps.
- replace tm5: Wording and derivation shortened; conditions unchanged.
- replace tm6: The list of demand kinds is in sr68 and the summary floor is in sr93, so both now point there. The safe default is kept as the owner settled it. Derivation shortened.
- replace tm7: Wording and derivation shortened. The rule that before confinement only decided effects are bound is kept, as the owner settled.
- replace tm8: The uncounted-writes wording is in sr100, so it now points there; other wording shortened. Derivation shortened.
- replace tm9: Wording and derivation shortened; conditions unchanged.
- replace tm10: Derivation shortened. It still uses no clock, as the owner settled.
- replace tm11: The stateful-provider and harness-output clause is shortened; sr58 and sr36 carry the detail. Derivation shortened.
- replace tm12: Derivation wording shortened. The step numbers stay, since tm3, ds4 and bet cite step 5.
- moved sr107 Elicitation falsifier: recalibrated set: When pm14 is tested, the share of errors elicitation removes is measured on the fixed production task set. The share on a set recalibrated to about 50 % unelicited success is reported beside it.

## Budget pass 3

- replace df2: Delete a restatement: the clause equating 'the core decides' with rulings is used by no statement.
- replace va4: Delete the restatement of df2's harness-effect bound; the limit clause already covers every effect.
- replace tm2: Delete the restatement of one fenced owner per ledger (df5, df6); shorten the derivation and keep each dep step.
- replace tm4: Shorten the derivation to the steps that use deps.
- replace tm6: Shorten the derivation; the text and the safe default are unchanged.
- replace tm7: Shorten the derivation; delete the scaling clause that restates df13's voiding rule. The sentence on grants and stops before confinement is kept.
- replace tm8: Tighten the allowance sentence (the cumulative cap is kept), shorten the derivation and the scaling argument.
- replace tm11: Shorten the derivation to the steps that use deps.

## Budget pass 4

- replace ds4: Moves the fixed wording the report must carry about 'verified' into spec row sr109 and shortens the phrasing. The deps and the support for tm3 and tm6 are unchanged.
- replace ds5: Moves how records nest (each agent's record anchored in its parent's) and the record space held for ending into spec row sr108. The deps and the support for tm9 and tm10 are unchanged.
- moved sr108 Record nesting and ending space: Each agent's record is anchored in its parent's. Record space for a stop, its teardowns and the report is held before other writes (sr79).
- moved sr109 Report states what 'verified' means: The report states that 'verified' confirms the principal's checks only, and that the principal answers for whether those checks are adequate.

## New values for the owner

- va9: How should a delegate's decision weigh in M against a person's decision of the principal? Options: (a) unit weight, as the principal's own; (b) zero, counting only persons' decisions; (c) the measured attention it costs persons of the principal. Whichever is chosen is registered under sr88 before data collection, and M over persons only is published beside it.
