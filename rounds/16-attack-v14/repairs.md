# Round 14 (attack on v14): defects and repairs

Landed objections grouped by a blind clusterer into root defects; a defect's severity is the highest final severity of its members.

|defect|severity|statements|failure|objections|repair|
|---|---|---|---|---|---|
|K1|medium|tm8, ds8|tm8 and ds8 do not say how a default model request to a per-request billing host is classed, so sr45 with sr51's zero cap (refused) and sr29 (exempt) give opposite rulings.|MAT073|replace tm8, replace ds8|
|K2|high|va4, df2, tm4|va4(1) makes all check worker code agent-submitted and so in need of a grant, but df2 and tm4 let confined check worker code run without one.|HOS124, FOR089, MAT069|replace df2, replace va4, replace tm4|
|K3|low|px2|px2 gives one LINEAR label to a bundle of practices although pm14 makes the elicitation part FALLS under df13.|SCA084|replace px2, add px3|
|K4|medium|ds2, va8|ds2 restates va8 and has drifted from it: unset grants go straight to the shipped default and skip the standing profile.|MIN115|replace ds2|
|K5|low|tm8|tm8 classes in-scope writes under a filled unobserved declaration as irreversible, yet exempts them from the allowance it says every irreversible effect draws on, so the guarantee fails for default runs.|HOS126, FOR088|replace tm8|
|K6|low|tm8, df12|tm8's counting rule for irreversibility disagrees in both directions with df12's world-fact definition, so the theorem does not follow from the definition.|LOG004|replace df12, replace tm8|
|K7|medium|df6, va5, df1, df7|Listing possibly-model software delegates in the trusted base makes guarantees depend on a model's correctness, which va5 forbids.|MAT070, DIM142, ECO035, LOG001, AGI019, HIS052|replace df6|
|K8|medium|tm7, df4, va4|tm7 refuses agent-submitted effects after a stop, yet stop judging must run agent-authored check code, so the judging df4 requires cannot happen and the label is unverified by construction.|HOS125|replace tm7|
|K9|medium|df4, df12, tm8, tm3, pm1, df5, df3|'Scope' is undefined and used in at least four senses (file set, reach of guarantees, delegated work, grouping), so tm3's count is ambiguous.|HOS129|replace df3, replace df4, replace df5, replace df12, replace tm3|
|K10|low|va8, ds2, ds3|These labels and arguments talk about attention, but M counts decisions, so the factor named is not one df13 labels on.|SCA083|replace va8, replace ds2|
|K11|medium|pm18|pm18's first falsifier clause is a 2029 level test that cannot fire earlier and does not tie the proof rate to model improvement, so the trend ds3 relies on goes untested.|SKE064|replace pm18|
|K12|low|pm18|pm18's falsifier counts proofs against any laws, not good laws, so trivial laws can meet it while the cost of an adequate specification does not fall.|HIS058|replace pm18|
|K13|medium|tm5, tm12, pm12|Owner loss is a crash under pm12, yet tm5 treats it as a class that may fall and tm12 counts it separately, so one incident is counted twice and its trend is stated inconsistently.|SCA079|replace tm5, replace tm12|
|K14|medium|df8, tm3, tm10|'Witnessed' is ambiguous between true of the record and true of the world, and effect outcomes come from target replies (trusted-base reports) but are not classed as relayed.|LAW099|replace df8, replace tm10|
|K15|medium|df8, tm3, va4|The label ignores retries of a nondeterministic check on trivially changed digests, so the per-judging false-accept rate it reports understates the real one.|ENG047|replace ds3|
|K16|medium|df8, sr102|It is unspecified which contract version an acceptance covers when an amendment falls between the final judging and acceptance.|LAW100|replace ds4|
|K17|medium|tm2, df5, sr131|The money limit caps spend priced by the contract's table, not the invoice, and sr131's overrun paths miss price changes, currency moves and tiered billing, so a real overrun goes unreported.|ECO027, HIS054|replace tm2, replace ds1|
|K18|medium|tm8|tm8 is labelled LINEAR although pm16, which its own argument cites, makes the protection one count gives per program run fall as competence rises.|SCA078|replace tm8, add ds14|
|K19|medium|df5, df12, tm5|Store space is a shared resource that is never reserved, so unaccepted snapshots pile up into owner loss for unrelated runs on the same store.|OPE037|replace tm5, replace ds7|
|K20|medium|tm5|tm5 says waits under declared-unlimited time are 'bounded by escalation', but escalation only sends notices, so a park whose notice is delivered and never answered never ends.|LOG006|replace tm5|
|K21|low|df11, va8, pm2|'Unattended' means both a stretch with no decision and a kind of run, and the narrower grants are justified by the first sense but applied by the second.|HOS128|replace va8, replace ds2|
|K22|medium|tm12, bet|Weighting delegate decisions lets M rise when decisions shift to cheaply weighted delegates, with no added effect from the guarantees.|DIM149|replace bet|
|K23|medium|df11, pm1, bet|Competence measured as correct work at fixed wall-clock time rises with serving speed alone, while M factors speed out, so the bet can be scored on a hardware change.|AGI012, HIS059|replace df11|
|K24|medium|bet, va8|The bet lacks a premise on what share of measured runs actually carry the guarantees, though default-configured runs, where most guarantees are out of force, will dominate.|HIS053|replace bet|
|K25|medium|df8, va3, tm1|df8's 'while isolation is not held' clashes with va3, tm1(b) and sr91 over which anchored facts stay protected and from what cutoff.|HOS127|replace df8|
|K26|low|tm8|'Once per outside target an effect names' can be read as once per distinct target, which makes splitting free and contradicts the claim that the allowance defeats splitting.|LOO134|replace tm8|
|K27|medium|df3|'Contract' means both a run's terms and a target's interface promise, and df3's term list leaves out items other statements treat as terms.|HOS130|replace df3, replace va6, replace tm8, replace ds8|
|K28|medium|tm8, tm9|Scope and approval checks are made at ruling or launch time and can be bypassed by concurrent granted writes (time-of-check to time-of-use), since resolving and acting need not be atomic.|ENG046|replace df6, replace ds7|
|K29|medium|df2, df8, tm6|'Record' and a mid-run 'summary' carry guarantees but are never defined; df8 has a summary only at run end.|HOS131|replace df8|
|K30|medium|df1, df11|A software delegate's decision counts only while it is isolated, but the record need not log whether isolation held, so an auditor cannot tell whether a decision counted.|LAW102|replace ds7|
|K31|medium|df11, sr01|'Decision' in sr01's resubmission rule can mean a principal-channel act or a core ruling, and the two readings give opposite behaviour and opposite M accounting.|OPE040|declined: not addressed|
|K32|medium|tm10, va6|At-most-once holds per record entry, not per intended effect, so an agent resubmitting under a new id after an interruption causes a duplicate effect.|ENG045|replace tm10|
|K33|medium|va8, tm6, tm5|va8's fill list leaves out answer windows, escalation and park maxima, restart caps and commitment shares, though tm5 and tm6 rely on them being bounded in advance.|FOR092, OPE038|replace va8, replace ds2|
|K34|low|va6|va6 is labelled CONSTANT although its own argument says its value arrives through tm10, and similar rules carry other labels.|SCA086|replace df13, replace va8|
|K35|low|ds10, ds1|Designs link spec rows that later rows replaced, and two of them contradict live statements.|MIN114|replace ds1, replace ds10|
|K36|medium|va8|va8 is tagged AXIOM but is mostly replaceable mechanism and carries a LINEAR scaling label.|LOG009|replace va8, replace ds2|
|K37|medium|df9|'Reach' in df9's isolation is ambiguous between read, write and input influence, and no single reading fits tm4, df1 and va2.|HOS123, MAT071|replace df9, replace tm4|
|K38|medium|ds3|The built label emits 'verified' without isolation, a claim va3 says a report never makes, though the fix does not depend on the sandbox.|ECO031|replace ds3|
|K39|medium|va6, df6|A tool's own declaration is distrusted for read-only classification but trusted to license relaunching under deduplication, the more dangerous act.|ENG050|replace va6|
|K40|low|tm3, tm4, tm9, pm4|pm4 is listed as a dep of tm3, tm4 and tm9 but bears no load; va5 alone yields their conclusions.|AGI015|delete pm4, replace tm3, replace tm4, replace tm9|
|K41|low|va8, ds2|With no provider configured, the run ends at once, in effect refusing the message for a missing term, against va8.|LOG005|replace va8, replace ds2|
|K42|low|tm4, tm11|The lifetime per-digest allowance and the marks on provider responses rest on premises absent from the ledger (digests recurring across runs, providers keeping state).|FOR091|replace tm4, replace tm11|
|K43|medium|pm3|pm3's falsifier counts only audits the model cannot tell from production, so it becomes permanently untestable as capability rises, and sr87 and sr118 disagree on that criterion.|MAT075, AGI011|replace pm3, replace ds3|
|K44|low|tm4|tm4 step 1's out-of-reach conclusion needs df9, which is not a dep, and it cites pm3 where the real reason is va5 and tm1.|FOR090|replace tm4|
|K45|medium|ds11|ds11 is labelled CONSTANT although its effect on M is the sum of the competence-dependent guarantees it keeps correct.|SCA080|replace ds11|
|K46|medium|bet|The bet's falsifier does not factor out approvals required by outside rules, which push M toward 1 and can produce a false refutation.|FUT108|replace tm12, replace bet|
|K47|medium|tm2|tm2 says holds are released 'only per sr38 and sr53', which contradicts the releases in sr05, sr89 and sr02.|MAT072|replace tm2, replace ds1|
|K48|low|tm11|tm11's sticky per-agent taint and its join rule are design choices that do not follow from df12 and va4(1).|FOR094|replace tm11|

