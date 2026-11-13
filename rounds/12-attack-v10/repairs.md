# Round 10 (attack on v10): defects and repairs

Landed objections grouped by a blind clusterer into root defects; a defect's severity is the highest final severity of its members.

|defect|severity|statements|failure|objections|repair|
|---|---|---|---|---|---|
|K1|medium|df6, tm9|The in-process embedding product can alter the record and ledgers but is not listed in the trusted base, so a breach is attributable to neither core nor trusted base.|ENG050|replace df6, replace tm9|
|K2|low|pm10|pm10 does no work: no statement's truth or label depends on it.|MIN121|delete pm10, replace ds11|
|K3|medium|tm8, df9, df6|tm8(i) treats in-scope writes as reversible, but the snapshot is neither isolated nor in the trusted base, so it can be destroyed.|FOR095|replace df9, replace tm8|
|K4|medium|df8, tm3, tm4|The label's qualifier list omits the weaknesses tm4 and sr12 say must be reported (inputs not fixed by digest, non-disclosure only measured, judge isolation undeclared, binding not trusted), so 'verified' overclaims.|LAW099, ENG047|replace df8|
|K5|medium|bet, df11|The falsifier sets no margin, test or confidence level for 'M rises' or 'c rises', so noise or an after-the-fact choice decides the verdict.|ENG053, DIM147, SKE066|replace bet, replace df11, replace ds13|
|K6|medium|ds13, bet|The unguarded measurement arm is partly guarded (capped sandbox) and not tested for eval-awareness, which biases S_G, rho and red-team recall.|AGI026|replace ds13|
|K7|medium|ds11|ds11's affordability rests on cheap proof checking (pm10), while the real cost is finding proofs, a trend in pm17 that ds11 does not cite and has no fallback for.|SKE065|delete pm10, replace ds11|
|K8|low|tm6, tm4|'Bounded by the principal' is false when the bound is filled from the shipped default under va8.|FOR098|replace tm4, replace tm6|
|K9|medium|tm4|The scope of 'each judging returns only confirmed or not' is unstated: it conflicts with the three-valued verdicts and with ordinary checks returning evidence.|MAT077, HOS132|replace tm4|
|K10|medium|va2, df3|va2 counts only principal-set or va8-filled terms, yet df3 and df8 let delegates set terms.|HOS131|replace df1, replace va2|
|K11|low|df13, pm14|df13 says premises are labelled CONSTANT, yet pm14 is labelled FALLS (a trend px1 also carries).|MAT073, HOS127, LOG005, FUT115, SCA088|replace pm14|
|K12|medium|pm14|'Per-model adaptation' is ambiguous between phrasing and provider-quirk fitting, and only the first plausibly falls.|HIS062|replace pm14, replace px1|
|K13|high|sr38, va6, tm2|sr38 counts a billing horizon (elapsed time) as an authoritative answer under va6, so time alone licenses hold release and relaunch.|OPE036, MAT079, ENG049, HOS125|replace va6, replace tm2, replace ds1|
|K14|high|bet|The top-level bet and the bet AXIOM give conflicting falsifiers that classify the same data differently.|HIS058, MAT074, SKE063, SCA089, MIN116, LAW104, HOS126, LOG006|replace bet|
|K15|medium|pm12|pm12 is conditioned on fixed inference speed and price table, which does not hold where the bet is measured, so citations of it to keep classes from falling fail there.|SCA083, AGI010|replace bet, replace pm12|
|K16|medium|pm12, tm12|pm12 bounds incidents, but S_G counts decisions; no premise keeps decisions per incident from falling.|FOR090|replace pm12, replace tm12|
|K17|medium|tm4|The cumulative held-out bound per digest and account can be evaded across accounts, through memory, or by an amendment that resets the digest.|LOO140|replace tm4|
|K18|low|ds10, df8|ds10 requires the label to carry 'unconfined' or 'not isolated', while df8 attaches qualifiers only to 'checks passed'.|HOS133|replace ds10|
|K19|medium|df2, df9, tm8|'Program run' is ambiguous about whether harness-started check code is included, which leaves unconfined checks either uncounted or unrunnable.|LOG003|replace df2, replace tm8|
|K20|high|sr40, va4, tm2|sr40's 'billed cost unbounded' branch, and undeclared billing hosts, let effects launch with no reserved worst case, against va4(1) and tm2's refusal.|LOO135, AGI020, ENG045|replace tm8, replace ds8|
|K21|medium|tm4|Worker-written files in the digested work state count as 'fixed by digest', so a check running worker-written tests is never reported unprotected.|LOO134|replace df8, replace tm4|
|K22|high|sr14, ds7|sr14 binds an approval only to kind and target, not content or amount, contrary to ds7's 'any change voids it'.|AGI022|replace ds7|
|K23|medium|df2, df11|'Decision' means both a principal-channel act and a core ruling, and many uses are ambiguous.|MIN120, HOS130, LOG007|replace df6, replace df7, replace ds5, replace ds11|
|K24|medium|tm8|The 'unobserved' scope declaration ignores concurrent runs on overlapping scopes, so restoring a snapshot undoes other runs' work.|OPE039|replace tm8|
|K25|medium|tm12|tm12 conditions M tracking va1 on tm6 bounding attention per decision, but tm6 does not bound acceptance reading.|DIM153|replace tm6, replace tm12, replace ds13|
|K26|high|bet, tm12|The 'needed' condition is not necessary: a falling q or S_N raises M without the guarantees doing more.|FOR091|replace bet, replace tm12|
|K27|low|tm1, tm9|tm9's head-digest protection holds outside isolation, contradicting tm1(b)'s 'only while isolation holds'.|MAT076|replace tm1|
|K28|medium|tm11, tm5|tm11 and tm5 rely on carved child shares, but the built B4 lets budgetless children share the parent's pool.|FOR096|replace tm5, replace tm11|
|K29|high|df1, ds2, tm2|A delegate's bounds count decisions, not value, and ds2 lets a delegate declare a dimension unlimited where tm2 requires a person of the principal.|ECO029|replace df1, replace ds2|
|K30|low|df13|A definition carries a present-tense fact about the ledger's contents ('none does').|MIN123|replace bet, replace df13|
|K31|medium|tm6|The scaling claim 'tm6 keeps h from growing with output' is false: fixed caps turn growth into parks, acknowledgements and top-ups counted in h.|SCA084, AGI012, DIM146|replace tm6|
|K32|low|df8|The label ignores checks amended mid-run by humans (even after a refutation) and is ambiguous for autoresearch's kept state.|LAW100|replace df8|
|K33|medium|sr14, ds7|Binding approvals to the whole work-state digest voids every approval under concurrent sibling edits, using up attention.|OPE040|replace ds7|
|K34|low|tm7|'Allows no new effect in the subtree' after a stop conflicts with required harness effects (judging, teardown, report).|FOR092|replace tm7|
|K35|medium|tm4, ds1|Run reserves do not hold held-out return counts, so the account allowance can run out and leave paid runs 'unverified' without notice.|ECO035, OPE041|replace ds1|
|K36|low|tm12, df11|dM/dc is undefined when competence is only partially ordered.|MAT075|replace tm12|
|K37|medium|df8|The label does not say which verdict counts when one digest receives conflicting sampled verdicts.|ENG046|replace df8|
|K38|low|ds12|ds12's benefit depends on the model noticing a wrong goal, so it is a practice mislabelled as CONSTANT design.|DIM151|replace px1|
|K39|medium|pm3|pm3's non-falling-trend clause is stronger than tm4 needs, so its likely falsification wrongly appears to weaken tm4.|AGI014|replace tm4, replace ds3|
|K40|medium|sr33|Treating deadlines as passed when the clock cannot be checked after a restart ends every run on correlated network outages.|OPE038|replace ds5|
|K41|medium|tm9, df6|Guarantees rest on the principal's contract declarations, which are in neither the core nor the trusted base, so 'a breach is a defect of core or trusted base' fails.|FOR093|replace tm9|
|K42|medium|df12, tm8|'Snapshot' means both a pre-image copy and a write sandbox, which makes tm8(i) vacuous under one reading.|HOS129|replace tm8|
|K43|low|va8, tm8, df5|va8's 'no limit is zero by omission' contradicts the unset irreversible value cap being zero.|HOS128, DIM143|replace df5, replace va8|
|K44|medium|tm6|'Since the principal last acknowledged a summary' is ambiguous: per run or per account, and whether a delegate counts.|OPE042|replace tm6|
|K45|medium|tm12|M per accepted contract leaves out decisions on unaccepted attempts, whose rate the guarantees change.|LOG002|replace tm12, replace ds13|
|K46|medium|df5, va8|The price table that defines money spend is not filled under va8 or made a term, so who sets it, and whether it is current, is undefined.|LAW103|replace df5, replace va8, replace ds2|
|K47|low|tm7|For an incomplete stop the report can list only tracked processes, not 'what still runs'.|AGI025|replace tm7|
|K48|medium|df1, va2|A model delegate that reads worker text can be steered into widening grants and limits, with no label qualifier.|ENG048|replace df8, replace va2|
|K49|medium|pm18|pm18 ignores the principal's expertise, and fails for principals who cannot read laws.|HIS061|replace pm18, replace ds3|
|K50|low|sr42|Reviewing shipped defaults per model generation lets them go stale as prices change during a stall.|SKE071|declined: not addressed|
|K51|medium|va8, ds2|The CONSTANT label measures gross savings, while df13 classes by net effect on M, and top-ups grow.|SCA086|replace va8, replace ds2|
|K52|medium|pm9|pm9's falsifier does not test its 'rises with competence' clause.|SKE069|replace pm9|
|K53|medium|tm11|Responses from providers that keep state are not marked, so secret data can come back unmarked and leak.|LOO138|replace tm11|
|K54|medium|tm6|A delegate acknowledging summaries resets the commitment bound at will, and declared-unlimited dimensions have no bound, contrary to 'bounded too'.|DIM152|replace tm6|
|K55|medium|tm1, df9|No route lets attested provider-side execution count as confined, so 'unconfined' stops separating runs.|HIS054|replace tm1|
|K56|medium|tm3, ds4|a0 and a1 count decisions, so a sound report's reading-time saving does not appear in M, and the LINEAR label has nothing behind it.|SCA081|replace tm3, replace tm12|
|K57|medium|tm8|The LINEAR label ignores that unconfined program runs, rising with competence, drain the irreversible allowance and grow h.|AGI011|replace tm8|
|K58|low|tm10|'The run's current owner' is ambiguous between current at write and current at launch.|MAT080|replace tm10|
|K59|medium|tm2|A write-off frees room before the written-off effect bills, so spend can pass a limit without any report exceeding its declared maximum.|MAT072|replace tm2|
|K60|medium|df1, va2|A delegate can appoint or amend delegates with wider bounds, which launders va2's limit on delegates.|LOG004|replace df1|
|K61|high|bet, ds13, tm12|h is defined inconsistently: the bet counts terms the guarantees need, while ds13 and sr49 file term-setting outside h.|LOG001|replace ds13|

