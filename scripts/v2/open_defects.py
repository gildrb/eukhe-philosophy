# Is each distinct high defect of rounds 18-21 (finer grouping) answered by the final ledger?
# Two fresh blind calls per defect see the final ledger view, the spec index and the defect with its member objections;
# each rules REPAIRED / PARTLY / OPEN and names the fix still needed or the owner decision it needs. Disagreement -> the
# less favourable ruling (OPEN > PARTLY > REPAIRED).
OD_SCHEMA = {"type": "object", "properties": {"ruling": {"type": "string", "enum": ["REPAIRED", "PARTLY", "OPEN"]},
    "reason": {"type": "string"}, "quote": {"type": "string"}, "objection_one_line": {"type": "string"},
    "fix_needed": {"type": "string"}, "owner_decision": {"type": "string"}},
    "required": ["ruling", "reason", "quote", "objection_one_line", "fix_needed", "owner_decision"]}


def od_prompt(Lf, SRf, dfc, objs):
    mem = '\n'.join(f" [{m}] {objs[m]['objection'][:900]}\n  Counterexample: {objs[m]['counterexample'][:500]}" for m in dfc['members'][:6])
    return SUB + f"""{CONTEXT}

A defect was found by reviewers in an EARLIER version of the ledger below and the ledger was repaired since. Decide whether the CURRENT ledger (statements and the spec index, which includes spec rows moved out of the ledger) still has this defect.
- REPAIRED: the current text no longer has it; quote the text that answers it.
- PARTLY: narrowed but a real part remains; say which.
- OPEN: it still holds as stated.
Judge on the merits; do not defer to the objection. Then give: objection_one_line (the defect as one plain sentence, at most 30 words), fix_needed (the narrowest change to the ledger that would remove what remains; empty if REPAIRED), owner_decision (the owner's choice it needs if the fix depends on a value only the owner can set, else empty). Settled by the owner, never to be undone by a fix:
{SETTLED18}

CURRENT LEDGER:
{view(Lf)}

SPEC INDEX:
{spec9(SRf)}

DEFECT in {', '.join(dfc['statements'])}: {dfc['failure']}
Member objections:
{mem}"""


ORDER = {'OPEN': 2, 'PARTLY': 1, 'REPAIRED': 0}


def open_defects(Lf, SRf, rounds):
    """rounds: list of (rn, defects-of-finer-grouping, objs). Returns a list of records."""
def _get(h, p, tries=3):
    for i in range(tries):
        try:
            return h.wait()
        except Exception:
            h = call(p, OD_SCHEMA)
    return h.wait()


def open_defects(Lf, SRf, rounds):
    """rounds: list of (rn, defects-of-finer-grouping, objs). Returns a list of records."""
    hs = {}
    for rn, fine, objs in rounds:
        for x in fine:
            if x['severity'] == 'high':
                p = od_prompt(Lf, SRf, x, objs)
                hs[(rn, x['id'])] = (x, p, [call(p, OD_SCHEMA), call(p, OD_SCHEMA)])
    out = []
    for (rn, kid), (x, p, hh) in hs.items():
        rs = [_get(h, p) for h in hh]
        worst = max(rs, key=lambda r: ORDER[r['ruling']])
        out.append({'round': rn, 'id': kid, 'statements': x['statements'], 'failure': x['failure'], 'members': x['members'],
                    'rulings': [r['ruling'] for r in rs], 'ruling': worst['ruling'], 'objection': worst['objection_one_line'],
                    'fix': worst['fix_needed'], 'owner_decision': worst['owner_decision'], 'reason': worst['reason'], 'quote': worst['quote']})
    return out
