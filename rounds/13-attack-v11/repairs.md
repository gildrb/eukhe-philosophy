# Round 11 (attack on v11): defects and repairs

Landed objections grouped by a blind clusterer into root defects; a defect's severity is the highest final severity of its members.

|defect|severity|statements|failure|objections|repair|
|---|---|---|---|---|---|
|K1|high|bet|The top-level bet and the AXIOM bet state different falsifiers and conclusions (12-month gap vs measured competence rise, raw M vs registered margin with factors removed, constant vs non-rising factor), so the same data can falsify one and not the other.|LAW106, AGI017, FUT107, DIM150, HIS058, LOG004, MIN117, MAT072, HOS125, SKE063|replace bet|
|K2|high|bet, tm12|The AXIOM bet claims step 5's condition is sufficient for M to rise at fixed q, S_N, a0, a1, but h and rho are left free and their rise can make M fall.|HOS127, MAT073, LOG001, FOR090|replace bet, replace tm12|
|K3|high|bet, tm12|The top-level bet's 'needed' condition (h and rho S_G growing more slowly than (1-rho) S_G) is not necessary and does not match tm12 step 5.|FOR089|replace bet, replace tm12|
|K4|medium|ds13, sr37, bet|The unguarded arm's measurement does not record whether the model can tell the capped sandbox or simulation from production, so it can bias S_G either way.|AGI022|declined: not addressed|
|K5|medium|bet, sr37, sr52|The sandbox cap on the unguarded arm truncates S_G more as commitment grows (pm16), which biases the trend of M the falsifier tests.|LOG003|declined: not addressed|
|K6|medium|bet, sr37, sr52|At 200 contracts with rare incidents the test has almost no power, and an underpowered result defaults to 'did not rise' because there is no inconclusive outcome.|AGI011|declined: not addressed|
|K7|medium|tm12, bet, ds13|M counts decisions unweighted, delegates' cheap acts included, so it can move in the opposite direction to the principal's attention and liability that va1 values.|ECO032, MAT078, AGI012|replace bet|
|K8|medium|tm12|tm12 assumes q and structural incidence are equal in both arms, but the guarantees themselves change behaviour (refusals cause retries or failed attempts) and the classes are undefined without grants or limits.|DIM147, LOG006|replace pm12|
|K9|medium|tm6, ds7|The account-level attention bound is a shared, uncarved pool, so one steered run can exhaust it and force 'refuse' on every other run.|OPE038|replace tm5, replace ds7|
|K10|low|df11, va8, va1, pm2, sr51|'Unattended' means both a decision-free stretch (df11) and a kind of run (va8, sr51), and the two meanings classify runs differently.|HOS130|replace va1, replace va8, replace pm2|
|K11|medium|pm9|pm9 bundles the fact that resources are shared with a trend or quota claim, so its falsifier can fire and void citations that need only the sharing fact.|FUT113, SKE070|replace pm9|
|K12|medium|tm5, tm7, tm9|Stops, teardowns and the report all need record writes, yet tm5 counts storage neither as an owner nor as supervised, so the liveness bound is claimed when storage is unavailable.|OPE040|replace tm5, replace tm7, replace ds5|
|K13|low|df13|LINEAR is defined to include statements whose effect may fall, so it overlaps FALLS and the classes are not exclusive.|MAT075|replace df13|
|K14|low|df13, tm7|A label voided by a falsified premise has no defined replacement, so the statement is left unlabelled.|SCA088|replace df13|
|K15|medium|df1, df3, tm2, tm6|The record shows only which credential acted, yet reports assert that 'a person of the principal' set or declared a term, and software using a person's credential is indistinguishable.|LAW098|replace df3, replace df6|
|K16|medium|df8, tm4, va5|A judge verdict is a model output about worker-authored evidence, yet df8 does not mark it as measured, so a judge-only run can be labelled 'verified'.|DIM148, AGI020, ENG046, LAW103, ECO035|replace df8, replace tm4|
|K17|high|df8|A check of the contract with no recorded verdict on the final digest falls into no case, so the label can be 'verified' without that check ever judging.|HOS129|replace df8|
|K18|low|tm2, tm5, tm6, tm7, tm8, tm10|Scaling arguments cite premises (pm12, pm1, pm16) missing from their deps, so a falsification cannot be traced to them.|FOR095|replace df13|
|K19|low|ds10, tm8|ds10 lists the trend premise pm16 as a dependency although confinement is required at any competence, so the design looks contingent on that trend.|SKE068|replace df13, replace ds10|
|K20|medium|ds3, pm17, pm18|ds3 rests law checks on premises that are vague or effectively unfalsifiable and run against experience with formal specification.|HIS061|replace pm17|
|K21|medium|pm14, px1|pm14's falsifier tests a level claim (over 10 % in 2029) that its text does not make.|HIS060|replace pm14|
|K22|medium|va4, va8, sr51|The shipped interactive default admits unconfined program runs that read and send in one effect, which trades away the read/send rule va4(1) calls never traded.|DIM145|replace va4|
|K23|high|va8, sr51, sr54, tm8|Without confinement every program run reaches billing hosts of unknown worst case, so the shipped default either refuses all program runs (against va8 and sr51) or makes the zero value cap a dead letter.|LOG002, AGI019, LOO137|replace tm8|
|K24|medium|df8, va2|The label is computed under the amended contract version, and an amendment that removes a check (possibly swayed by agent text through a model delegate) adds no qualifier.|LAW099|replace df8|
|K25|medium|sr55|Approvals bind paths rather than file contents, leaving a gap between check and use for files the program reads.|LOO136|replace ds7|
|K26|medium|tm2|tm2 claims a limit fixes the time at risk, but it lists only spend overruns and neither bounds nor reports time overruns from in-flight effects.|MAT077|replace tm2|
|K27|low|df8, va3, tm3, pm4, tm2|'Report' means the harness's report, a model's account and a provider's usage report, so va3 and tm2 read ambiguously.|HOS131|replace df6, replace df8, replace pm4, replace tm2, replace tm3|
|K28|medium|tm4, df10, df6|tm4 claims a law check is confirmed for every input with no condition, although df10 makes its strength only measured when the binding mechanism is not trusted.|ENG048, FOR091|replace df6, replace tm4|
|K29|medium|df3, tm8, sr64|Declared contracts of tools, providers and targets are included in the contract yet are not principal-channel or va8 terms, so they are both terms and not terms.|MAT076|replace df3|
|K30|medium|pm1, df11|pm1's 'competence keeps rising' (any rise) differs from df11's 'c rises' (above a registered margin), so pm1 can stand while every bet comparison is untested.|SKE065|replace pm1|
|K31|medium|pm3|pm3's falsifier counts only runs the model cannot tell from measurement, a set that shrinks toward empty, so the floor and the no-fall clause become unfalsifiable and have no stated basis.|AGI014, HIS057|replace pm3|
|K32|medium|pm12, tm12, tm4, tm5, tm8, tm11, ds9|S_G covers classes (gaming, irreversible, leaks, stalls, cross-agent) that pm12's four classes do not, so 'incidents do not fall' supports only part of S_G.|FOR094, MAT074|replace tm12, replace pm3, replace pm12, replace tm4, replace tm5|
|K33|medium|df3, df1, sr62|Nothing orders concurrent or racing inputs on the principal channel, such as a delegate's decision against its revocation or conflicting amendments.|OPE042|replace df3|
|K34|medium|df1, df3, va2|A software delegate may be another run's agent, which contradicts 'no agent can write' the principal channel and lets a run's agent indirectly widen its own task.|LOO142|replace df1, replace df3|
|K35|medium|df3, df8, ds2|ds2 says a term's source never changes the label, while df8 qualifies the label when a software delegate set a term.|MAT071|replace ds2|
|K36|medium|tm1, df9|Treating every provider-side execution as unconfined rests on a false 'cannot be verified' step (attestation exists), and as such execution spreads the label stops telling runs apart.|HIS055|replace df9, replace tm1|
|K37|medium|tm1, tm8, sr51, va8|Provider-side execution counted as an unconfined, irreversible program run, combined with a zero unattended allowance, refuses every model request of unattended runs under defaults, which contradicts va8's flow.|FUT108|replace tm8|
|K38|medium|tm5|'Every park ends within a bound' is not derived from tm5's deps, and never-ending holds can make a park unbounded.|FOR093|replace tm5|
|K39|medium|tm7|tm7's 'no agent can delay' a stop and its re-check-at-launch claim lack premises covering input queuing and the gap between check and launch for the current owner.|FOR092|replace tm7|
|K40|low|df5, va8, sr51|df5 forbids a zero spend value in the shipped default, yet the shipped irreversible value cap is zero, so 'spend value' is inconsistent.|LOG005|replace df5|
|K41|medium|tm9|The report names only breaches it detects, so its silence claims more than the harness knows, against va3.|LAW100|replace tm9|
|K42|medium|tm3|Judgings are counted per run only, so selection against a check across a series of runs sharing its digest and memory is understated.|LOO141|replace tm3|
|K43|high|tm4, sr63, sr08|tm4's cumulative held-out bound conflicts with sr63's per-period allowance, which renews and lets a loop leak the hidden check without limit.|LOO135|replace tm4, replace ds3|
|K44|low|sr38, sr53, va6|sr38's unreplaced last sentence makes a billing horizon an authoritative answer, contradicting va6 and sr53.|HOS128|replace ds5|
|K45|medium|sr57, sr04|Parks during an unverified clock are bounded on that same clock and exclude downtime, so they have no trustworthy bound.|OPE044|replace ds5|
|K46|low|tm12, pm1|tm12 makes its unit and pm12 depend on the trend premise pm1, although M and pm13's condition need only one generation.|SKE064|replace tm12|
|K47|low|tm12, pm13|tm12's algebraic equivalence cites the empirical pm13, which itself cites tm12, a circular and unneeded dependency.|MIN119|replace tm12|
|K48|medium|tm12|Step 6 says pm1 keeps q from rising, but pm1 bounds failures, not decisions per failure.|LOG009|replace tm12|
|K49|medium|tm12, bet, sr52|a0 and a1 are defined as counts of acts but measured as acceptance time, mixing units.|HOS126|replace bet|
|K50|medium|tm11, ds9, va4|Marks are lost when the work state is handed over, and the report does not disclose marked content, so data leaves through the principal's own channels.|LOO140|replace ds4|
|K51|medium|tm6|tm6 only adds h, which grows with output, so its effect on M falls and its LINEAR label is wrong.|SCA081|replace tm6|
|K52|medium|va8, ds2|The CONSTANT label measures attention per message rather than effect on M per contract, and rests on sr60, which is not tied to competence.|SCA082|replace va8, replace ds2|
|K53|medium|df7, va5, tm1, df6|Guarantees are conditional on isolation, which is neither in the trusted base nor independent of model outputs, against df7 and va5.|HOS133|replace df7|
|K54|low|pm4|pm4's scaling argument asserts a trend (reports grow longer) that its falsifier does not test.|SCA086|replace pm4|
|K55|low|px1|px1's single FALLS label leaves its other practices unlabelled, against df13.|SCA087|replace ds12, replace px1, add px2|
|K56|low|tm11, tm7, ds6|tm11 and tm7 require a child's grants to be a subset of its parent's, while linked spec C4 allows direct grants beyond the parent's.|HOS132|replace tm7, replace tm11|
|K57|medium|df2, tm8, tm4, sr56|A check running worker code is a harness effect needing no grant and exempt from the irreversible allowance, so worker code can cause untraded effects through checks.|ENG045|replace tm4|
|K58|low|ds3, ds10, df8|The built label (V2, V4) gives 'verified' without isolation or confinement, against df8, and the design status does not disclose this.|AGI018|replace ds3|
|K59|medium|va1, df9|df9 defines confinement as OS-only, blocking the mechanism substitution va1 promises, for example proof-carrying programs.|FUT109|replace df9, replace ds10|
|K60|high|tm8, va8, sr51, sr66|The scope-unobserved declaration that in-scope reversibility requires is not filled under va8, so unattended default writes are either all refused or silently declared unobserved despite outside observers.|LOO138|replace va8, replace tm8, replace ds2|

