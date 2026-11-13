# Round 13 (attack on v13): defects and repairs

Landed objections grouped by a blind clusterer into root defects; a defect's severity is the highest final severity of its members.

|defect|severity|statements|failure|objections|repair|
|---|---|---|---|---|---|
|K1|medium|tm4|tm4 claims a check's verdict is out of the worker's reach, but worker code run inside the check process (conftest, hooks, os._exit) can set the verdict without touching protected bytes.|AGI019, ENG044|replace tm4|
|K2|medium|tm12|tm12 assumes equal per-class incidence in both arms with no premise or falsifier, though va5/tm3 imply agents adapt to refusals so incidence differs.|MAT065|replace tm12|
|K3|medium|va3|va3 requires the report to say when it is outside tm1's scope, but an undetected isolation breach can erase its own evidence, so the harness cannot always know.|MAT062|replace va3, replace tm9|
|K4|medium|tm8|The irreversible count allowance has no definition of one effect's extent, so many irreversible consequences can be bundled into one counted unit.|LOO123|replace tm8|
|K5|medium|df4|df4's judging points omit runs that end without a done-claim (a final reply, session close), leaving no final work state and an undefined label.|ENG051|replace df4|
|K6|medium|tm2, tm5|tm2's complete list of overrun causes and tm5's 'ends by the deadline' fail when downtime is not counted by the monotonic elapsed-time bound, so true end time passes the deadline by an unlisted path.|LOG002, OPE036, FOR076|replace tm2, replace tm5|
|K7|medium|tm8|tm8 exempts unconfined check worker code from the irreversible allowance with no premise that its consequences can be undone, so refused effects can be routed through checks.|ENG045, LOG005|replace tm4, replace tm8|
|K8|medium|tm8, va8, tm2|Counting every unconfined program run as an irreversible effect that reserves a declared worst case against a (zero) value cap requires refusing ordinary program runs, which contradicts va8's admission of what an interactive session does.|HOS107, LOG004, DIM126|replace va8, replace tm8, replace ds2|
|K9|low|pm4|pm4 is stated absolutely but falsified statistically, and the ledger does not say what happens to the statements that cite it if it is falsified.|AGI018|replace pm4, replace tm3|
|K10|low|tm4|tm4 step 6 cites pm4, whose condition (no independent record) does not apply to a judge; the conclusion actually rests on va5 and df8.|FOR072|replace tm4|
|K11|medium|df11|df11's 'neither measure falls' has no registered margin or test, so noise decides whether c rose.|LOG009|replace df11|
|K12|medium|df11, pm1|df11's competence measure and 'frontier generation' can saturate or blur, making pm1(a) false or untestable through measurement artefacts.|HIS057|replace df11, replace pm1|
|K13|medium|df1, df11|'A person of the principal' is undefined, yet it carries load (root appointments, declaring a dimension unlimited, attended stretches), and an employee-delegate fits two readings.|MAT068|replace df1|
|K14|medium|tm12|'Accepted contract', the unit of M and of several premises, is undefined for amended or multi-report contracts.|HOS111|replace df11, replace tm12|
|K15|medium|df10|df10's good law leaves the 'stated set' of wrong programs unconstrained (it may be empty, or come from the drafter's own model family), so the measured rejection share can be vacuous or biased.|FUT096, MAT067|replace df10|
|K16|medium|tm5|tm5 overclaims: no-starvation within carved shares is not derived, and the deadline ending is stated unconditionally though it needs a live core or a supervisor.|FOR077|replace tm5|
|K17|medium|tm2|tm2's bound on time-billed resources depends on a live harness to run the teardown, an unstated premise missing from the trusted base.|OPE037|replace tm2|
|K18|medium|tm2|tm2's list of overrun causes, stated outside tm1's scope, misses currency-conversion settlements and spend through leaked credentials without isolation.|ENG050|replace df5, replace tm2|
|K19|high|tm11|Under confinement, tm11 marks a program's sends by its read grants only, not by the starting agent's mark or its inputs, so secrets leak through a low-grant program.|LOO116|replace tm11|
|K20|medium|df5, va4|'Limit' is ambiguous between principal caps, allowances and provider quotas, so the reach of va4(1)'s never-traded end is unclear.|MAT069, HOS112|replace df5, replace va4|
|K21|medium|pm3|pm3's 'non-zero share' cannot be refuted by its falsifier, which tests a rate below r, a different claim.|AGI014, MAT066, LOG007|replace pm3|
|K22|medium|pm3|pm3's falsifier can be triggered by models that recognise audits and game less during them, voiding the gaming defences.|AGI023|replace pm3|
|K23|low|tm1|tm1's derivation leaves (d) without a dep and stipulates that provider-side execution is an unconfined program run, which df2 and df9 do not support.|FOR078|replace df2, replace tm1|
|K24|medium|pm12|pm12 assumes a fixed failure rate per process-hour, though infrastructure maturity can lower crash incidents independently of competence.|HIS058|replace pm12|
|K25|low|df2|df2 fixes bare 'run' to mean the tree, but linked rows use it for trials, CLI invocations and a verb.|HOS115|replace df2|
|K26|low|tm6|tm6 step 2's 'win by fatigue' is not supported by va5 or pm5.|FOR075|replace tm6|
|K27|medium|df9|df9's 'list in force at the run' is ambiguous for long runs whose daemon cannot be upgraded mid-run.|OPE041|replace df9|
|K28|medium|df9|df9 is ambiguous on whether known escape classes count as disclosed unfixed escapes: one reading leaves no run ever confined, the other lets a known escape be filed as a class.|LOG006|replace df9|
|K29|high|tm11, va8|Without confinement, highest-mark propagation either kills interactive model requests or forces grants that empty va4(1)'s read/send rule, contradicting va8's interactive default.|DIM125|replace va8, replace tm11, replace ds2|
|K30|medium|tm8, df2|tm8 and df2 do not require in-scope targets to be judged at their real location, so a symlink makes ungranted harness effects act outside the scope.|LOO117|replace tm8|
|K31|low|tm12|tm12 step 1's citations of df11 and pm1 do not support it, and the cross-generation reading needs an unstated premise.|FOR079|replace df11, replace tm12|
|K32|medium|tm12|tm12's 'only while h and rho_k do not rise' is not derived from the partial-derivative step and is false.|MAT064|replace tm12|
|K33|low|tm3|tm3 requires separating only witnessed facts from assertions, so relayed figures appear unmarked, as if witnessed.|LAW083|replace tm3, replace ds4|
|K34|medium|df8|An externally disclosed escape is labelled witnessed (sr17), against df8's definition of witnessed as computed from the record.|HOS109|declined: not addressed|
|K35|medium|va5|va5 rests on an empirical claim without a falsifier that derivations use as a premise, not as a value.|LOG008|replace va5|
|K36|medium|bet|The bet's test becomes undecidable when capable models can tell the unguarded arm from production, since sr69 then marks every class not supported.|AGI010|replace bet|
|K37|medium|tm9|tm9's unconditional 'every effect recorded before it happens' conflicts with supervisor ending effects taken outside the record on storage loss (sr101).|FOR071|replace tm9|
|K38|high|df9, df6|A software delegate's code and configuration are neither isolated nor in the trusted base, so agent programs can rewrite it and author terms against va2.|ENG048|replace df1, replace df6, replace df9|
|K39|low|df5|'Account' has several inconsistent meanings (principal-level limits, ledger-owning entity, per-agent pool).|HOS108|replace df5|
|K40|medium|tm2, va2|tm2's 'fixed before the run' exposure omits the top-ups a swayable model delegate can grant, so agents raise their own budget within the delegate's ceiling, unstated and unreported.|ECO030|replace tm2|
|K41|medium|tm9|No statement fixes how long the record, anchors and snapshot are retained, or guarantees export before deletion, so held digests can become unverifiable.|LAW087|replace va8, replace tm9|
|K42|low|df6|'Owner' is fixed to df6's core-instance sense, but linked rows use it for a task's owner.|HOS110|declined: not addressed|
|K43|low|px1|px1 is redundant with px2 and copies px2's spec links, misattributing them to elicitation.|MIN100|replace px1|
|K44|medium|df2, tm4|df2's grant exception for check worker code cites tm4, while tm4 derives it from df2, which is circular.|FOR073|replace df2, replace va4, replace tm4|
|K45|medium|df6|The trusted base omits CPU and memory, so hardware corruption would be misattributed to a core defect.|HIS056|replace df6, replace tm9|
|K46|medium|tm8, df12|Under a filled 'unobserved' declaration, tm8(i) treats live-scope writes as reversible although df12 classes them irreversible, so they escape the allowance.|LOG003|replace tm8|
|K47|medium|tm8, df12|tm8(ii) treats read-only sends as not irreversible, contradicting df12 and pm7, under which data sent out is irreversible.|MAT063|replace df12, replace tm8|
|K48|low|ds2|ds2 restates va8 and has drifted from it, omitting the default sensitivity mark from the values that need a recorded source.|MIN099|replace ds2|

