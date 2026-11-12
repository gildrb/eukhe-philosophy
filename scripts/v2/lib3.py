# A3: which earlier repairs were unnecessary (their objection now FAILS under protocol v2).
def repairs_map(r):
    m = {}
    for line in open(os.path.join(R, ROUND_DIRS[r], 'repairs.md')):
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) >= 6 and re.match(r'^[A-Z]{3}\d+|^[A-Z]+\d+', c[0]) and c[0] != 'objection':
            m[c[0]] = [x.strip() for x in c[5].split(',') if x.strip() and x.strip() != '-']
    return m


REVERT_SCHEMA = {"type": "object", "properties": {
    "items": {"type": "array", "items": {"type": "object", "properties": {
        "oid": {"type": "string"}, "introduced": {"type": "string"},
        "survives_in_current": {"type": "boolean"},
        "verdict": {"type": "string", "enum": ["REVERT", "KEEP_INDEPENDENT", "ALREADY_GONE", "SUPERSEDED"]},
        "why": {"type": "string"}}, "required": ["oid", "introduced", "survives_in_current", "verdict", "why"]}},
    "new_text": {"type": "string", "description": "full replacement text of the CURRENT statement with only the REVERT content removed; empty if nothing is reverted"}},
    "required": ["items", "new_text"]}


def revert_prompt(sid, cur, entries):
    blocks = []
    for e in entries:
        blocks.append(f"""[{e['oid']}] (round {e['round']}) objection against {', '.join(e['obj']['ids'])}:
{e['obj']['objection']}
Counterexample: {e['obj']['counterexample']}
Re-judged under a stricter protocol: FAILS. Judges' reasons: {' / '.join(v['reason'][:600] for v in e['fails_verdicts'][:2])}
Statement {sid} before the repair (ledger v{e['round'] - 1}): {e['before']}
Statement {sid} after the repair (ledger v{e['round']}): {e['after']}""")
    return SUB + f"""{CONTEXT}

Earlier repairs to one ledger statement were made in answer to objections that a stricter, calibrated re-judging now rules FAILS (the objection was wrong). For each objection: identify what its repair introduced (compare before and after; other repairs of the same round may have changed the statement too, so attribute only what answers this objection), whether that content survives in the CURRENT text, and rule:
- REVERT: the content exists only to answer the failed objection and does not independently improve the statement (it adds length, a condition nobody needs, or a weaker claim than the statement can carry);
- KEEP_INDEPENDENT: the content improves the statement on its own merits (say which: removes an ambiguity, states a real condition, fixes a real error the objection did not name);
- ALREADY_GONE: it no longer survives; SUPERSEDED: later repairs rewrote it for other reasons.
Then give new_text: the CURRENT statement's text with only the REVERT content removed and nothing else changed (empty string when nothing is reverted).

CURRENT STATEMENT {sid}: {cur}

""" + '\n\n'.join(blocks)