## Edits

- replace bet (K1, K2, K3, K49, K7): One bet with one falsifier and one conclusion; the header block above the statements is reduced to a pointer to this statement (its separate falsifier, 'needed' and measurement lines deleted). Sufficiency now fixes h and rho_k; the general sign condition is stated. Plateau outcome stated. ds13 dropped from deps (an AXIOM does not depend on a design). Paid by: Deleting the header bet block (claim, status, needed, measurement, falsifier, ~1000 bytes) down to a one-line pointer.
- replace tm12 (K2, K3, K32, K46, K47, K48): Step 4 is algebra (pm13 dropped, cycle removed); steps 1-4 hold at one generation without pm1; step 5 includes dh, da1 and drho_k; 'pm1 keeps q from rising' deleted; S_G classes listed. Paid by: Trimmed text (removed the attention/acceptance sentence duplicated by sr52 and the held-out sentence shortened).
- replace df13 (K13, K14, K18, K19): FALLS needs a premise; LINEAR is an upper bound that may fall; a voided label gets a defined replacement; premises cited in scaling arguments are named by id as scaling dependencies. Paid by: Cuts in pm3, pm4, pm9, ds2, ds12 and the header bet block.
- replace df1 (K34): Delegates are outside every run, matching df3's 'no agent can write'. Paid by: Net-zero wording change.
- replace df3 (K15, K29, K33, K34): Setter recorded as credential plus role; operator declarations are declarations, not terms, admitted only through the principal channel or the release's trusted list; principal-channel inputs take effect in record order (sr72). Paid by: Cuts in pm3, pm9, ds2, ds12; ordering detail moved to sr72.
- replace df5 (K40): Distinguishes limits (never zero or unlimited by omission) from allowances and the irreversible value cap (may be zero). Paid by: Net-zero wording.
- replace df6 (K15, K27, K28): Authentication covers that a person's credential acts only for that person; 'usage reports'; only listed parts of a law check's closure are trusted. Paid by: Cut in pm4 and pm14.
- replace df7 (K53): Guarantees are scoped to tm1's conditions (isolation, confinement where it applies). Paid by: Cut in pm9.
- replace df8 (K16, K17, K24, K27): A contract check with no verdict on the digest gives unverified; a judge confirmation is always measured; a software delegate's removal or relaxation qualifies; 'usage report'. Paid by: Cuts in pm3 and ds12.
- replace df9 (K36, K59): Confinement defined by a listed mechanism (OS, attested provider sandbox, or proof under a trusted closure), so va1's substitution applies; provider-side execution under a listed mechanism is confined. Paid by: Cut in pm9 and the header bet block.
- replace tm1 (K36): Step 4 weakened: provider-side execution is unverified unless attested and listed. Paid by: Net-zero wording.
- replace va1 (K10): Uses df11's sense: unattended stretches. Paid by: Net-zero wording.
- replace va4 (K22): Narrowed to the core's rulings; what an unconfined program does with what it reads is named outside this end. Paid by: Cut in ds2.
- replace va8 (K10, K52, K60): Observation declaration is filled like other terms (shipped value per sr73, owner question nv1); 'scheduled kinds' replaces 'unattended kinds'; scaling per accepted contract, LINEAR upper bound. Paid by: Cut in ds2 (duplicate of this rule).
- replace pm1 (K30): Falsifier (a) uses df11's order and margin. Paid by: Shorter falsifier.
- replace pm2 (K10): Uses df11's sense. Paid by: Net-zero.
- replace pm3 (K31, K32): Trend clause dropped (no statement uses it); only a non-zero per-check floor; untestable when too few qualifying runs; the rate is measured. Paid by: Self-paying (shorter).
- replace pm4 (K27, K54): 'its account' instead of 'its report'; untested trend removed from the argument. Paid by: Self-paying.
- replace pm9 (K11): Only the sharing fact, which tm2, tm4, tm5 and ds7 use; demand trend comes through pm16. Paid by: Self-paying.
- replace pm12 (K8, K32): Incidents counted per distinct intended effect against the contract's terms in both arms (sr70); scaling names its four classes of S_G. Paid by: Shorter scaling argument.
- replace pm14 (K21): Level clause dropped from the falsifier. Paid by: Self-paying.
- replace pm17 (K20): Falsifier given a threshold so it can fire. Paid by: Cut in ds12.
- replace tm2 (K26, K27): Time overruns named and reported; 'usage report' disambiguated. Paid by: Cut in ds2.
- replace tm3 (K42, K27): Judgings counted per check digest across the account's runs sharing scope or a mediated store; 'model's account'. Paid by: Cut in ds12.
- replace tm4 (K16, K28, K32, K43, K57): Judge evidence is worker-authored, so confirmation is measured; law-check guarantee only with a fully trusted closure; check worker code holds no grant beyond the judged copy; held-out bound over the digest's lifetime (sr75); gaming class may fall. Paid by: Trimmed derivation; held-out detail moved to sr75; cuts in ds2, ds12, header block.
- replace tm5 (K12, K38, K9, K32): Storage counted among owners, write refusal is owner loss; park bound derived from va8's finite deadline, unlimited time bounded only by escalation; account allowances are uncarved (sr71). Paid by: Trimmed text; detail in sr71, sr79.
- replace tm6 (K51): Scaling names what tm6 removes against the h it adds; upper bound that may fall. Paid by: Shorter derivation.
- replace tm7 (K12, K39, K56): Storage counted among owners; 'no agent can delay it' deleted (narrowed); any launch racing the stop's record is reported; directly set grants named. Paid by: Deleted takeover-only clause and 'No agent can delay it'.
- replace tm8 (K23, K60, K37): Observation declaration filled under va8 (sr73); value cap binds only ruled effects, program-run billing outside it reported. Paid by: Shorter derivation.
- replace tm9 (K41): Breach sentence split: report names detected breaches and what replay cannot detect. Paid by: Shortened derivation step 1.
- replace tm11 (K56): Grants passed by a parent are subsets; grants set directly on the principal channel are amendments bounded by their own term. Paid by: Shortened derivation.
- replace ds2 (K35, K52, K60): Label exception for software-delegate terms; observation declaration filled; scaling per accepted contract; text shortened by pointing to va8 while keeping the settled content. Paid by: Self-paying (shorter; duplicated va8 wording removed).
- replace ds3 (K43, K58): Cites sr75 (lifetime held-out bound); text discloses that the built label emits verified without isolation or confinement. Paid by: Trimmed rationale clause on pm17/pm18.
- replace ds4 (K50): Cites sr78: report lists handed-over files marked above the scope's default. Paid by: Cut in ds12.
- replace ds5 (K44, K45, K12): Cites sr76 (sr38's stale sentence deleted), sr77 (clock-unverified park on a monotonic clock), sr79 (record space held first). Paid by: Cut in ds12.
- replace ds7 (K9, K25): Cites sr71 (account allowances shared fairly with a cap per root) and sr74 (approval binds file contents). Paid by: Shortened text.
- replace ds10 (K19, K59): pm16 removed from deps (a scaling dependency only, df13); confinement by any listed mechanism. Paid by: Self-paying.
- replace ds12 (K55): Shortened to pay for other edits; content kept. Paid by: Self-paying (shorter).
- replace px1 (K55): Split: px1 holds elicitation only, labelled FALLS by pm14. Paid by: Shorter text.
- add px2 (K55): Other practices get their own label, LINEAR as upper bound. Paid by: Text moved from px1; cuts in pm3, pm9, ds2, header block.

## Moved to spec rows

- sr69 Bet outcomes, arm distinguishability, cap bias and power (refines sr37, sr52) (basis bet, tm12, df7, ds13): Per class and generation: test whether the measured model can tell the unguarded arm (capped sandbox or simulation) from production and record the result; if it can, that class's outcome is 'not supported'. Publish the cap-hit rate of the capped arm; a comparison whose cap-hit rates differ by more than a registered amount is 'untested'. Register a power analysis (minimum detectable effect on log M; sample size from the earlier generation's rates, at least 200 accepted contracts); a comparison below it is 'underpowered', counted as not supported, never as did not rise. a0 and a1 are counted acts (sr52), acceptance time published apart. A rise in M with attention per accepted contract rising past its registered margin is 'rose in decisions only'; delegate decisions are published apart.
- sr70 Refusal-caused decisions and incident counting (refines sr49, sr61) (basis tm12, pm12, tm6): A decision on an attempt ended or failed by a guarantee's refusal or safe default is recorded with that cause and counted in h. Incidents of a class are counted per distinct intended effect (its first submission), judged against the contract's terms applied as a counterfactual in the unguarded arm.
- sr71 Account allowances are uncarved shared resources (refines sr35) (basis tm5, tm6, tm4, tm8): Account allowances (attention, irreversible, held-out returns) are uncarved account room under sr35: shared fairly across roots with a declared cap per root, so one root cannot exhaust another's share; a wait on them is a park with its cause.
- sr72 Order of principal-channel inputs (basis df1, df3, sr62): Principal-channel inputs take effect in record order. A revocation of an appointment is written first to the ledger holding its allowances; a delegate decision counts only if its appointment is unrevoked at the position where its draw is acknowledged. Conflicting amendments of one term apply in record order; the report lists superseded ones.
- sr73 Shipped default reach while unconfined, and observation declaration (refines sr51, sr54) (basis va8, tm8, tm1, df9): Interactive: default tools' program runs are admitted unconfined, each counted under tm8; their billed cost outside the core's rulings is marked unbounded on the report's first line; the zero value cap binds only ruled effects; sr54's refusal applies to grants the principal sets. The project scope is declared unobserved by shipped default, stated on the report's first line (sr66 still applies). Scheduled kinds: writes go to a harness-owned copy of the scope, unobserved by construction, handed over at acceptance; a model request to a provider declaring provider-side execution outside a listed mechanism is an unconfined program run and is refused, the report's first line saying so and naming the grant needed.
- sr74 Approval binds file contents (refines sr55) (basis tm6, tm7, ds7): An approval of a program run binds to the content digests of the files under its read grants; writes by the tree to those files are refused from approval until the program ends. For an unconfined program run the approval covers only the executable and named inputs, and the demand and the report say so.
- sr75 Held-out returns over the digest's lifetime (replaces sr63's 'and period' and sr08's last sentence) (basis tm4): Held-out returns are bounded per check digest over its lifetime on the account, never renewed by a period; they are not a renewable limit. Disclosure across accounts or related digests is hidden or measured and reported (sr12).
- sr76 sr38's last sentence deleted (basis va6, tm2, sr53): sr38's sentence making a billing horizon or usage endpoint an authoritative answer under va6 is deleted; sr53 alone governs settlement.
- sr77 Clock-unverified park bounds (refines sr57) (basis tm5, sr33): The bounds of a 'clock unverified' park are measured on a monotonic clock since restart; when reached, the run releases holds other than its run reserves and ends with its report.
- sr78 Marked files at hand-over (basis tm11, ds4, va4): The report lists as witnessed facts every file in the final work state whose recorded mark exceeds the scope's default mark.
- sr79 Record space for ending held first (basis tm5, tm7, tm9): Record space for a stop, its teardowns and the report is reserved before other writes; storage that refuses writes is owner loss under sr02.

