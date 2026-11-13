# proposed/PHILOSOPHY.md: traceability to ledger v16

Size: 10132 bytes (v9 text: 8175). Conditions cut from the text stay in the ledger under the ids beside each passage; design detail is in `spec-rows.md`.

|passage|ledger|
|---|---|
|Terms: principal, agent, run, effect, core, consequence|df1, df2|
|Terms: contract, check|df3, df4|
|Terms: limit, grant|df5|
|Terms: isolation, confinement in force|df9|
|Terms: guarantee, measured property|df7, va5|
|Terms: label|df8|
|Values 1-6|va1-va6|
|Value 7 (read plus send)|va4(1)|
|Value 8 (unset terms, shipped grants, no provider)|va8, ds2, df5; sr51, sr120; decisions D1, D1a|
|Assumptions 1-8|pm1, pm2 with pm16, pm3, pm5, pm6, pm7 with pm8 and pm9, pm12, pm18|
|Scope|tm1, df6, df7|
|Limits|tm2, ds1, ds2; sr44, sr46, sr56|
|Sound report|tm3, df8|
|Checks|tm4, ds3|
|Liveness (narrowed: carved shares only; at most once, unknown delivery reported)|tm5, tm10; sr34, sr35|
|Attention (safe default: refuse and continue, or wait if the contract asks)|tm6, ds7; decisions D2|
|Authority|tm7, ds6|
|Irreversible effects|tm8, ds8; sr51|
|Record and once|tm9, tm10, ds5|
|Trees, data and core|tm11, ds9, ds11, ds12, px2|
|The bet|tm12, pm13, bet, ds13|

Left out of the text: delegates and their bounds (df1, va2), the price table and accounts (df5), witnessed versus relayed facts (df8), loss of isolation (va3), scaling labels (df13), check closure and good laws (df10), the clock (df6, sr33).
