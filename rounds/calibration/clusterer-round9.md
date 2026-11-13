# Clusterer calibration on round 9

Blind clusterer (`scripts/v2/lib7.py`, `CLUSTER_RULES`): a fresh call sees the ledger v9 view and the 96 landed objections of round 9 (ids, text, counterexample; no severity, author, role or ruling), shuffled. A defect's severity is the highest final severity of its members. Three independent runs.

Reference: the main agent's reading of the 15 landed high objections (tm5 overclaims: LOG001, OPE037, ENG049, MAT074, FOR091, FOR092, HOS132, DIM147; tm11 marks vs df9: ENG048, DIM152; tm8 vs df12: FOR094, HOS128; tm7 vs pm12: AGI010; base grant: MAT073; FOR098 value cap under va8 left as its own group). Pairwise precision and recall are on those 15.

|run|defects|high|medium|low|pairs precision|pairs recall|
|---|---|---|---|---|---|---|
|1|64|7|47|10|1.0|0.967|
|2|61|7|44|10|1.0|0.967|
|3|59|7|43|9|1.0|0.967|

- **Stable.** All three runs give the same seven high defects with the same members.
- **One split against the reference.** The runs separate HOS128 (va8's none-by-default irreversible allowance refuses spawns and messages that tm8 classifies as irreversible) from FOR094 (a write inside the snapshot can be read by outside processes before a restore). The reference had both under "tm8 vs df12"; the split is defensible (different failure, different repair), so the clusterer is accepted as is.
- **Totals.** 59 to 64 distinct defects from 96 landed objections (15 high objections: 7 high defects).

### Run 1, all defects

|defect|severity|statements|failure|members (high first)|
|---|---|---|---|---|
|K1|high|va8, va4, df2|With grants unset meaning none and model requests counted as effects that need a grant, a message with no terms gets a run that cannot make its first request, which contradicts va8's no-refusal start; if model requests need no grant instead, a vendor default holds spending authority.|MAT073*, ECO028|
|K2|high|tm8, va8, ds8|tm8 calls every undeclared effect outside a snapshot irreversible (program runs, spawns, messages, model requests), and va8 sets the irreversible allowance to none, so a default run can do nothing unless a profile fills the allowance, which va8 forbids.|HOS128*, DIM145|
|K3|high|tm5|tm5 claims that no message is lost and that no agent starves or deadlocks, but its deps give only at-most-once launch and carving of the run's own limits, and nothing that rules out wait cycles or covers uncarved shared resources.|LOG001*, FOR091*, OPE037*, MAT074*, DIM147*, FOR092*, ENG049*, HOS132*, ENG050, OPE038, HIS055|
|K16|high|tm7, pm12|tm7's scaling argument says no premise keeps out-of-grant attempts from falling, while pm12's overreach clause states exactly that premise.|AGI010*, SCA085, HOS129|
|K32|high|tm8, df12|tm8 treats a write inside the snapshot as undoable, but processes outside the run (sync, CI, hooks) can act on it before a restore, so the write's consequences are irreversible under df12.|FOR094*, LOO142, MAT076, ENG051|
|K36|high|tm8, va8|'Refused while a value cap is set' is ambiguous with va8's 'unset means none', so an unset value cap may admit undeclared effects of unbounded value.|FOR098*|
|K45|high|tm11, ds9|Marks follow only sends, so a program writing marked data to an unmarked file launders it to the default mark for later readers or runs.|DIM152*, ENG048*, LOO139|
|K4|medium|tm6, pm1|tm6's conclusion depends on pm1's growth claim, which it does not need, so a competence stall voids a bound that va5 and pm5 already justify.|SKE065|
|K5|medium|pm5|pm5 claims the principal's hours stay fixed when the argument needs only a ratio (output grows faster than attention); principals moving hours into supervision falsify it while attention still binds.|AGI012|
|K6|medium|tm2, pm2|tm2 rests on pm2's clauses that are likely to be falsified (commitment rate rising with competence, total spend not falling with price), although the need for a limit fixed in advance does not depend on them.|SKE069, AGI015|
|K7|medium|df5, tm2|Nothing says how a reservation that spans an account period or a quota window is charged, or which clock decides when the boundary is crossed.|OPE045|
|K9|medium|df1, tm2|Delegates' cumulative decision bounds sit on no fenced single-owner ledger, so concurrent delegate instances can exceed them.|OPE043|
|K10|medium|df2, ds6, tm9, tm10|df2 defines an effect as something an agent submits, yet the harness's own actions (teardowns, notices, judge requests) are treated as effects, so it is unclear whether recording, launch-once and grant rules cover them.|MAT075|
|K11|medium|df13, pm2, pm9, pm10, va6|Premise scaling labels follow inconsistent conventions, and their arguments assert growth with competence, which contradicts df13's LINEAR (and va6's CONSTANT) definition; df13's classes also do not apply cleanly to premises, which have no direct effect on M.|LOG006, SCA089|
|K12|medium|df13, tm2, tm4, tm5, tm6, tm7, tm8, tm10, tm11|The theorems' LINEAR labels rest only on the absence of a premise, while pm12, tm6 and tm12 step 5 together give a case where M grows, so the labels are not derived.|MAT078, FOR095, FUT117|
|K14|medium|ds9, tm11|Their LINEAR arguments concede the class may fall per contract (and covert leaks move to S_N), which df13's LINEAR does not allow.|SCA087|
|K15|medium|tm8|tm8's LINEAR argument concedes that irreversible incidents per contract may fall with competence, which fits FALLS, not LINEAR.|SCA084|
|K17|medium|tm7, tm10|tm10 lets a superseded owner launch late an effect whose start it had written, so an effect can launch after a recorded stop, against tm7's claim of no new effect.|OPE039, LOG002|
|K19|medium|df4|A run that ends at exhaustion, at its deadline or at a stop before any judging point has no final work state, so the label and ds1's reserved judging are undefined.|HOS134|
|K20|medium|bet, ds13|The falsifier needs S_G and rho from arms with the guarantees disabled, which cannot be run in production, so M depends on the chosen simulator or estimator and the bet can dodge refutation.|HIS057, ECO035|
|K21|medium|tm12, pm12, bet|tm12 and the falsifier fix work per contract, while pm12 gets non-falling S_G from scope per contract growing, so the sign analysis and the measurement mix two incompatible readings of 'per contract'.|ENG053, LOG004|
|K22|medium|tm12|By fixing W and taking incidence equal in both arms, M excludes the main way guarantees add value: they let principals delegate wider scope.|HIS058|
|K23|medium|tm12, ds13, bet|M counts only decisions and failures found, so a deceptive model can raise measured M by speeding acceptance and hiding defects; nothing ties M to correct accepted results.|AGI022|
|K24|medium|bet|The falsifier compares generations by release date, not by measured rise in competence, so a plateau either fires it spuriously or leaves it impossible to evaluate.|FUT112, SKE067|
|K25|medium|df9, pm11|'No known escape' ignores escapes a capable agent finds and keeps undisclosed, so confinement-dependent guarantees erode with competence while pm11 stays labelled CONSTANT.|AGI025|
|K26|medium|ds10|ds10's LINEAR label ignores that more capable agents find more escapes, which moves incidents out of the bounded class as competence rises.|SCA086|
|K27|medium|df9|'Known as of the report's date' does not say whose knowledge counts, so a release's stale list can report confinement in force after an escape has been publicly disclosed.|DIM153|
|K28|medium|pm11|pm11 is historically false as a universal claim and no guarantee needs it, since df9's per-report condition already does the work.|HIS060, MIN119|
|K29|medium|df8, df1, df3|The label is qualified only when a software delegate amended the checks, not when one set or accepted them, so model-chosen checks yield an unqualified 'verified'.|ECO032, LAW101|
|K33|medium|tm8, ds8|A tool's read-only declaration describes the tool, not the target, so state-changing requests through a 'read-only' tool escape the irreversible allowance.|AGI020|
|K34|medium|tm8|A confined program run with a send grant can make many irreversible sends, which are consequences the allowance never counts, and the report does not say its counts are lower bounds.|LOO136|
|K35|medium|tm2, ds1|Spend by a program run against per-request-billed APIs is neither metered nor reserved, so a run can spend around its limit while the ledger reads within it.|LOO144|
|K37|medium|df11|'Decision' is used both for a principal's act and for the core's verdict on an effect, so M and the record have no fixed referent.|HOS127|
|K39|medium|pm10|pm10 bundles three separate claims under one disjunctive falsifier, so a stall in proof-finding voids the cheap-checking claim that ds11 relies on.|SKE064|
|K40|medium|pm8|pm8's process-hours clause is falsified by faster inference unrelated to competence, which takes down the crash premise that tm10, tm5 and tm2 need.|SKE066|
|K42|medium|pm3|pm3's falsifier excludes low rates whenever red-team gaming rises, which it does by construction, so the premise cannot be falsified.|MAT081, AGI011, LOG003|
|K43|medium|pm3, ds3|Audits and red-teaming by models that can tell evaluation from production, or that sandbag, can falsify pm3 and give low published rates, and pm3 does not require the measured model's awareness to be stated.|AGI023|
|K44|medium|tm4|Non-disclosure of held-out content ignores leakage through providers that keep state across requests, or are shared between the check or judge and the worker.|FUT113|
|K46|medium|va7, tm11, ds7|The harness's own outputs (notices, objections, summary) carry agent text, but no statement requires them to carry its mark or go only to destinations granted for it.|LOO138|
|K47|medium|tm9|The tamper evidence has no anchor held by the principal or a third party, so it gives no protection against the operator, who controls the record and the anchor store.|LAW104|
|K48|medium|tm9|'Detects any alteration after the anchor' is ambiguous, and in its tail-protection reading it is false, because an anchor covers only the prefix it was taken of.|FOR096|
|K49|medium|df1, df3|A delegate's appointment and bounds are not a versioned principal-channel term linked from each of its decisions, so whether a decision was within authority cannot be audited.|LAW102|
|K51|medium|tm2|Reserving on both the run ledger and the separately owned account ledger needs an atomic or ordered two-ledger write that no dep supplies, so holds can leak or go unacknowledged.|FOR093|
|K52|medium|tm2|A launched effect's reservation is released only on a usage report or authoritative answer, so a long provider outage holds the account ceiling indefinitely and starves other runs.|OPE040|
|K53|medium|tm5, tm7|Liveness and stop enforcement depend only on the run's owning core or its supervisor, ignoring a hung or partitioned account-ledger owner (or an unrecorded stop) that blocks every wait silently.|OPE041|
|K54|medium|ds6, va4|A teardown is a metered harness effect with no reserve set aside, so at exhaustion va4(1) refuses the teardown that ds6 requires.|HOS133|
|K55|medium|tm7, ds6|A stop or revocation ends only agents and tracked processes, so detached programs keep acting under their grants after it.|LOO137|
|K56|medium|tm1|tm1(b) says guarantees on effects submitted through the core hold without confinement, but when isolation fails programs can forge the ledger, record and policy those decisions use.|ENG046|
|K57|medium|df8|The label still reports 'checks passed (unconfined)' when, without isolation, the verdict is not a fact the harness can stand behind, which conflicts with va3.|LOG009|
|K58|medium|df8|df8 counts spend as witnessed, though it is computed from providers' usage reports, which df8 itself classes as relayed.|LAW100|
|K60|medium|px1|px1's FALLS label extends pm14's claim about phrasing to tools, routing and context, and calls context CONSTANT, although context needs grow with task length and elicitation's effect on M is zero by construction.|HIS062, SCA088|
|K62|medium|ds2|'No agent text enters a limit' is false, because agent text can steer a model-based delegate into amending a limit on the principal channel.|DIM155|
|K63|medium|ds12|ds12's value depends on the model noticing and objecting, so it is a practice, and the bounds credited to it come from tm2, tm7 and tm8.|DIM156|
|K64|medium|df11|Competence is defined by two measures with no rule for combining them, and its cap is revised over time, so dM/dc and the bet's falsifier are undefined when the two measures diverge.|MAT079|
|K8|low|df8|The label order is ambiguous about whether 'checks passed' with no qualifier ever gives way to 'verified'.|DIM154|
|K13|low|ds12, tm3|The LINEAR arguments of ds12 and tm3 depend on unstated premises about how wrong-goal incidents and a0 - a1 change with output.|SCA090|
|K18|low|tm12|Step 6's bound a0, a1 >= 1 has no support, because no statement makes acceptance a recorded act on the principal channel.|FOR099|
|K30|low|va2, va8, df3|Terms filled from the shipped default are set by the vendor, yet they count as the principal's contract, and they change across releases without any amendment.|HIS063|
|K31|low|tm2, va8|tm2 says a limit fixes the amount at risk, but declared-unlimited values and unlimited values filled from a profile fix nothing, and 'unlimited by omission' is ambiguous.|LOG008|
|K38|low|df4, df12|'Snapshot' means both df12's copy taken before the first effect and df4's judged work state.|HOS131|
|K41|low|pm12|pm12 argues from deps like a theorem, yet its crash and contention classes do not follow from pm8 and pm9, since failure rates per process-hour or per use may fall.|MAT080|
|K50|low|df3, va2, tm11|df3 counts only principal-channel or va8-filled terms, contradicting va2 and tm11, which make checks set by an agent for its child binding.|HOS130|
|K59|low|va8, ds2|The CONSTANT label ignores that fixed default limits are exhausted sooner as spend per hour rises, so the top-up decisions they cause grow with competence.|SCA083|
|K61|low|pm13|pm13 duplicates tm12's inequality, and its rho falsifier cannot be expressed, because tm12 defines rho < 1.|MIN121|
