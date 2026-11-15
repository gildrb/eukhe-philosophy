# Open defects

Every distinct high defect of rounds 18 to 22 that ledger v21 does not fully answer. Method: two fresh blind calls per high defect of rounds 18-20 (finer grouping) read ledger v21 with its spec index and rule REPAIRED, PARTLY or OPEN; the less favourable ruling stands (`rounds/open-defects.json`; prompt in `scripts/v2/open_defects.py`). Of 13 high defects in rounds 18-20, 12 are ruled repaired by both calls; round 21 had none.

|Round, defect|Statements|Objection|Fix needed|Owner decision|
|---|---|---|---|---|
|18 K6 (PARTLY)|df2, sr208|"Program run" had two meanings (agent- or check-started, or any non-Eukhe process), so harness-started programs such as provider CLIs escaped the counting rules under one reading; df2, df6 and df9 now use one meaning, but sr208 still says "a program run an agent starts".|In sr208, read "a program run (df2) whose grants reach outside the work scope", matching tm8 and df2.|none|

Hand decisions the owner should confirm (not defects, listed in `decisions.md`): D13, the commitment bound follows the limits (unlimited under the shipped default), applied by hand after round 18 against that round's repair.