## Budget pass 1

- replace bet: Deleted the restatement of tm12 step 5 and the pointer sentence. The registration, sample-size and power details are now covered by sr37, sr52 and sr69.
- replace tm12: Shortened the derivation to the steps that use deps. Dropped the side notes 'pairs df11 cannot order' and 'a0, a1 >= 1'. Steps are still numbered so that step 5 is the sign step.
- replace tm4: Moved the held-out return mechanics to sr63, sr75 and sr12. Dropped the restatement of df4's three-valued verdict. Shortened the derivation.
- replace tm2: Pointed the release paths to sr38 and sr53, merged the two overrun clauses and shortened the derivation. Every condition stays.
- replace tm11: Deleted the restatement of tm7's grant-narrowing and direct-grant rule (now a pointer) and the at-rest detail (sr36 covers it). Shortened the derivation.
- replace tm8: Deleted the duplicate 'cap binds only ruled effects' and shortened the core-effects sentence and the derivation. Every condition stays.
- replace tm5: Tightened the wording of the text and the derivation. Every condition and dep is kept.
- replace tm7: Deleted the list of ending effects (it restates df2) and shortened the derivation. The settled pre-confinement sentence is kept word for word.
- replace tm9: Merged the two replay-detection sentences into one and tightened the wording.
- replace tm1: Tightened the wording of (b) and of the derivation. Scope conditions unchanged.
- replace tm3: Tightened the wording. The claim is unchanged.
- delete pm17: Merged into pm18. Its only dependant, ds3, now cites pm18.
- replace pm18: Merged with pm17: both premises do the same work, supporting law checks in ds3. Both falsifiers are kept.
- replace pm12: The counting rule now points to sr70 instead of restating it.
- replace pm3: Moved the testability rule (a registered number of runs) to sr82.
- replace df8: Moved the detail of each qualifier (causes, false-accept rates) to sr80. The list of qualifiers stays.
- replace df13: Tightened the wording. The rules are unchanged.
- replace df2: Tightened the wording. The definitions are unchanged.
- replace df3: Tightened the wording. The definitions are unchanged.
- replace df4: Deleted the pointer 'their protections are tm4's', which restates tm4, and tightened the wording.
- replace df9: Tightened the wording. The digest and date of the escape-class list now point to sr41.
- replace ds2: Replaced the scaling argument, which repeated va8's word for word, with a pointer to va8. The settled text is unchanged.
- replace ds3: Re-pointed to the merged pm18 after pm17 was deleted, and tightened the wording.
- replace ds4: Moved the field list of the summary to sr81.
- replace ds6: Tightened the wording. The open-item detail is covered by sr47.
- replace ds12: Tightened the wording. The rule is unchanged.
- moved sr80 Label qualifiers: Qualifiers that turn 'verified' into 'checks passed': not isolated; unconfined (df9); a verdict unprotected, measured or undeclared, each with its cause (tm4, sr12, sr13); a judge's confirmation, always reported as measured with its kind's false-accept rate (sr48); process flagged by a named reviewer model; a term set, removed or relaxed by a software delegate.
- moved sr81 Report contents: The summary lists the principal's checks with judgings and verdict counts, each limit with its source and overruns, what confinement was in force (sr18), and handed-over files marked above the scope's default (sr78).
- moved sr82 pm3 testability: With fewer qualifying audited runs than a registered number, pm3 is reported untestable and tm4 relies only on a non-zero gaming rate.

