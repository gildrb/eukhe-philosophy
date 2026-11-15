# Round 19 (attack on v19): defects and repairs

Landed objections grouped by a blind clusterer into root defects; a defect's severity is the highest final severity of its members.

|defect|severity|statements|failure|objections|repair|
|---|---|---|---|---|---|
|K1|high|va8, sr160, sr169, ds2|sr160 and sr169 say filled bounds are never unlimited, which contradicts va8, sr198 and sr205 filling unset limits as unlimited under the shipped default.|LOG004, ENG049, HOS127, MIN117, MAT072|replace ds2|
|K11|high|tm8, ds8, sr113, sr208|tm8 says every irreversible effect reserves a declared worst case against a cumulative value cap, while ds8 has unconfined and outside-reaching program runs draw only a count, with no value reserved.|ECO028, LOG002|replace tm8|
|K19|high|df9|Read literally, isolation can never hold: credential helpers that are program runs must read credentials, and every program run 'controls the execution of' the OS and hardware or writes tool reports, which df6 counts as trusted-base parts.|HOS128, MAT075|replace df9, replace df2|
|K21|high|df9, sr207, sr179|A break taints only the breaking run and later same-identity runs, though already-running runs and runs on other identities that share the reachable ledgers or anchors also lose isolation yet keep claiming it.|OPE037|replace df9, replace ds10|
|K22|high|sr207, df9|Re-attesting the listed persistent parts does not restore isolation after an unconfined break, since footholds in user-space OS state (crontab, shims, rc files) remain.|ENG046|replace df9, replace ds10|
|K23|high|df9, sr179, tm1|Isolation and the notice consider only agents and program runs, missing ruled writes whose content an outside process under the same identity later executes.|ENG047|replace df9, replace ds10|

## Edits

- replace df9 (K19, K21, K22, K23): K19: isolation narrowed to altering code, configuration or stored state, or controlling execution, beyond specified inputs; a credential helper acting as specified on its own credential is excepted. K21: a break now removes isolation for every run whose parts the breaker could reach, already running or started later. K22: later runs on the identity stay unisolated until the identity is reset or attested per sr210, not merely re-attested on persistent parts. K23: ruled writes of content that outside processes execute break isolation (sr211); unlisted executed content is named outside the guarantee. Paid by: Old sentence on same-identity runs since last attestation (sr207) replaced; delegate/judge input sentence, listed-mechanism and confinement-in-force sentences compressed; notice, qualifier, attestation and path-class details moved to sr210 and sr211.
- replace df2 (K19): States that a software delegate's execution is not a program run, so the isolation of delegates and their own credentials does not make isolation unsatisfiable. Paid by: Program-run source list compressed ('one an agent starts, worker code a check runs, a program the harness starts ... on its side').
- replace tm8 (K11): Narrowed: only ruled irreversible effects the core can value reserve a worst case against the value cap; program runs reaching outside the scope or running unconfined draw on the count only, reserve no value, and what they do is outside the cap and reported unbounded, matching ds8, sr113 and sr208. Paid by: Cut 'after which its reversibility is outside the guarantee' (implied by 'until an effect breaks isolation') and 'standing in for the scope' -> 'of the scope'; derivation steps compressed.
- replace ds2 (K1): ds2's spec rows contradicted va8: sr169 (and sr160's last clause) forbade the unlimited fill of limits. sr169 is replaced by sr209, which carries va8's exceptions; text unchanged. Paid by: No text added; one spec-row citation swapped (sr169 -> sr209).
- replace ds10 (K21, K22, K23): ds10 repeated the defective 'later runs on that identity until re-attestation' rule; it now matches the narrowed df9: every reachable run, isolation restored only by a reset or by attestation under sr210, and executed-content writes per sr211. Paid by: Sentence rewritten at equal length; details in sr210 and sr211.

## Moved to spec rows