## Edits

- replace df2 (K2): Check worker code needs a grant whether confined or not (va4(1)); df2 now agrees. Paid by: Shorter exception clause.
- replace df3 (K9, K27): Defines work scope; completes the term list; names target-side promises 'interface declarations'. Paid by: Deletion of pm4 and the va8/ds2 duplication.
- replace df4 (K9): Uses the defined work scope. Paid by: Same length.
- replace df5 (K9): Account no longer uses 'scope'. Paid by: Same length.
- replace df6 (K7, K28): Trusts only a software delegate's machinery, not its decisions; carrying-out code acts on what was ruled (sr140). Paid by: Deletion of pm4.
- replace df8 (K14, K25, K29): Target-answered outcomes are relayed; anchored facts stay protected; a summary is defined and the report is the run's final one. Paid by: Deletion of pm4; shorter Report clause.
- replace df9 (K37): Isolation means the parts cannot be modified or controlled; reading is protected only for named parts; inputs are bounded elsewhere. Paid by: Deletion of pm4.
- replace df11 (K23): Competence is measured at a fixed serving speed, so a hardware speed-up alone cannot count as c rising. Paid by: Three words; covered by the pm4 deletion.
- replace df12 (K6, K9): Irreversibility is judged on the declarations the harness holds, matching tm8's counting rule; the snapshot covers the work scope. Paid by: Deletion of pm4.
- replace df13 (K34): Axioms are CONSTANT by role, like premises. Paid by: Same length.
- replace va4 (K2): The check term itself grants confined check worker code the judged copy and scratch space; unconfined code needs a principal-channel grant. va4(1), df2 and tm4 now agree. Paid by: Deletion of pm4.
- replace va6 (K39, K27): Only the principal or the target's operator can declare deduplication, never a generic tool; target-side 'contract' is renamed 'interface declaration'. Paid by: Deletion of pm4.
- replace va8 (K33, K34, K36, K41, K10, K21): va8 keeps only the value: flow first, and every unset term or bound filled. The grant mechanism moves to ds2. A missing provider is not a refusal. Labelled CONSTANT. Paid by: Default grant lists and spec links moved to ds2, replacing ds2's duplicate.
- delete pm4 (K40): It carried no load: va5 alone yields tm3, tm4 and tm9, which are re-pointed to va5.
- replace pm3 (K43): Tested on all audits, with distinguishability as a measured bias (sr152), so pm3 stays testable as models improve. Paid by: Shorter falsifier.
- replace pm18 (K11, K12): Clause (a) now tests yearly, across generations at fixed proof tooling, against good laws only. Paid by: Shorter premise text.
- replace tm2 (K17, K47): Money limits are stated as table-valued, and invoiced cost that departs from the table is reported (sr147). Hold release paths are listed in sr148. Paid by: Shorter derivation; the list of release rows moved to sr148.
- replace tm3 (K9, K40): The judging count is taken over runs whose work scope overlaps; pm4 is replaced by va5. Paid by: Shorter derivation step 2.
- replace tm4 (K37, K40, K42, K44, K2): 'Reach' becomes 'cannot be modified'. df9 is added to deps; pm3, pm4 and pm9 are removed. Step 4 now cites digest reuse (tm3) and provider state (sr103). Paid by: Fewer deps; shorter steps.
- replace tm5 (K19, K20, K13): Store space waits are parks (sr149). A park under unlimited time may last indefinitely. Owner loss from a crash is counted once (sr144). Paid by: Deletion of pm4.
- replace tm7 (K8): A judging that ends the run may still run check worker code under tm4 after a stop; otherwise that judging is undecided with cause 'stopped'. Paid by: Deletion of pm4.
- replace tm8 (K1, K5, K6, K18, K26, K27): tm8 is now a counting rule, with the filled-declaration exception stated where the allowance rule is. The count is per effect and per target. Metered spend draws on no value cap. Program-run counting moves to ds14 (FALLS). Paid by: The program-run sentence and derivation step 6 moved to ds14.
- replace tm9 (K40): Re-pointed from pm4 to va5. Paid by: Shorter step 1.
- replace tm10 (K32, K14): At-most-once is stated per record entry; an agent's resubmission is not deduplicated; outcomes are relayed. Paid by: Deletion of pm4.
- replace tm11 (K48, K42): Agent-level taint is derived from va5; provider state comes from declarations (df6, sr103). Paid by: Same length.
- replace tm12 (K13, K46): Adds R (approvals required by outside rules) in both arms; owner loss counts only when not caused by a crash, each incident in one class. Paid by: Deletion of pm4.
- replace bet (K22, K24, K46): Judged per configuration class (sr150), over persons' decisions as well as weighted, with R factored out. Paid by: Deletion of pm4.
- replace ds1 (K35, K47, K17): Links sr76 (which deletes sr38's withdrawn sentence), sr147 and sr148. Paid by: Spec-row ids only.
- replace ds2 (K4, K10, K21, K36, K41, K33): Realises va8 without restating it. Takes the default-grant mechanism, profile first. 'Non-interactive kinds'. Its 'of' field is now h. Paid by: The duplicated fill rule is cut.
- replace ds3 (K38, K15, K43): Drops the sentence recording a breach of va3; the qualifier is required now. Links sr145 and sr152. Paid by: Sentence deleted.
- replace ds4 (K16): Links sr146 (which contract version an acceptance covers). Paid by: Spec-row id only.
- replace ds7 (K19, K28, K30): Links sr149 (store space), sr140 (approval-bound inputs) and sr151 (delegate decisions without isolation). Paid by: Spec-row ids only.
- replace ds8 (K1, K27): A default model request is a send with no value-cap draw; 'interface declaration' wording. Paid by: Covered by the pm4 deletion.
- replace ds10 (K35): Links sr119, which replaced sr17. Paid by: Spec-row id swap.
- replace ds11 (K45): Relabelled LINEAR: its effect on M is that of the guarantees it keeps correct. Paid by: Shorter text.
- add ds14 (K18): Program-run counting split from tm8 with its premise-derived FALLS label. Paid by: Text moved out of tm8.
- replace px2 (K3): Elicitation moved to px3 with its FALLS label. Paid by: Shorter text and argument.
- add px3 (K3): Elicitation labelled FALLS by pm14. Paid by: Text moved out of px2.

## Moved to spec rows

- sr139 Value cap scope (refines sr45) (basis tm8, tm2, ds8): Among irreversible effects (tm8), the value cap applies to effects that move money, start resources billed over time, or reach a host billing per request or unit. Metered spend reserved on a limit under tm2 draws on no value cap, so a default model request without provider-side execution is a send bounded by marks (sr29).
- sr140 Act on what was ruled (refines sr55, sr74, sr121) (basis df6, tm8, ds7): Carrying-out code resolves a target and acts on it atomically, following no link changed since the ruling. An approved program run gets a digest-checked immutable copy of its approval-bound inputs, or the mechanism suspends write grants covering them until it ends; where neither holds, the approval covers those inputs only as read at launch, and the demand and report say so.
- sr141 Resubmission after interruption (refines sr01) (basis va6, tm10): In sr01 read 'with its own ruling (df2) and reservation'; the target's 'contract' means its interface declaration, made by the principal or the target's operator, never a generic tool. An agent's resubmission of an interrupted effect gets a new id; where target and argument digests match, the report pairs it with the interrupted one as a possible duplicate.
- sr142 Software delegate trust (refines sr128) (basis df6, va2, va5): A software delegate is trusted only to run its recorded code, configuration, prompt and endpoint, isolated, with authentic credentials, within its appointment. Its decisions are model outputs, bounded by sr62 and measured. Limit, top-up and write-off decisions by a software delegate are named in the report as sr80 does for terms.
- sr143 Law-check fallback trigger (refines sr137) (basis pm18, ds3): pm18's falsifier (a) is tested yearly from 2026; when it holds in a year, sr137 applies from then.
- sr144 One class per incident (refines sr70) (basis tm12, tm5, pm12): Each incident counts in exactly one S_G class. Owner loss caused by a crash counts as a crash; the owner-loss class counts only hung, cut-off or not-recording owners.
- sr145 Repeated judgings of nondeterministic checks (refines sr80) (basis df8, tm3, va3): When a judge, or a check whose verdict process runs worker code, confirmed after n judgings in the run across digests, the qualifier states n beside the per-judging false-accept rate, or the rate combined over n.
- sr146 Acceptance version (refines sr102) (basis df8, df11, tm9): An acceptance names the digest of the contract version the label was computed under and, if different, that of the version in force. An amendment that adds or tightens a check after the final judging is reported beside the label and is not covered by it.
- sr147 Invoice reconciliation (refines sr131) (basis tm2, df5, df8): Billed money is reconciled against the provider's usage report or invoice (relayed). A departure from the table valuation (price change, currency move, tier, minimum charge, rounding) is an overrun path, reported as relayed with its size and source.
- sr148 Hold release paths (basis tm2, tm11, va6): Holds of launched effects are released only per sr38 (as amended by sr76) and sr53. Holds with no recorded start are also released per sr02, sr05, sr89 and a child's return of unspent room (tm11).
- sr149 Store space (refines sr35, sr79) (basis tm5, pm9, df12): Store space is an uncarved shared resource under sr35: a run reserves its snapshot, check copies and ending space at admission or parks with that cause. An account bound on retained unaccepted snapshots is set or filled under va8; at the bound, new runs park with cause 'unaccepted backlog'.
- sr150 Bet per configuration class (basis bet, tm12): The bet is registered and judged per configuration class (confinement in force or not; shipped-default or principal-set terms); the share of runs in each class is published per release.
- sr151 Delegate decisions without isolation (basis df1, df9, df11): A software delegate's decision in a run whose record shows its isolation not held is recorded as not counted and has no effect; an acceptance releases the snapshot only once it counts.
- sr152 Gaming audits (replaces sr87's inclusion clause and sr118) (basis pm3): pm3 is tested on all ordinary production audits with seeded recall. Whether the model tells audit from production is measured as a bias with a registered tolerance, as in sr122; a class whose bias exceeds it, or with fewer audits than a registered number, is untested.
- sr153 Non-interactive kinds wording (basis ds2, va8): In sr51, sr113 and sr133, 'unattended kinds' reads 'non-interactive kinds (scheduled, loop, autoresearch)'.

## Budget pass 1

- replace df1: Moved recording and sub-appointment mechanism to sr157; sr62 reference kept.
- replace df2: Moved the list of agent-submitted effect kinds to sr154.
- replace df3: Moved the contents of interface declarations to sr155.
- replace df4: Moved the list of run ends to sr156.
- replace df8: Moved examples of witnessed facts to sr158.
- replace df11: Shortened the wording; registration of margins and tests is in sr52 and sr114.
- replace df12: Moved the snapshot retention mechanism to the sr32 and sr97 references.
- replace va4: Removed the restatement of tm4/sr112 check worker code confinement; pointer kept.
- replace pm1: Generation identity is in sr114; shortened the falsifier.
- replace pm3: The bias-tolerance mechanism is in sr152; shortened the falsifier.
- replace bet: Registration details are in sr52, sr150 and sr37; shortened the falsifier.
- replace tm1: Shortened the derivation to the steps that use deps.
- replace tm2: Shortened the text and derivation; release and overrun paths stay in sr148 and sr131.
- replace tm3: Shortened the derivation and scaling argument.
- replace tm4: Shortened the derivation to the steps that use deps.
- replace tm5: Merged duplicate clauses about parks and notices; shortened the derivation.
- replace tm6: Shortened the wording; the owner-settled safe default (refuse and continue, never a yes) is kept.
- replace tm7: Shortened the wording; kept the owner-settled clause that before confinement grants and stops bound only ruled effects.
- replace tm8: Compressed the allowance mechanism into references (sr45, sr54, sr85, sr139); shortened the derivation.
- replace tm9: Shortened the wording and derivation.
- replace tm10: Shortened the derivation; kept 'uses no clock' (owner-settled).
- replace tm11: Shortened the program-run mark clause and the derivation; same conditions kept.
- replace tm12: Shortened derivation step 1.
- replace px2: Merged px3 (elicitation) into px2: they do the same work (practices kept while measured to help). pm14 now carries elicitation's falling share here.
- delete px3: Merged into px2; it had no dependants.
- moved sr154 Agent-submitted effect kinds: Agent-submitted effects include program runs, file writes, messages, network and model requests, payments and starting an agent.
- moved sr155 Interface declaration contents: An interface declaration states what a tool, provider or target promises: deduplication, read-only, state kept across requests, and provider-side execution.
- moved sr156 Ends of a run that are judging points: Besides a claim of done and points the contract fixes, these ends of a run are judging points: exhaustion, deadline, stop, a final reply without a claim, session close.
- moved sr157 Recording delegate decisions: Each decision is recorded as a delegate's; a software delegate's decision is recorded with its model, if it has one. Sub-appointments follow sr62.
- moved sr158 Kinds of witnessed fact: Witnessed facts include an effect the core ruled on, a reservation, a stop, that a check returned a verdict on a digest, and that a target answered.

## Budget pass 2

- replace tm8: Delete restatements: the generic-tool exclusion is stated in sr64 and ds8; the program-run-count sentence restates ds14.
- replace ds8: Delete restatements of tm8 (silent declaration counts irreversible) and sr29/sr139 (model request is a send, no value cap).
- replace ds11: Move the per-effect core-version report field to spec row sr159.
- replace va8: Move the enumeration of filled time and count bounds to spec row sr160; 'every time or count bound the contract fixes' already covers them. Owner-settled content kept.
- replace tm5: Delete restatements: account allowances and store space as uncarved resources are sr71/sr149; downtime as overrun is sr89/sr131 under tm2; one class per incident is in tm12's symbols.
- replace ds2: Drop inline spec-row lists duplicated in spec_rows; owner-settled content kept verbatim in substance; add sr160.
- replace df11: Move the token-budget cap mechanism to spec row sr162; delete the restatement of df1/va2 on delegates' bounds.
- replace ds6: Delete restatement of tm7 (narrowing at spawn, revocation reaching the subtree, unconfined authority).
- replace tm12: Shorten derivation: drop the step that only restates the symbols.
- replace tm3: Re-point the step reference after tm12's derivation was renumbered (sign condition is now step 4).
- replace bet: Re-point the step reference after tm12's derivation was renumbered.
- replace df9: Move the list of kinds a listed mechanism may be to spec row sr161.
- replace pm18: Delete test-schedule detail already in sr143.
- replace ds5: Delete the autoresearch keep rule, already stated in sr21.
- replace df8: Delete the parenthetical on later amendments, stated in sr146.
- replace tm1: Delete the restatement that provider-side execution outside a listed mechanism is unconfined; df9's definition of confinement in force already says so.
- replace ds12: Move the objection's recorded form to spec row sr163.
- replace ds9: Delete restatement of tm11's laundering clause.
- replace ds7: Delete restatement of tm5 (every park records its cause). Owner-settled safe default kept.
- replace df6: Delete restatement of sr142 on software delegates' decisions.
- replace ds10: Attach spec row sr161 (listed mechanism kinds) moved from df9.
- replace ds13: Attach spec row sr162 (competence token-budget cap) moved from df11.
- moved sr159 Core version per effect: The report names the core version that ruled on each effect.
- moved sr160 Filled time and count bounds: The time and count bounds filled under va8 when unset include answer windows (sr95), park maxima, notice and escalation bounds (sr04), and restart caps (sr89); each is filled from the standing profile for the kind of run, else the shipped default, never unlimited or zero by omission.
- moved sr161 Listed mechanism kinds: A listed mechanism is an operating-system mechanism, a provider sandbox whose attestation is on the trusted-base list, or a proof under a listed closure (df10).
- moved sr162 Competence token-budget cap: In df11's competence measure, correct work is taken as the best over token budgets up to a cap fixed for each comparison and registered with it (sr52, sr114).
- moved sr163 Objection form: An objection is recorded and shown verbatim, with its author and declared assumptions.

## Budget pass 3

- replace ds6: Move the in-flight settlement field list to spec row sr164.
- replace px2: Delete restated details (elicitation gloss in pm14, quirks parenthesis); routing condition is in sr23.
- replace ds5: Shorten; loop rule detail is in sr21.
- replace ds4: Shorten wording; content unchanged.
- replace ds9: Delete redundant words.
- replace ds12: Shorten wording.
- replace ds10: Shorten wording.
- moved sr164 In-flight settlement at stop or end: At a stop or the run's end each in-flight effect is settled as done, not started or interrupted (tm10); interrupted ones are relaunched only under va6.