## Budget pass 2

- replace df5: Price-table mechanism moved to sr07 by reference.
- replace df8: Qualifier list restated sr80; replaced by reference.
- replace df9: Escape-list detail is in sr41.
- replace tm1: Derivation shortened.
- replace tm2: Derivation shortened to steps using deps.
- replace tm3: Derivation shortened.
- replace tm4: Derivation shortened to steps using deps.
- replace tm5: Derivation shortened.
- replace tm6: Acknowledgement mechanism moved to sr84; derivation shortened. Safe default kept as settled.
- replace tm7: Direct-grant and stop-race mechanisms moved to sr83; derivation shortened. Pre-confinement clause kept as settled.
- replace tm8: Replenishment mechanism moved to sr85; derivation shortened.
- replace tm9: Derivation shortened.
- replace tm11: Derivation shortened.
- replace tm12: Derivation shortened; sign condition stays step 5.
- moved sr83 Direct grants and stop races: A grant set for an agent directly on the principal channel is an amendment bounded by its own term. The carrying-out code re-checks the stop at launch; an effect whose start was written before the stop was recorded, with no launch recorded before it, is reported as possibly launched after the stop.
- moved sr84 Acknowledgement resetting unobserved commitment: The per-run commitment bound (sr06) counts from the last acknowledgement of a summary naming the run by digest; the per-account bound from the last acknowledgement of an account summary.
- moved sr85 Irreversible value cap not replenished: The cumulative value cap of the irreversible allowance is never replenished by an acknowledgement; only an amendment on the principal channel raises it.