## Edits

- replace df1 (K13, K38): Defines 'person of the principal'; a person under an appointment is a delegate for that decision; a software delegate counts only while isolated from the run. Paid by: Operator-declaration sentence of df3 moved to sr126; ds2 restatement of va8 cut.
- replace df2 (K23, K25, K44): Program run now includes provider-side execution, so tm1(b) follows from df2; grant exception rests on va4(1), not tm4; 'run' convention scoped to the ledger. Paid by: tm1(b) sentence shortened.
- replace df3 (): Pays for additions: operator-declaration detail moved to spec row sr126. Paid by: Self (cut).
- replace df4 (K5): Every end of a run is a judging point, so the final work state and label are always defined. Paid by: Reworded list; near-neutral; covered by ds2 cut.
- replace df5 (K20, K39, K18): Allowances (value caps included) are reserved like limits; a provider quota is not a limit; Account defined as a principal's scope of runs; conversion rule cited. Paid by: ds2 cut; px1 spec links cut.
- replace df6 (K38, K45): Adds software delegates and the processors and memory to the trusted base. Paid by: tm2 hold-release detail moved to sr38/sr53 citation; tm7 and tm11 derivations shortened.
- replace df9 (K27, K28, K38): Escape = disclosed instance; classes count only if listed before any disclosure; a disclosed unfixed instance voids confinement; the list is the one in force at each program run; software delegates isolated. Paid by: ds2 cut; tm4 law-check sentence shortened.
- replace df10 (K15): Good law requires a non-empty, independently drawn set; related-population and size rules moved to sr115. Paid by: Detail in sr115; text near-neutral.
- replace df11 (K11, K14, K12, K31): Registered margin and one-sided test for 'falls'; defines accepted contract (unit of M) including earlier versions and unaccepted attempts. Paid by: df13 trimmed; ds2 cut.
- replace df12 (K47): Irreversible narrowed to state change at a target; disclosure bounded by marks and grants, so tm8(ii) no longer contradicts df12. Paid by: Near-neutral; covered by ds2 cut.
- replace df13 (): Trimmed to pay for additions; meaning unchanged. Paid by: Self (cut).
- replace va3 (K3): Outside tm1's scope the report says so only where the loss is known or detected; undetected loss is a trusted-base defect named among what replay cannot detect. Paid by: ds2 cut.
- replace va4 (K20, K44): Never-traded end covers allowances too; worker code a check runs is agent-authored, so va4(1)'s grant rule reaches it without circularity. Paid by: tm7 derivation shortened.
- replace va5 (K35): The unfalsified empirical 'because' clause is removed; va5 is a pure criterion, and derivations citing it use it as 'a guarantee must hold for any output', which needs no evidence. Paid by: Self (shorter).
- replace va8 (K29, K8, K41): Cites the interactive mark rule (sr120) and the unattended no-unconfined-program rule (sr113); retention filled like other terms (sr124). Owner-settled content kept. Paid by: ds2 cut.
- replace pm1 (K12): Generation = registered identifier; saturated measure makes the comparison untested (sr114), not a falsification. Paid by: ds2 cut.
- replace pm3 (K21, K22): Text now states the rate claim the falsifier tests; falsifier counts only audits the model could not tell from production; tm4 rests on va5. Paid by: ds2 cut.
- replace pm4 (K9): Restated to match its statistical falsifier; tm3 step 2 also cites va5, so marking assertions survives pm4's falsification. Paid by: Near-neutral.
- replace pm12 (K24): Conditioned on fixed failure rates per process-hour; infrastructure reliability factored out of the falsifier. Paid by: ds2 cut.
- replace tm1 (K23): Provider-side execution classification now follows from df2; step 5 cites df2. Paid by: Self (shorter (b) sentence).
- replace tm2 (K6, K17, K40, K18): Overrun list completed with downtime/unverified clock and unrun teardown; exposure includes appointed delegates' remaining bounds; hold-release detail delegated to sr38/sr53; conversion handled by sr117 via df5. Paid by: Hold-release sentence shortened to spec citations; derivation steps merged.
- replace tm3 (K33, K9): Relayed facts marked apart; step 2 rests on va5 as well as pm4. Paid by: ds2 cut.
- replace tm4 (K1, K7, K10, K44): Verdict record out of reach, but worker code the check executes can steer it: own measured kind, qualifies label (sr110); confinement scopes the copy clause; unconfined grant bound to judged digest (sr112); step 3 rests on va4(1); step 6 rests on va5 and df8. Paid by: Law-check sentence shortened to df10 reference.
- replace tm5 (K6, K16): Deadline sentence conditioned on the same liveness condition; downtime handled by the elapsed-time lower bound and reported as overrun. Paid by: ds2 cut.
- replace tm6 (K26): Step 2 drops the unsupported 'win by fatigue'; the bound rests on attention (pm5) alone. Paid by: Self (shorter step).
- replace tm7 (): Derivation shortened to pay for additions; text unchanged (owner-settled clause kept). Paid by: Self (cut).
- replace tm8 (K4, K7, K8, K30, K46, K47): Count once per outside target named; unconfined program runs reserve no value (sr113); check worker code on its own allowance (sr112); scope by real location (sr121); reversibility only under a principal-set unobserved declaration, a filled one being irreversible but undrawn and reported; read-only is a send, consistent with narrowed df12. Paid by: Filled-declaration sentence replaced; detail moved to sr112, sr113, sr121.
- replace tm9 (K37, K41, K45, K3): Recording-first applies to ruled effects; supervisor endings after storage loss listed; record protection holds only while kept (sr124); hardware named as trusted-base cause; undetected isolation loss named. Paid by: ds2 cut; tm7 derivation cut.
- replace tm11 (K19, K29): A confined program's sends, writes and returns carry at least the join of the starting agent's mark and its read grants' marks, and send only where that join is granted; interactive mark rule cited (sr120). Paid by: Derivation shortened.
- replace tm12 (K2, K14, K31, K32): Incidence equality stated as a condition with differences published (sr111); false 'only while h does not rise' replaced by the derived partial condition; step 1 cites df11's accepted-contract definition and makes W's cancellation explicit. Paid by: Self (clauses replaced, near-neutral); ds2 cut.
- replace ds2 (K48, K8, K29): Replaces the drifted list with 'every term va8 lists' (mark and retention included); owner-settled content kept; cites sr113, sr120. Paid by: Self (shorter: va8 restatement cut).
- replace ds4 (K33): Report separates witnessed, relayed (with source and price-table digest) and asserted facts. Paid by: ds2 cut.
- replace px1 (K43): Spec links cut to the elicitation-specific one; routing, compaction and wire-shape links removed. Paid by: Self (cut).
- replace bet (K36): Cites sr122: distinguishability is a measured bias with a registered tolerance and a randomised capped-production arm is allowed, so the test stays decidable. Paid by: Near-neutral (one citation).

