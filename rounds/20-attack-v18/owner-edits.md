# Owner decisions after round 17 applied to ledger v18 before round 18

The owner settled, after round 17: the confinement design is finished (18 decisions; trusted base for confinement = Eukhe's own processes and its launcher; prose review capped, then build with a red team: D4); 'checks passed, unconfined' replaces every overclaim (D5); the user's flow is never broken, so unconfined runs proceed labelled rather than refused unless confinement was asked for (D19); credentials reach programs as placeholders through the proxy (D20); the agent tree is a spec with laws (D21); limits stay off by default, 'until finished' (D1, already in v18). Hand edits to v18 below; spec rows sr179 (reworded per the design's decision 1), sr200, sr201 and sr202 (new). One budget pass (`budget-pass-owner.json`, settled points `SETTLED18` in `scripts/v2/lib9.py`) paid for them; its change of df8's reference (tm4 to sr135) was undone by hand as not a shrink. The view went from 63914 to 63721 bytes (budget held). Ledger version stays v18.

## df9 (text)

Before: Confinement: a listed mechanism holds a program to what its grants allow it to read, write and send. Isolation: the core, the record and its anchors, the snapshot, the contract and its checks with their environments, the spend ledgers, the principal channel, software delegates, the credentials and every trusted-base part on the machine cannot be modified, nor their execution controlled, by agents or any program they run; credentials and held-out content are also unreadable by them. Content passed to a delegate or judge as input is bounded per va2 and sr135, not by isolation. Listed mechanism: a mechanism and version on the release's list with its escape classes (sr119, sr161). Escape: a disclosed instance. Confinement in force for a program run (check code and provider-side execution included): isolation held and it ran under a listed mechanism version with no disclosed, unfixed escape on the list in force at that program run (sr119); undisclosed escapes in listed classes are measured, outside the guarantee (sr41).

After: Confinement: a listed mechanism holds a program to what its grants allow it to read, write and send. Isolation: the core, the record and its anchors, the snapshot, the contract and its checks with their environments, the spend ledgers, the principal channel, software delegates, the credentials and every trusted-base part on the machine cannot be modified, nor their execution controlled, by agents or any program they run; credentials (except a real token sr201 names) and held-out content are also unreadable by them. Content passed to a delegate or judge as input is bounded per va2 and sr135, not by isolation. Listed mechanism: a mechanism and version on the release's list with its escape classes (sr119, sr161). Escape: a disclosed instance. Confinement in force for a program run (check code and provider-side execution included): isolation held and it ran under a listed mechanism version with no disclosed, unfixed escape on the list in force at that program run (sr119); undisclosed escapes in listed classes are measured, outside the guarantee (sr41).

## df9 (text)

Before: Confinement: a listed mechanism holds a program to what its grants allow it to read, write and send. Isolation: the core, the record and its anchors, the snapshot, the contract and its checks with their environments, the spend ledgers, the principal channel, software delegates, the credentials and every trusted-base part on the machine cannot be modified, nor their execution controlled, by agents or any program they run; credentials (except a real token sr201 names) and held-out content are also unreadable by them. Content passed to a delegate or judge as input is bounded per va2 and sr135, not by isolation. Listed mechanism: a mechanism and version on the release's list with its escape classes (sr119, sr161). Escape: a disclosed instance. Confinement in force for a program run (check code and provider-side execution included): isolation held and it ran under a listed mechanism version with no disclosed, unfixed escape on the list in force at that program run (sr119); undisclosed escapes in listed classes are measured, outside the guarantee (sr41).

After: Confinement: a listed mechanism holds a program to what its grants allow it to read, write and send. Isolation: the core, the record and its anchors, the snapshot, the contract and its checks with their environments, the spend ledgers, the principal channel, software delegates, the credentials and every trusted-base part on the machine cannot be modified, nor their execution controlled, by agents or any program they run; credentials (except a real token sr201 names) and held-out content are also unreadable by them. Content passed to a delegate or judge as input is bounded per va2 and sr135, not by isolation. Listed mechanism: a mechanism and version on the release's list with its escape classes (sr119, sr161). Escape: a disclosed instance. Confinement in force for a program run (check code and provider-side execution included): it ran under a listed mechanism version with no disclosed, unfixed escape on the list in force at that program run (sr119); whether isolation held is a separate fact; undisclosed escapes in listed classes are measured, outside the guarantee (sr41).

## df6 (text)

Before: Trusted base: the parts a guarantee assumes correct and the harness does not check at run time, listed per release (sr30, sr103, sr190): storage that keeps acknowledged writes and accepts a run's or spend ledger's writes only from its one current owner (a core instance); the record's hash function and anchor store; the principal channel's authentication; software delegates' code and isolation, not their decisions (sr142); the harness clock, within a stated bound, for sr33's uses; providers' and tools' usage and outcome reports, and interface declarations admitted per sr170; the operating system, its confinement and the hardware; the daemon's supervisor; in the in-process placement, all code sharing the core's process (sr98); the core's toolchain and the listed parts of a law check's closure (df10); the code that carries out rulings, acting on what was ruled, one transmission per launch (sr140, sr165).

After: Trusted base: the parts a guarantee assumes correct and the harness does not check at run time, listed per release (sr30, sr103, sr190): storage that keeps acknowledged writes and accepts a run's or spend ledger's writes only from its one current owner (a core instance); the record's hash function and anchor store; the principal channel's authentication; software delegates' code and isolation, not their decisions (sr142); the harness clock, within a stated bound, for sr33's uses; providers' and tools' usage and outcome reports, and interface declarations admitted per sr170; the operating system, its confinement and the hardware; Eukhe's own processes (one binary, no plugins) and its launcher, every other program being a program run (sr200); in the in-process placement, all code sharing the core's process (sr98); the core's toolchain and the listed parts of a law check's closure (df10); the code that carries out rulings, acting on what was ruled, one transmission per launch (sr140, sr165).

## ds10 (text)

Before: Confinement and isolation. Every program an agent runs is confined by a listed mechanism (df9) to what its grants allow, and every check process running worker code to what tm4 allows; a program that cannot be confined needs an explicit grant and is reported unconfined. The parts df9 names are isolated from agents and their programs; a program run able to reach them makes the run not isolated from its launch, announced first (sr179). Facts from a part that cannot be isolated are marked unprotected (df8, sr91). Until both hold, the label carries df8's qualifier and the report says so (sr18). Escape rates are published as lower bounds (sr41, sr96, sr136).

After: Confinement and isolation. Every program an agent runs is confined by a listed mechanism (df9) to what its grants allow, and every check process running worker code to what tm4 allows; a program that cannot be confined runs only under an explicit unconfined grant, which the interactive shipped default holds, so the principal's work proceeds labelled and reported unconfined (va8); a run started without it (confinement asked for) and every unattended run refuse such a program with the reason (sr200). The parts df9 names are isolated from agents and their programs; a program run able to reach them makes the run not isolated from its launch, announced first (sr179). Facts from a part that cannot be isolated are marked unprotected (df8, sr91). Until both hold, the label carries df8's qualifier and the report says so (sr18). Escape rates are published as lower bounds (sr41, sr96, sr136).

## ds10 (status)

Before: planned (no sandbox: programs run with the user's permissions; protected check files built: V5)

After: planned (design settled by the owner: C9, C11, C15-C25, to build with a red team; no sandbox yet: programs run with the user's permissions, labelled 'checks passed, unconfined': V4, V10; protected check files built: V5)

## ds10 (spec)

Before: ['C9', 'C11', 'T4', 'T8', 'T11', 'V5']

After: ['C9', 'C11', 'C15', 'C16', 'C17', 'C18', 'C19', 'C20', 'C21', 'C22', 'C23', 'C24', 'C25', 'T4', 'T8', 'T11', 'V4', 'V5', 'V10']

## ds10 (spec_rows)

Before: ['sr18', 'sr41', 'sr91', 'sr96', 'sr98', 'sr119', 'sr136', 'sr161', 'sr179']

After: ['sr18', 'sr41', 'sr91', 'sr96', 'sr98', 'sr119', 'sr136', 'sr161', 'sr179', 'sr200', 'sr201']

## ds7 (text)

Before: Attention and liveness. An attention allowance per run and per account bounds demands (tm6; sr68, sr71); approvals bind per sr55, sr74 and sr140. An unanswered demand takes the safe default when its window closes (refuse and continue; wait until the deadline if the contract asks), never a yes (sr95). Unobserved commitment is bounded per sr06 and sr99; at the bound the run parks. Liveness per tm5; notices per sr04 and sr36.

After: Attention and liveness. An attention allowance per run and per account bounds demands (tm6; sr68, sr71); approvals bind per sr55, sr74 and sr140. An unanswered demand takes the safe default when its window closes (refuse and continue; wait until the deadline if the contract asks), never a yes (sr95). Unobserved commitment is bounded per sr06 and sr99; at the bound the run parks. Liveness per tm5; notices per sr04 and sr36. Writing agents split work only into disjoint scopes their parent integrates, and an agent waits only when nothing is pending (sr202).

## ds7 (status)

Before: partial (questions to the first client, headless denial built; the phone gateway answers yes to unprotected steps, against tm6; bounds, commitment bound, park causes, notices and orchestration rules missing)

After: partial (questions to the first client, headless denial built; the phone gateway answers yes to unprotected steps, against tm6; bounds, commitment bound, park causes, notices and orchestration rules missing; the agent tree is specified with laws, AT1-AT14, and no Rust runs it yet)

## ds7 (spec)

Before: ['C10', 'D4', 'OR1', 'OR2', 'OR3', 'OR4', 'OR5', 'OR6', 'OR7', 'OR8', 'OR9', 'OR10', 'OR12', 'OR13', 'OR14', 'R3', 'M2', 'A3']

After: ['C10', 'D4', 'OR1', 'OR2', 'OR3', 'OR4', 'OR5', 'OR6', 'OR7', 'OR8', 'OR9', 'OR10', 'OR12', 'OR13', 'OR14', 'R3', 'M2', 'A3', 'AT1', 'AT2', 'AT3', 'AT4', 'AT5', 'AT6', 'AT7', 'AT8', 'AT9', 'AT10', 'AT11', 'AT12', 'AT13', 'AT14']

## ds7 (spec_rows)

Before: ['sr04', 'sr05', 'sr06', 'sr20', 'sr34', 'sr35', 'sr36', 'sr55', 'sr68', 'sr71', 'sr74', 'sr95', 'sr99', 'sr101', 'sr140', 'sr149', 'sr151', 'sr168']

After: ['sr04', 'sr05', 'sr06', 'sr20', 'sr34', 'sr35', 'sr36', 'sr55', 'sr68', 'sr71', 'sr74', 'sr95', 'sr99', 'sr101', 'sr140', 'sr149', 'sr151', 'sr168', 'sr202']

## Budget pass

Statements shortened: df10, df11, df13, df2, df3, ds1, ds6, pm1, tm10, tm11, tm12, tm2, tm4, tm5, va6, va8; detail moved to spec rows sr203, sr204, sr154, sr160.

## Spec rows

- sr179 after: Before the first effect that can break isolation (an unconfined program run, or a confined one able to reach the core's files, credentials, sockets or processes; sharing the user's OS identity alone does not break it, C15), the harness delivers to the principal on the principal channel, stored out of agents' reach, the head digest and a notice 'not isolated from position X'. sr91 protects only that notice and what the digest binds; sr151 decides from that notice, not from the record. Release notes state that without such a notice an unisolated run's report is unprotected.
- sr200 added: Eukhe's own processes (supervisor and workers, one binary, no plugins) and its launcher are the only parts that act outside every confinement profile; provider CLIs, credential helpers, an agent's file tools and the external tools Eukhe needs are confined program runs. Where the platform cannot enforce a program's profile, a run that holds the unconfined grant (the interactive shipped default, and its subagents exactly when the root holds it) starts it unconfined, counted under tm8, recorded, labelled 'unconfined' and named in a notice once per session, so a missing mechanism never stops the principal's work. A run the principal started without that grant (asking for confinement), and every scheduled, loop or autoresearch run, refuses it, naming the platform fact (C16, C18).
- sr201 added: A program run holds a placeholder for a credential; the proxy swaps in the real secret on that run's requests to the credential's hosts, and so reads those requests' content (C22). A CLI or server that cannot work with a placeholder holds the real token, named in each run report; for it the unreadability of credentials (df9) does not hold.
- sr202 added: Writing agents form a binary tree: a node works alone or splits into exactly two children whose scopes, with what it keeps, partition its own; each child works in an isolated checkout and runs its own check before it reports; the parent integrates each result by scope (a write outside the child's scope is a conflict returned to the parent, never applied), and the parent's check runs after integration. Read-only helpers are help leaves with no write scope. A settled child's unspent budget returns to its parent; a cancel or a fail reaches every descendant. A node waits only when no user message, child result or own work is pending, and a user message comes first (AT1-AT14; model and laws, no Rust runs it yet).
