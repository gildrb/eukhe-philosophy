# Round 2 (attack on v1): repairs

Every objection, its ruling and the v2 statements that carry its repair (from the `src` field). The attackers in this round did not see derivations or scaling (a defect of the view, fixed for round 3).

|objection|role|ruling|severity|attacks|repaired in v2|
|---|---|---|---|---|---|
|SRC001|sources|FAILS|low|th14, de03, th05|none (failed)|
|SRC002|sources|FAILS|low|th03, de01|ax04|
|SRC003|sources|FAILS|low|def10, de03, th04|none (failed)|
|SRC004|sources|PARTLY|low|th01, pr12|def02|
|SRC005|sources|FAILS|low|ax02, th17, de03|none (failed)|
|SRC006|sources|FAILS|low|th09, de10|th09|
|SRC007|sources|PARTLY|medium|def14, de15|def14|
|SRC008|sources|FAILS|low|th16, th05|none (failed)|
|LOG009|logician|LANDS|high|def03, def02, th07, de12, th08, de08, ax04|def03|
|LOG010|logician|PARTLY|medium|ax02, def07, def05, de03, pr10, th05|ax02|
|LOG011|logician|LANDS|high|def09, th05, def10, ax03, th04|def09|
|LOG012|logician|LANDS|high|th12, pr03, pr02, pr06, pr10, th06|th12|
|LOG013|logician|LANDS|high|th01, th02, th05, th07, th09, th10, th11, de15|ax06|
|LOG014|logician|PARTLY|medium|th03, def15, th15, de01, ax04, th08|th03|
|LOG015|logician|LANDS|high|th06, de04, th08, de09, ax01, pr02|def10, th06|
|LOG016|logician|PARTLY|medium|pr05, pr02, pr03, pr11, pr07, pr08|pr05|
|AGI017|agi_optimist|PARTLY|medium|th12, ax05, pr03|th12|
|AGI018|agi_optimist|PARTLY|medium|ax02, def07, th05, de03, th11, pr10|ax02|
|AGI019|agi_optimist|LANDS|high|th08, de08, def03, th07, th06|th08|
|AGI020|agi_optimist|LANDS|medium|pr04, th01, def09, ax03, th05|ax06|
|AGI021|agi_optimist|LANDS|medium|de18, ax04, pr06, pr03|de18|
|AGI022|agi_optimist|PARTLY|medium|th03, pr02, de02, de01|pr02b, th03|
|AGI023|agi_optimist|LANDS|high|pr03, def13, de05, def10|pr03b|
|AGI024|agi_optimist|PARTLY|medium|th09, de01, ax04, th01|de24|
|AGI025|agi_pessimist|PARTLY|high|def02, def03, th07, th08, th09, de12, th11|def03, de20|
|AGI026|agi_pessimist|PARTLY|high|th05, de03, def05, def09, de05, def10|th05|
|AGI027|agi_pessimist|PARTLY|medium|th03, de01, def06, def15, ax04|th03|
|AGI028|agi_pessimist|LANDS|high|ax02, def07, th11, th17|ax02|
|AGI029|agi_pessimist|LANDS|high|th14, def16, de15, pr11|th14|
|AGI030|agi_pessimist|PARTLY|medium|th01, def08, def14|ax06|
|AGI031|agi_pessimist|PARTLY|medium|de18, de17, pc03, ax04, pr03|th18|
|AGI032|agi_pessimist|PARTLY|medium|th12, pr03, pr04|th12|
|ECO033|economist|PARTLY|medium|th03, th08, de01, def14, def03|th03|
|ECO034|economist|PARTLY|medium|ax02, def07, th11, th17, pr10, de03|ax02|
|ECO035|economist|PARTLY|medium|ax04, de18, de17|ax04|
|ECO036|economist|LANDS|medium|de02, def06, pr09, de01|def06|
|ECO037|economist|LANDS|medium|de01, de03, de05, def10, ax04|de22|
|ECO038|economist|PARTLY|medium|pc03, def10, th14, def16, th04|th18|
|ECO039|economist|PARTLY|medium|th17, ax01, def01, def14, def07|th17|
|ECO040|economist|PARTLY|medium|th06, th12, pr10, de04, th08|th06|
|OPE041|operator|PARTLY|medium|de02, def06, de01, th03|def06|
|OPE042|operator|LANDS|high|th11, th07, th10, de13|th11|
|OPE043|operator|LANDS|medium|def06, pr09, th03, de01, de13|def06|
|OPE044|operator|PARTLY|medium|def15, th08, th06, de09, de08|def15|
|OPE045|operator|PARTLY|medium|de03, de01, ax04, def10, def05|def06, de22|
|OPE046|operator|LANDS|high|th10, th09, def14, de11|th10|
|OPE047|operator|PARTLY|medium|th07, de07, def15|th07|
|OPE048|operator|PARTLY|medium|pr08, th10, de09, def10, th06, de13|de23|
|ENG049|engineer|PARTLY|high|def02, def03, def04, th08, th09, de08, de12|def03, de20|
|ENG050|engineer|PARTLY|high|th05, de03, def05, def10|th05|
|ENG051|engineer|PARTLY|medium|ax04, de01, th03, th15, def15|ax04|
|ENG052|engineer|LANDS|high|def09, th05, th04, ax02, th11, de03|def09|
|ENG053|engineer|PARTLY|high|th09, de10, de04, de19|th09|
|ENG054|engineer|PARTLY|medium|th07, de07|th07|
|ENG055|engineer|PARTLY|medium|th10, de11|th10|
|ENG056|engineer|PARTLY|medium|th14, def16, def17, de15|th14|
|HIS057|historian|PARTLY|high|def03, def04, th07, th08, de08, de12, ax04|def03, th08, de20|
|HIS058|historian|LANDS|high|th09, th01, def14, de10, th16|de21|
|HIS059|historian|LANDS|high|ax02, def07, th11, th07, de03, pr10, def01|ax02|
|HIS060|historian|LANDS|high|th12, pr03, th04|th12|
|HIS061|historian|LANDS|high|th14, def16, def17, pr11|th14|
|HIS062|historian|PARTLY|medium|ax04, de01, de02, def06, def14, def15|ax04|
|HIS063|historian|LANDS|high|def09, th05, def05, def10, de03|def09|
|HIS064|historian|LANDS|medium|pr12, th13, def12, ax05, pc01|pr12|
|SKE065|skeptic|PARTLY|medium|th12, pr03|th12|
|SKE066|skeptic|PARTLY|medium|th06, pr05, pr01|th06|
|SKE067|skeptic|PARTLY|medium|pr12, th13, ax05|pr12|
|SKE068|skeptic|PARTLY|medium|pr11, th14, def17, def05|pr11b|
|SKE069|skeptic|PARTLY|medium|pr01, th10, th11, ax05|th10, th12|
|SKE070|skeptic|PARTLY|medium|pr02, pr09, pr10, th03|pr02b|
|SKE071|skeptic|PARTLY|medium|ax05, pc02, pc01, pc04|def18|
|SKE072|skeptic|LANDS|medium|de18, ax04|de18|
|MAT073|mathematician|LANDS|high|def02, def03, def04, th07, th08, pr07, de08|def03|
|MAT074|mathematician|LANDS|high|ax02, def07, th05, th11, th07, de03, de06|ax02|
|MAT075|mathematician|PARTLY|medium|th12|th12|
|MAT076|mathematician|LANDS|high|th01, th02, th09, th10, th16, def08|ax06|
|MAT077|mathematician|LANDS|high|th06, de04, th08, th09, ax01, pr02|def10, th06|
|MAT078|mathematician|PARTLY|medium|ax04, de01, th03, th08, def15, de07|ax04|
|MAT079|mathematician|LANDS|high|th14, def16, def17, pr11|th14|
|MAT080|mathematician|LANDS|high|def10, def05, th17, de03, de05, th05|def10|
|SCA081|scaling|PARTLY|medium|th12, pr03, pr10, th02|th12|
|SCA082|scaling|PARTLY|high|def03, th02, th07, de06, ax05|pr13, de20|
|SCA083|scaling|PARTLY|medium|th03, th08, de01, def06, th11|th03|
|SCA084|scaling|LANDS|high|th06, th08, de04, th15, def10|def10, th06|
|SCA085|scaling|PARTLY|medium|th05, de03, de05, def10, pc03, de17|th05|
|SCA086|scaling|PARTLY|medium|de17, de18, de02, pc03, ax05|de18|
|SCA087|scaling|PARTLY|medium|ax05, de16, de19, th10, th09|ax05|
|SCA088|scaling|PARTLY|medium|th14, def16, def14, de15, pr11|th14|