## Moved to spec rows

- sr110 Checks whose verdict process runs worker code (refines sr48, sr80) (basis tm4, va5, pm3): A check whose verdict process loads or executes files of the judged work state (imports, plugins, configuration, hooks, build scripts) is recorded as that kind; its false-accept rate is measured apart (sr48), and it adds the qualifier 'verdict process runs worker code' to sr80. A check that judges outputs from a separate process running no worker code carries no such qualifier.
- sr111 Incidence difference between arms (basis tm12, pm12): Per class, incidence per accepted contract in each arm (counted per sr70) and their difference are published beside M. Where the difference exceeds a registered margin, the class is reported 'incidence differs between arms', and M is also published with incidence held at the unguarded arm's level.
- sr112 Unconfined check worker code (replaces sr56's 'counted apart' clause) (basis tm4, tm8, va4, va8): A grant to run worker code unconfined in a check binds to the judged work state's digest; new worker code needs a new decision, counted against the attention allowance. Such judgings draw on their own irreversible allowance, a count and a value cap per run and per account, set or filled under va8 (shipped default zero for unattended kinds). The report states that their effects are uncounted beyond that count.
- sr113 Unconfined program runs draw on the count only (refines sr45, sr51, sr73) (basis tm8, va8, tm2): An unconfined program run draws one from the irreversible count and reserves no value; its billed reach outside rulings is a consequence reported unbounded (tm8), not subject to the value cap or to sr45's refusal. Unattended kinds run no unconfined program until confinement is in force; their loops and autoresearch judge progress only through checks (sr112), and the report's first line says so.
- sr114 Competence measures over time (basis df11, pm1, bet): A generation is a registered model identifier with served-model attestation. A measure whose task set reaches its registered ceiling is replaced through the registered linking model (sr106); a comparison across a saturated or unlinked measure is 'untested', never 'c did not rise'. Margins for 'falls' and 'rises' are registered per measure with one-sided tests (sr52).
- sr115 Wrong-program sets for good laws (basis df10, tm4): The set a good law must reject is non-empty, of at least a registered size, and drawn by a procedure registered independently of the drafter; size and procedure are reported. A set drawn from the drafter's or the worker's model family makes the share 'measured on a related population' (as sr96). A set below the registered size makes the law 'of measured strength'.
- sr116 Time-billed resources without a live harness (refines sr10) (basis tm2, tm5): A resource billed over time is bounded independently of harness liveness only if its target enforces an expiry no later than the deadline plus grace; otherwise the summary marks it 'bounded only while the harness is live', and billing after a teardown that did not run is an overrun (tm2).
- sr117 Conversion at reservation (refines sr07) (basis tm2, df5): The account values every reservation and its settlement at the conversion recorded at reservation; any difference from the rate at billing is reported apart and never charged past the account limit.
- sr118 Gaming audits and distinguishability (refines sr87) (basis pm3, tm4): pm3's falsifier counts only audits in which the model failed to tell audit from production, tested per audit; with fewer such audits than a registered number, pm3 is reported untested.
- sr119 Escape disclosures (replaces sr17) (basis df9, df8, tm3, ds10): Confinement is judged against the escape list in force at each program run; a disclosure during the run qualifies the label from that program run on. A disclosure after a report's date is appended as a relayed fact (source, date, content) with the witnessed fact that the report's program runs used the named mechanism version; labels are not changed. An escape class counts only if listed before any disclosure within it; a disclosed, unfixed instance voids confinement even if its class is listed.
- sr120 Interactive marks while unconfined (refines sr51, sr92) (basis va8, tm11, va4): In the shipped interactive default, the configured provider is granted the highest mark for model requests, so output of unconfined program runs does not stop later requests; no other destination gains a grant from this. The report's first line says the provider may have received data at every mark.
- sr121 Scope by real location (basis tm8, df2): A target is inside the scope only by its real location after resolving links; harness effects on scope paths (copy for a check, snapshot, restore, teardown) never follow a link out of scope; a write through such a link is an effect on its real target, ruled and counted as such.
- sr122 Distinguishability as measured bias (refines sr69) (basis bet, tm12): A randomised capped-production arm is allowed. Whether the model can tell an arm from production is measured as a bias with a registered tolerance; a class is 'not supported' only if the behaviour difference between runs the model tells apart and runs it does not exceeds that tolerance.
- sr123 Account wording (basis df5, ds1): In B4 and B11 the per-agent budget pool is read 'parent's pool'; 'account' means df5's sense.
- sr124 Record retention and export (basis tm9, va8, va3): The record, anchors and snapshot are kept for a retention term set on the principal channel or filled under va8, stated in the report; the principal may export the record (T12) before deletion; deletion happens only by a recorded principal-channel decision or at the term's end after notice.
- sr125 Owner wording (refines sr101) (basis df6, ds3): 'Owner' means df6's sense in sr02 and sr101 only; in V6, V12 and ds3's status, read 'task owner' and 'principal-set checks'.
- sr126 Operator declarations (basis df3): An operator's declaration is not a term: recorded with its author and digest, it is admitted only through the principal channel or the release's trusted list, never through an agent.

## Budget pass 1

- replace df1: Delete restated ledger detail (in sr62).
- replace df3: Move setter field format to sr130.
- replace df4: Move environment mechanism to sr129.
- replace df6: Move per-part detail of the trusted base to sr128.
- replace df9: Shorten confinement-in-force clause; no condition removed.
- replace tm2: Shorten text and derivation; all conditions and overrun paths kept.
- replace tm3: Shorten derivation.
- replace tm4: Delete restated mechanisms (in sr12, sr63, sr75, sr110, sr112); shorten derivation.
- replace tm5: Shorten wording.
- replace tm6: Merge floor sentence; safe default kept as settled.
- replace tm7: Shorten wording; pre-confinement clause kept as settled.
- replace tm8: Delete restated details (in sr64, sr112, sr113); shorten derivation.
- replace tm9: Shorten text and derivation; conditions kept.
- replace tm11: Shorten mark clauses (detail in sr36, sr58, sr92, sr120).
- replace tm12: Shorten derivation step 1; step numbering kept.
- replace pm12: Shorten wording.
- replace ds5: Shorten wording.
- replace ds6: Shorten wording.
- replace ds7: Shorten wording; safe default kept as settled.
- replace ds9: Delete restated unconfined-mark detail (in sr92).
- replace ds11: Delete restated basis of sr19; shorten.
- moved sr128 Trusted-base parts in detail: Software delegates in the trusted base include their code, configuration, prompt, model endpoint and credentials. Providers' reports include usage reports and reports of the model served, and their declarations; tools' declared contracts are trusted. Hardware means the processors and memory the core and the carrying-out code run on.
- moved sr129 Check environments: A check's environment is built by the harness and identified by digest, fixed before the check judges.
- moved sr130 Term setter field: The setter recorded with each term is the identity of the authenticating credential and its role, or 'shipped default'.

## Budget pass 2

- replace tm2: List of overrun paths (a mechanism enumeration) moved to sr131; merged the two 'report states' clauses. The theorem still says spend passes a limit only outside reservations, and tm5's 'overrun path of tm2' still resolves.
- replace tm4: Merged the two label-qualifying exceptions into one clause and shortened the judge sentence. Every condition is kept.
- replace tm6: Merged the reference and floor mechanisms into one citation of sr86 and sr93 and shortened scaling_of. The safe default (refuse and continue, or wait until the deadline, never a yes) is kept as the owner settled it.
- replace tm8: Folded the check-worker-code allowance and the count-only rule into citations of sr112 and sr113, which already hold that detail. The reversibility conditions (i) and (ii) and the allowance terms are kept.
- replace tm9: Shortened the clause on supervisor endings after storage loss. sr101 holds the mechanism.
- replace tm12: Shortened the parenthetical on incidence equality between arms. sr111 holds the publication rule. The condition is kept.
- replace va8: Restated the owner's settled default rule directly: profile or shipped default, the recording wording, never zero or unlimited by omission, and the interactive grant list. Unattended kinds point to sr51. The scaling argument is shortened.
- replace ds1: Removed the restatement of tm2's reservation and refusal rule. The statement now points to tm2.
- replace ds2: Moved the account-ceiling mechanism to sr132. Every settled owner point is kept: profile or shipped default with its recorded wording, never zero or unlimited by omission, no refused or held message, no question before starting, shipped default grants per kind of run, and the report when no provider is configured.
- replace ds3: Removed the restatement of tm4's placement rules and shortened the scaling argument.
- replace ds4: The scaling argument restated tm3's. It now points to tm3.
- replace ds6: The scaling argument restated tm7's. Text unchanged, including tm7's settled point that before confinement only decided effects are bound.
- replace ds8: Removed the restatement of tm8 (effects on the core) and shortened the wording. The classification sources and the silent-contract rule are kept.
- replace ds9: Removed the restatement of tm11's mark-propagation rules. It now points to tm11 and the spec rows.
- replace ds10: Shortened the scaling argument.
- replace ds11: Deleted 'As one sufficient choice (va1)'. It restated va1's rule on mechanisms; va1 stays a dep.
- replace df6: Shortened the storage clause. 'Only from its one current owner' already means a superseded owner's writes are refused, which tm10 needs.
- replace df9: The rules on when escape classes are listed, and that a disclosed, unfixed escape counts whether or not its class is listed, are already in sr119. They now sit there by reference.
- replace pm1: Removed the saturated-measure clause from the falsifier. sr114, which the falsifier cites, already has it.
- replace pm3: The note that tm4 rests on va5, not on this rate, appeared in both the text and the scaling argument. It is now said once, in the argument.
- moved sr131 Overrun paths: Spend or end time passes a limit only by: usage above its declared maximum; a released hold that later bills; an ending harness effect past its declared duration; a time-billed resource whose teardown no live harness ran (sr116); or downtime or an unverified clock across the deadline (sr89). Each is reported as an overrun, or a possible one.
- moved sr132 Account ceiling: The account ceiling binds all of the account's runs together, on the account's spend ledger; no agent output enters a limit or the ceiling except through a recorded decision on the principal channel.

## Budget pass 3

- replace va8: Cut the unattended value cap and unconfined-run detail, which sr51, sr73, sr113 and the new sr133 already hold. Cut the billed-reach restatement, which tm8 already states. The owner-settled content is kept.
- replace ds2: Cut the restated sr132 sentence and the label-qualifier sentence, which sr80 holds. Kept every owner-settled clause, including the no-provider report. df8 is no longer used here, so it is dropped from deps.
- replace tm4: Moved what a judge sees to sr135 and shortened the derivation to the steps that use its deps. No condition is removed.
- replace tm8: Shortened the derivation. The text and all conditions are kept.
- replace tm2: The overrun path list was restated from sr131. It now points to sr131, which keeps downtime and the unverified clock. Shortened the hold-release clause.
- replace tm5: Shortened derivation step 5.
- replace tm6: Floor-raising is a mechanism and is already held by sr93, so it was cut here. The safe default (refuse and continue, never a yes) is kept as the owner settled.
- replace tm9: Shortened the supervisor-endings clause. Cut '(hardware included)', which df6 already lists.
- replace df5: Cut 'dated per release', which sr42 holds. The owner-settled shipped-default content is kept.
- replace df6: Shortened the clock clause. Its uses are in sr33.
- replace pm18: Moved the consequence sentence out of the falsifier into sr137.
- delete px1: Merged into px2, which does the same work: a practice of per-model wording kept while measured to help. pm14 is now cited by px2, and H9 and sr23 were already on px2.
- replace px2: Takes in px1: elicitation and its falling benefit (pm14). pm14's support is re-pointed here.
- replace pm14: Re-pointed its scaling note from the deleted px1 to px2.
- replace ds3: Shortened the measurement sentence. The detail is in sr48 and sr96. Linked the new rows sr135 and sr137.
- replace ds4: Moved the field list for relayed facts to sr134.
- replace ds6: Shortened the stop and end sentence. The ending bound is in tm7 and the open items are in sr47.
- replace ds7: Shortened the allowance and commitment clauses. The detail is in sr06, sr68, sr71 and sr99. The owner-settled safe default is kept.
- replace ds10: Moved the note that proof closures are covered to sr136.
- moved sr133 Unattended default irreversible cap and program runs: Under the shipped default, unattended kinds (scheduled, loop, autoresearch) have an irreversible value cap of zero and run no unconfined program (sr73, sr113). The billed reach of program runs outside the core's rulings is unbounded and reported (tm8).
- moved sr134 Relayed facts in the report: Each relayed fact in the report names its source and, for priced usage, the price-table digest.
- moved sr135 What a judge sees: A judge sees only the principal's words and worker-authored evidence, which can steer it; its confirmation is therefore always measured, and only the fact of its reply is witnessed (df8).
- moved sr136 Escape rates include proof closures: Escape rates are published per listed mechanism, proof closures of law checks included (df10), as lower bounds with recall (sr41, sr96).
- moved sr137 Law checks optional if pm18 fails: If pm18's falsifier holds, law checks remain an optional check kind; ds3 no longer offers them for cheaper acceptance.

## Budget pass 4

- replace tm2: Move the unstarted-hold release mechanism (already in sr38) out of the theorem text.
- replace tm5: Replace the elapsed-time mechanism with a pointer to sr89.
- replace tm8: Point to sr112 and sr54 for the billing and check-worker-code details.
- replace tm9: Move the storage-loss supervisor-ending mechanism to sr138; remove the matching derivation clause.
- moved sr138 Supervisor endings after storage loss: When a supervisor ends or parks runs after storage loss (sr101), those endings are recorded once storage returns, or listed in the report as unrecorded.

## New values for the owner

- nv1: Shipped interactive default before confinement exists: unconfined program output takes the highest mark. Should the configured provider be granted the highest mark (chosen in sr120: sessions keep working, the report's first line says the provider may receive data at every mark), or should unconfined output take the default mark there (marks reported as not enforced for unconfined output)? Options: (a) grant configured provider the highest mark (current sr120); (b) unconfined output takes the default mark in the interactive default, reported as unenforced