## Budget pass 3

- replace tm2: Shortened the derivation to the steps that use its deps. The text is unchanged.
- replace tm4: Tightened the wording of the held-out return bound. The mechanism stays in sr75.
- replace tm5: Removed the mechanism note that storage refusing writes counts as lost. sr79 and sr02 already say this.
- replace tm6: Moved the bound-reached notice mechanism to spec row sr86. The safe default (refuse and continue, never a yes) is kept as the owner settled.
- replace tm7: Shortened the derivation. The text is unchanged, including the owner's condition that before confinement, grants and stops bound only decided effects.
- replace tm8: Deleted 'the shipped default's cap is zero'. It repeats va8 and sr51, and step 5 of the derivation still uses va8.
- replace tm10: Deleted a restated clause: the earlier sentence already reports an unknown-outcome effect as interrupted, and step 4 of the derivation carries it. The theorem still uses no clock (storage fencing only).
- replace tm12: Shortened derivation step 9, which also restated the text. Nothing else changed.
- moved sr86 Bound-reached notice: Within each demand bound of tm6 (per run and per account), the last notice the bound allows says the bound is reached; detail beyond the bound stays in the record by reference.

## New values for the owner

- nv1: What should the shipped default say about whether processes outside the run watch the scope before acceptance (va8, tm8)? Options: (a) Interactive: project scope declared unobserved by the shipped default, stated on the report's first line; scheduled kinds write to a harness-owned copy handed over at acceptance (provisional, sr73). (b) Observed for all kinds, with every run writing to a harness-owned copy. (c) Unobserved for all kinds, stated on the report's first line.
- nv2: In M (tm12) and the bet, do delegates' decisions count the same as the principal's own? Options: (a) Count all decisions equally and publish delegate decisions apart (provisional). (b) Define M on decisions by persons of the principal only. (c) Weight delegate decisions by the attention their appointment and audit cost.

## Hand edit after the repairer

- delete the top-level `bet` block (K1 in both groupings: the bet stated twice with different falsifiers). The repairer edits statements only and cannot reach that block; the AXIOM `bet`, which the repairer maintains, stays as the one statement of the bet.