## Edits

- replace bet (K14, K5, K26, K30, K15): One bet text only: the header bet block (claim/status/needed/measurement/falsifier) is deleted and this AXIOM is the sole statement of the bet. Needed becomes Sufficient at fixed q, S_N, a0, a1; the falsifier uses a registered margin and test, and factors out q, S_N, price and speed (sr52); conclusion narrowed to 'at most a non-rising factor'. Paid by: Deleting the header bet block (about 1.3 KB) more than pays for the added clauses.
- delete pm10 (K2, K7): pm10 does no work; ds11's dependence on it is removed and ds11 weakened instead (K7).
- replace df1 (K29, K60, K10): Delegate bounds include value ceilings; no delegate declares unlimited or raises the account ceiling; sub-appointments only within the appointer's own bounds; setting terms is an appointable decision kind. Paid by: pm10 deletion and the shortened tm2/tm4 derivations.
- replace df2 (K19): Program run includes worker code a check runs, removing the two readings. Paid by: Net few bytes; paid by pm10 deletion.
- replace df5 (K46, K43): The price table is a contract term filled under va8; shipped default includes a dated price table; 'no zero' scoped to spend and time values. Paid by: pm10 deletion.
- replace df6 (K1, K23): In-process embedding product listed in the trusted base; 'decisions' becomes 'rulings'. Paid by: pm10 deletion.
- replace df7 (K23): 'core's decisions' replaced by 'rulings' to remove the second reading. Paid by: Same length.
- replace df8 (K4, K32, K37, K48, K21): Label computed from all verdicts on the final digest under the version in force at its judging point (named); unprotected/measured/undeclared verdicts and software-delegate grants, limits and approvals qualify the label. Paid by: pm10 deletion and header bet deletion.
- replace df9 (K3): The snapshot joins the isolated parts, so tm8(i)'s reversibility rests on a protected copy. Paid by: 14 bytes; pm10 deletion.
- replace df11 (K5): The competence margin is registered in advance (sr52). Paid by: Short; header bet deletion.
- replace df13 (K30): Removes the contingent fact 'and none does (bet)' from a definition.
- replace va2 (K10, K48): Delegates set terms within their appointment; va2 bounds authorship, and agent sway over a model delegate is bounded only by that delegate's bounds. Paid by: Header bet deletion.
- replace va6 (K13): A settlement or billing horizon is not a never-took-hold answer, so it never licenses relaunch. Paid by: Header bet deletion.
- replace va8 (K43, K46, K51): Price table filled; 'never zero' scoped to filled spend/time limits, with the irreversible value cap's zero default stated; net scaling stated with its condition. Paid by: Header bet deletion.
- replace pm9 (K52): Falsifier now tests the competence-trend clause at a fixed price table. Paid by: pm10 deletion.
- replace pm12 (K16, K15): Scaling fields say pm12 bounds incidents, not decisions per incident, which are measured; the price/speed scope is handled by sr52. Paid by: Same length.
- replace pm14 (K11, K12): Relabelled CONSTANT per df13; narrowed to phrasing and prompt adaptation. Paid by: Same length.
- replace pm18 (K49): Conditioned on principals who read the law's language, measured per class. Paid by: pm10 deletion.
- replace tm1 (K27, K55): Anchored tamper-evidence excepted from 'only while isolation holds'; step 4 states the premise actually used (the harness cannot verify a provider's mechanism). Paid by: Derivation shortened.
- replace tm2 (K13, K59): Settlement replaces 'authoritative answer (va6)' as a hold-release path and never licenses relaunch; overrun claim narrowed to include released holds that later bill. Paid by: Derivation shortened; ordering detail left in sr38.
- replace tm3 (K56): Scaling restated in decision units (acceptance acts and follow-ups); reading time published apart. Paid by: Same length.
- replace tm4 (K8, K9, K17, K21, K39): Held-out one-bit return scoped to held-out checks; three-valued verdict kept; oracle files in the definition and reported if worker-writable; bound per account and period with wider disclosure measured; bound source per va8; derivation uses only pm3's floor. Paid by: Derivation shortened; header bet deletion.
- replace tm5 (K28): A parent's pool shared by children without their own budget is named as an uncarved resource. Paid by: Header bet deletion.
- replace tm6 (K8, K31, K44, K54, K25): Bound source per va8; acknowledgement scope per run by digest or account summary; declared-unlimited exception; delegate acknowledgements bounded by df1; acceptance reading named as unbounded here; scaling argument narrowed. Paid by: Header bet deletion; derivation trimmed.
- replace tm7 (K34, K47): Stop forbids new agent-submitted effects, harness ending effects remain; incomplete stop lists tracked items as a lower bound. Paid by: Derivation shortened.
- replace tm8 (K3, K42, K24, K19, K57, K20): (i) reworded to a scope with a snapshot held out of agents' reach, with overlapping live runs counted as outside processes; check-run worker code counted apart (sr56); billing hosts per sr54; scaling argument names the h pressure from unconfined runs. Paid by: Derivation trimmed; header bet deletion.
- replace tm9 (K41, K1): Breach attribution includes declarations recorded in the contract, named in the report. Paid by: Derivation trimmed.
- replace tm10 (K58): 'Current owner' fixed to the owner current when the write was acknowledged. Paid by: Few bytes; header bet deletion.
- replace tm11 (K28, K53): Children without own budget draw from an uncarved parent pool; responses from stateful providers carry the marks sent into that state (sr58). Paid by: Header bet deletion.
- replace tm12 (K16, K25, K26, K36, K45, K56): Discrete differences along a chain where c rises; falling q/S_N effect named; incidents vs decisions per incident separated; unaccepted attempts counted; a0/a1 include follow-ups; tm6 does not bound acceptance reading. Paid by: Header bet deletion.
- replace ds1 (K35, K13): Cites sr56 (held-out final-judging reserve) and sr53 (settlement). Paid by: Spec row ids only.
- replace ds2 (K29, K46, K51): Only a person of the principal declares unlimited; price table named on the first line; net scaling stated with sr60's condition. Paid by: Header bet deletion.
- replace ds3 (K49, K39): States the claim resting on pm17 and pm18 instead of citing them unused; gaming premise used for its floor only. Paid by: Header bet deletion.
- replace ds5 (K23, K40): 'record of every ruling, principal decision and effect'; replay reproduces rulings; cites sr57 (unverified clock parks) and sr53. Paid by: Few bytes.
- replace ds7 (K22, K33): Approval binding delegated to sr55: full-effect digest and read paths, not the whole work state. Paid by: Same length.
- replace ds8 (K20): Undeclared hosts are billing hosts of unknown worst case; no unbounded branch without a person's grant (sr54). Paid by: Header bet deletion.
- replace ds10 (K18): Qualifiers attach to 'checks passed'; the report states confinement and isolation for every label. Paid by: Few bytes.
- replace ds11 (K2, K7, K23): Drops pm10; a rule without a completed proof is listed as tested and named in the report; 'rulings' in the scaling text. Paid by: pm10 removal from text and deps.
- replace ds13 (K61, K25, K45, K6, K5): h includes terms needed only by a guarantee (sr61); unaccepted attempts counted; attention per accepted contract published; registration and capped-arm bias per sr52. Paid by: Header bet deletion (its measurement text moves here and to sr52).
- replace px1 (K12, K38): Provider-interface adaptation listed as a compatibility practice with no trend; objections' benefit listed as a practice. Paid by: Header bet deletion.

## Moved to spec rows

- sr52 Bet registration, price and arm bias (basis bet, tm12, ds13, df11, pm12): Before the earlier generation's data are collected, register per competence measure the margin (df11), and for M the minimum effect on log M, a one-sided test and confidence level; a smaller rise counts as not rising. Compare at a fixed price table and inference speed, or rescale limits by the price ratio and factor speed out, publishing the price and speed effects apart. Factor out changes in q and S_N, and publish D0 - D1 per contract beside M. A capped-exposure unguarded arm counts incidents only up to where its cap acts; its S_G is reported as a lower bound with the bias stated. Decisions per incident are measured per class. a0 and a1 count every acceptance act and follow-up; acceptance time, attention time per decision class and attention per accepted contract are published beside M.
- sr53 Settlement answers (replaces sr38's last sentence) (basis va6, tm2, tm10, sr33): A provider-declared billing horizon, usage endpoint or status answer is a settlement: it releases a launched effect's hold under tm2, recorded as a possible overrun; a horizon is a use of the harness clock (sr33). It is never a never-took-hold answer under va6 and never licenses relaunch; only an answer by which the target guarantees it rejects any later arrival of that launch does.
- sr54 Billing hosts without a declared worst case (replaces the unbounded branches of sr10 and sr40) (basis va4, tm2, tm8, ds8): A destination not declared non-billing on the principal channel is a billing host of unknown worst case. A program run whose grants reach one is admitted only if its requests are metered through the core, it reserves a declared worst case, or a person of the principal grants unbounded value for that target on the principal channel (sr45), reported as declared unlimited; otherwise it is refused.
- sr55 Approval binding (replaces sr14) (basis tm6, ds7, va1): An approval binds to the digest of the full effect: kind, target, all arguments, content and declared worst case; for a program run also to the digests of the executable, its named inputs and, under confinement, the paths its read grants reach, not the whole work state. The carrying-out code re-checks them at launch; any difference voids the approval and asks again, counted against the allowance. The attention each demand costs is measured (ds13).
- sr56 Check reserves (basis tm4, tm8, ds1, sr44): At admission the run reserves on the account one held-out return per held-out check digest for its final judging; a run that cannot reserve it parks with that cause. Worker code a check runs unconfined is counted apart from the irreversible allowance, against a run reserve held first (sr44), and reported.
- sr57 Unverified clock after restart (replaces sr33's 'if unchecked' clause) (basis tm5, tm2, ds5, sr04, sr05): If after a restart the harness clock cannot be checked against an outside reference, the run parks with cause 'clock unverified' (bounded under sr04), launches nothing time-bounded and keeps its reserves (sr05); the deadline counts as passed only when a monotonic lower bound on elapsed time from the record reaches it.
- sr58 Marks on stateful provider responses (basis tm11, va4, df6): A response from a provider declaring state across requests carries at least the join of the marks sent into that state scope, kept on the account ledger; from a provider whose state is undeclared, the highest mark ever sent to it.
- sr59 Price table default (basis va8, df5, ds2): A run with no price table set takes the standing profile's, else the shipped dated table, recorded with digest and source and named on the report's first line.
- sr60 Default review (basis va8, ds2, sr42): Shipped defaults, price table included, are reviewed per release and whenever a price table they depend on changes, so that top-ups per contract caused by filled values do not rise with cost per contract; the top-up rate is published per release.
- sr61 Decision causes split (refines sr49) (basis tm12, ds13, sr49): sr49's 'a term set' is split into 'a term needed only by a guarantee' (grants, the irreversible allowance and its caps, the attention allowance, delegate bounds; counted in h) and 'a term in both arms'. Decisions on attempts that end unaccepted are recorded with that cause and counted per accepted contract.

## Budget pass 1

- replace df1: Appointment mechanics moved to sr62; definition keeps what delegates are and who may appoint.
- replace df8: Qualifier list shortened without dropping a qualifier.
- replace pm3: Recall method referenced to sr48.
- replace pm13: Counting rule for externally required approvals already in sr49.
- replace va8: Scaling argument shortened; settled text kept.
- replace tm1: Derivation shortened to steps using deps.
- replace tm2: Write ordering detail left to sr38/sr53; derivation shortened; all conditions kept.
- replace tm3: Derivation shortened.
- replace tm4: Provider non-disclosure conditions and period detail moved to sr63; derivation shortened.
- replace tm5: List of uncarved resources referenced to sr35; derivation shortened.
- replace tm6: Derivation and scaling argument shortened; settled safe default kept.
- replace tm7: Text and derivation shortened; settled pre-confinement clause kept.
- replace tm8: Per-target-class declaration detail moved to sr64; derivation and argument shortened.
- replace tm9: Derivation shortened.
- replace tm10: Derivation shortened; no-clock condition kept.
- replace tm11: Mark mechanics referenced to sr36/sr58; derivation shortened.
- replace tm12: Text and derivation shortened; all conditions kept.
- replace bet: Registration and outcome details referenced to sr52/sr37; claim and falsifier kept.
- replace ds1: Reserve list already in sr44/sr56.
- replace ds2: Scaling argument shortened; settled text kept.
- replace ds11: Restatement of tm9 and overhead list removed.
- replace ds13: Cause list already in sr49/sr61.
- moved sr62 Delegate appointments: An appointment names the kinds of decision a delegate may take, sets terms among them, and fixes its cumulative bounds per run and per account as allowances on the account's ledger; bounds on limit, top-up and write-off decisions include a value ceiling per dimension. A delegate appoints only within a subset of its own kinds and bounds, drawn from its own, never declares a dimension unlimited and never raises the account ceiling. Each delegate decision records the appointment's digest and counts only once its draw is acknowledged.
- moved sr63 Held-out content and providers: A held-out check's content is never sent to a provider the worker also uses unless that provider declares no state across requests shared with the worker and no training use; otherwise non-disclosure is measured and reported. Returns are bounded per check digest, account and period; disclosure across accounts, periods or related digests is hidden or measured and reported (sr12).
- moved sr64 Read-only target declarations: A target's read-only contract is declared per target class by the principal or the target's operator, never by a generic tool; without such a declaration, an effect on an outside target is irreversible (ds8).

## Budget pass 2

- replace df1: Sub-appointment rules restate sr62; pointer kept.
- replace df2: Tightened wording of the effect kinds list; content unchanged.
- replace df4: Judge and held-out descriptions restated tm4; kinds kept.
- replace df5: Allowance kinds list moved to sr65; deadline mechanics are sr33's. Shipped-default wording kept as settled.
- replace pm3: Measurement method in falsifier is sr48's; shortened.
- replace tm2: Relaunch clause restated va6/sr53; derivation shortened to dep-using steps.
- replace tm3: Removed redundant clause; derivation shortened.
- replace tm4: Return bound expressed as an allowance (df5); derivation shortened.
- replace tm5: Derivation shortened to dep-using steps.
- replace tm6: Derivation shortened; settled safe default kept.
- replace tm7: Harness-effect bounds restated df2; derivation shortened. Settled pre-confinement sentence kept.
- replace tm8: Overlapping-run mechanism moved to sr66; derivation shortened.
- replace tm9: Derivation shortened by merging steps.
- replace tm10: Derivation shortened; no-clock claim kept as settled.
- replace tm11: Mark routing details are sr36/sr58's; derivation steps merged.
- replace tm12: Derivation tightened; step numbering kept (step 5 is referenced).
- replace bet: Falsifier wording trimmed; registration details are sr52/sr37's.
- moved sr65 Allowance kinds: Counted allowances: attention (demands and summary size); irreversible effects; unobserved commitment; held-out returns per check digest; a delegate's decisions.
- moved sr66 Unobserved scope and overlapping runs: A scope declared unobserved until acceptance counts as observed by a process outside the run while a live run of this harness on an overlapping scope exists; writes in it are then irreversible effects (tm8).

## Budget pass 3

- replace ds1: Shorten restated reserve detail; sr44 and sr56 already hold the mechanism.
- replace ds2: Report-line format moved to sr24/sr59; owner-settled content (va8 fill order, recording, no refusal or question, no-provider report) kept.
- replace ds4: List of agent-multipliable items is sr03's detail.
- replace ds5: Replay-input mechanisms (pinned build, recorded outputs, clock park) moved to sr67.
- replace ds7: Demand layout moved to sr68; approval binding restated sr55. Safe default (refuse and continue, never yes) kept per owner.
- replace ds8: Billing-host default is sr54's detail, already linked.
- replace ds9: At-rest mark detail is sr36's.
- replace ds10: Label qualifiers restate df8; report facts are sr18's.
- replace ds13: Counterfactual-arm and audit method is sr37/sr52's detail.
- moved sr67 Replay inputs: The harness's own build is pinned so replay reproduces rulings; model outputs are recorded, not reproduced; an unverified clock after restart parks the run (sr57).
- moved sr68 Demand layout: Each demand on the principal (question, approval, acknowledgement, amendment request, notice) leads with harness-computed facts before any agent text.
- moved sr67a Unverified-clock pointer: Covered by sr57; listed under ds5 through sr67.