- sr209 Filled bounds carry va8's exceptions (replaces sr160's last clause and sr169) (basis va8, df5, ds2, tm6): A term filled under va8 is never zero by omission, allowances excepted (df5), and never unlimited by omission, limits and the unobserved-commitment allowance excepted: the shipped default leaves those unlimited, recorded and shown as 'until finished, shipped default' (va8, sr198, sr205). sr160's last clause and sr169 read so.
- sr210 Exposure of other runs and restoring isolation (refines sr179; replaces sr207's attestation clause) (basis df9, va3, tm1, ds10): A break (sr179) makes every run not isolated from the break's position if the breaking program could reach its df9 parts, whether the run was already running or started later and on any identity. Those parts include spend and account ledgers, anchor stores, check environments and standing profiles on the machine. Each such run gets the 'not isolated from position X' notice. Where reach cannot be determined, its label carries 'exposure undetermined'. Later runs on the breaking identity stay not isolated until either the identity is replaced or reset (fresh account, container or VM), or an attestation is made. That attestation covers sr207's persistent parts and the identity's persistence and execution paths listed per release: scheduled jobs, user service units, shell startup files, PATH and preload shims, toolchain directories and cached check images. It must also confirm that no process of the identity survives from the break. A foothold outside the listed paths is outside the guarantee and named in the release notes.
- sr211 Ruled writes that outside processes execute (refines sr179) (basis df9, tm1, va3, ds10): A ruled write to a path class that processes outside the run execute under the same identity is an effect that can break isolation. The classes are listed per release: version-control hooks, environment loaders, editor auto-run tasks and build hooks. The pre-loss notice (sr179) precedes such a write, and it is listed at hand-over. Scheduled, loop and autoresearch runs refuse it and state the reason. Content executed from paths outside the list is outside the guarantee.

## Budget pass 1

- replace ds10: Restatement of df9's break rule replaced by a pointer to df9 (rule kept there with sr179, sr210, sr211); owner-settled confinement design (D4, D5, D19) kept verbatim.
- replace ds8: Second sentence restated tm8's last sentence; replaced by a pointer to tm8, detail stays in sr112, sr113, sr208.
- replace tm5: Deleted the message at-most-once sentence: a restatement of tm10 for one effect kind (messages are recorded effects; sr34, sr141 carry the detail). Derivation step and now-unused deps va6, tm9, tm10 removed; ds7 now depends on tm10 directly for sr34.
- replace ds7: Re-pointed: takes tm10 as a dep for message launch-once (sr34), formerly reached through tm5. Text unchanged (owner keeps the safe default and D21).
- replace df9: Isolation list: anchors and software delegates are trusted-base parts (df6), covered by 'any other trusted-base part'; 'shared ledgers and anchors included' is in sr210; the delegate/judge input sentence moves to sr212. Condition that content executed outside sr211's classes is outside the guarantee kept.
- replace df2: Examples of harness-started programs (provider CLIs, credential helpers) are named in sr200; the definition already covers every program other than Eukhe's own processes, its launcher and software delegates.
- replace tm4: Wording tightened: the shipped unconfined grant is held only by interactive runs (sr200, sr206); 'unprotected' is df8's term for outside the guarantee. All conditions kept.
- replace tm3: 'The principal answers for their adequacy' restates va1 (a dep) and sr109; removed.
- replace ds4: Pointers to summary item rules (sr03) and contents (sr81, sr109) merged into one reference; detail already in those rows.
- replace ds9: 'Release demands per run are counted' restates tm6's bound on every demand; removed.
- replace ds3: Hand-over sentence tightened; meaning unchanged.
- replace ds2: Spec ids inside scaling fields removed (sr61, sr42, sr60 remain in spec_rows); text unchanged (owner decisions D1, D17, D18).
- moved sr212 Delegate and judge input is not bounded by isolation (from df9): Isolation does not bound what a software delegate or a judge reads: agent text reaching a delegate is bounded only by its recorded bounds (va2), and a judge's input is bounded per sr135, its confirmation measured.

Only high defects are repaired (stop rule M1); medium defects feed `backlog.md`.
