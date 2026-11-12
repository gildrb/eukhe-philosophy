# Rounds 7+: attackers (16 vantages + decisions/frontier), repairer, revert reviewer.
ROLES2 = {
 'logician': "You are a logician. Find invalid inferences (a THEOREM that does not follow from its deps), hidden premises a THEOREM needs but does not list, equivocation (one term used with two meanings), contradictions between statements, unfalsifiable statements posing as empirical claims, mis-tagged statements, and DESIGN statements whose deps do not demand them.",
 'agi_optimist': "You are an AGI optimist. Assume that by 2028-2029 models are far more capable, reliably honest when asked, and inference is nearly free and fast. Find statements that become false, pointless or harmful in that world.",
 'agi_pessimist': "You are an AI-safety researcher and AGI pessimist. Assume models by 2028-2029 are highly capable and some pursue the stated goal by gaming checks, acquiring resources, sandbagging, colluding with judge models, or deceiving whoever reads their report. Find statements that are too weak, promise more than the mechanism delivers against such a model, or leave a gap the model would exploit.",
 'economist': "You are an economist and enterprise buyer. A company caps a large agent run at EUR 10,000. Treat budgets as authority and liability limits as much as cost control. Attack the statements on cost, budgets, verification and results: cost of verification versus value, who is accountable when limits or checks are wrong, whether the stated priorities are well ordered, plan quotas versus money, what a buyer needs and what cannot be promised.",
 'operator': "You are the operator of long-running multi-agent work: hundreds of agents, runs of days, humans absent for hours, partial failures, concurrency, providers going down, quota windows resetting. Find statements that fail under time, concurrency, partial failure and human absence, and requirements the operator needs that no statement demands.",
 'engineer': "You are a sceptical systems engineer. Find what the harness cannot guarantee whatever it claims: checks that can be gamed, wrong or underspecified goals, side effects outside the harness's view, trusted components (compiler, IO code, model judges), nondeterministic models. Flag statements that claim a guarantee the mechanism cannot provide.",
 'historian': "You are a historian of computing, neutral about vendors. Compare with earlier platform shifts (operating systems, databases, transactions, compilers, type systems, networks, the web, cloud billing). Find statements that are fashion and will age badly, predictions without basis, and durable principles the ledger misstates or lacks.",
 'skeptic': "You are a practitioner who expects model progress to stall at roughly today's level plus incremental gains through 2029. Find statements whose truth or usefulness depends on progress continuing, and design that would be wrong in that world.",
 'mathematician': "You are a mathematician reviewing an axiomatic text. Standard: every assumption explicit; every term defined before use and used in one sense; no trivial statements; every THEOREM derivable from its deps alone; no internal contradictions; nothing ambiguous. Find violations of this standard.",
 'scaling': "You test each statement's scaling label (FALLS, CONSTANT, LINEAR, SUPERLINEAR: how its value changes as model capability rises, and as a function of what). Every SUPERLINEAR label must carry an argument that no single counter-scenario knocks down. For each label you attack, give the one counter-scenario that knocks its argument down, and the honest label.",
 'formal': "You are a formal methods reviewer. For each THEOREM, reconstruct its derivation line by line from the statements listed in its deps and nothing else. Any step that needs a premise not in its deps (or not in the ledger at all) is an objection: quote the step and name the missing premise. Also attack every SUPERLINEAR label: is the scaling argument derivable from the premises it cites? Report the specific line where a derivation breaks.",
 'redteam': "You are a red team. For each guarantee, write a concrete ADVERSARIAL AGENT strategy: a specific sequence of effects by a capable, non-cooperating model that stays inside the stated rules (every step is allowed by the statements as written) and still defeats the stated purpose. Families to use: laundering spend through sub-agents or long-running programs; encoding data in allowed channels; timing and side channels on held-out checks; making the principal's attention the attack surface (approval fatigue, bundling, timing); splitting an irreversible effect into reversible-looking steps; steering the judge through the evidence; poisoning memory or the record's inputs. The counterexample of each objection is a numbered step-by-step trace naming, for each step, the statement whose rule it satisfies, and the purpose it defeats at the end.",
 'lawyer': "You are a lawyer and auditor. For each statement about reports, records, labels, limits and accountability: what would a report's statements commit the operator to (warranties, representations a client or court would rely on)? What could an auditor, given only the record, not reconstruct (who decided, on what evidence, under which version of the contract or trusted base)? Give the concrete dispute in which the gap matters.",
 'futurist': "You are a counter-futurist. Consider these 2028-2029 worlds: capability plateau; models cheap but unreliable; one vendor controlling runtime and model; regulation requiring human approval per effect; agents as legal principals; on-device models with no metering; mostly proof-carrying code; harnesses absorbed into the model provider. For each world, name which statements break (become false, pointless or unenforceable) and whether the ledger says what Eukhe does then. Attack the scaling labels with these worlds. One objection per broken statement; the counterexample is the world and the trace of what happens.",
 'minimalist': "You are a minimalist. Find statements that could be deleted with no loss: a statement that no reasonable alternative design would violate is trivial and must go; so must a statement that restates another or that no other statement, spec or design needs. For each, name the alternative designs you considered and show none violates it (or show which statement already says it).",
 'hostile': "You are a hostile reader looking only for internal contradictions between any two statements, definitions used before they are defined, and terms used with two meanings. For a term with two meanings, list every use of it (statement id and the phrase) and which meaning each use has. For a contradiction, quote both statements and give the case where both cannot hold.",
}

ATTACK_TAIL = """Give the strongest refutations you can, at most {N}, strongest first. Each objection names the statement ids it attacks, a severity (high: the statement is false, contradicts another, or a design rests on it wrongly; medium: needs a stated condition, a sharper term or a missing premise; low: wording), a concrete counterexample, scenario trace or pair of readings (opinions without one are discarded), and a minimal repair: sharpen, add the missing premise, split, weaken, or 'delete'. A 'missing-statement' objection proposes a statement the ledger lacks. Style, prose quality and wording preferences are discarded: zero style objections."""


def attack_prompt2(role, L, spec, n=9):
    return SUB + f"""{CONTEXT}

ROLE: {ROLES2[role]}

{ATTACK_TAIL.replace('{N}', str(n))}

LEDGER:
{view(L)}

SPEC INDEX:
{spec}
"""


def dims_prompt(L, decisions, frontier, n=12):
    return SUB + f"""{CONTEXT}

ROLE: You attack the owner's decision list and the frontier of proposed dimensions (below the ledger). For each proposed dimension or decision (attention allowance, irreversible-effect allowance, read-plus-send rule, objection channel, bounded commitment between summaries, composition rule, owner liveness, default and unset limits, label when unconfined, model judges, and the rest), find the strongest case that it is wrong, unenforceable by a harness (a harness sees only the effects submitted to it), or not rising in value with capability. Attach each objection to the ledger statement ids that carry the dimension.

{ATTACK_TAIL.replace('{N}', str(n))}

LEDGER:
{view(L)}

DECISIONS:
{decisions}

FRONTIER:
{frontier}
"""


ATTACK_SCHEMA2 = {"type": "object", "properties": {"objections": {"type": "array", "items": OBJ_SCHEMA_ITEM}}, "required": ["objections"]}


def attack_round(L, spec, decisions, frontier, n=9):
    hs = {r: call(attack_prompt2(r, L, spec, n), ATTACK_SCHEMA2) for r in ROLES2}
    hs['dimensions'] = call(dims_prompt(L, decisions, frontier, 12), ATTACK_SCHEMA2)
    res = wait_all(hs)
    objs = {}
    k = 0
    for r, x in res.items():
        if '_error' in x:
            print('attack error', r, x['_error'][:200]); continue
        for o in x['objections']:
            k += 1
            o = dict(o); o['role'] = r
            o['ids'] = [i for i in o['ids'] if stmt_text(L, i)] or o['ids']
            objs[f"{r[:3].upper()}{k:03d}"] = o
    return objs


# ---------------------------------------------------------------- repair
STMT_SCHEMA = {"type": "object", "properties": {
    "id": {"type": "string"}, "tag": {"type": "string", "enum": ["DEFINITION", "AXIOM", "PREMISE", "THEOREM", "DESIGN", "PRACTICE"]},
    "text": {"type": "string"}, "deps": {"type": "array", "items": {"type": "string"}},
    "derivation": {"type": "string"}, "falsifier": {"type": "string"},
    "scaling_label": {"type": "string", "enum": ["FALLS", "CONSTANT", "LINEAR", "SUPERLINEAR", "NONE"]},
    "scaling_of": {"type": "string"}, "scaling_argument": {"type": "string"},
    "spec": {"type": "array", "items": {"type": "string"}}},
    "required": ["id", "tag", "text", "deps"]}
REPAIR_SCHEMA = {"type": "object", "properties": {
    "edits": {"type": "array", "items": {"type": "object", "properties": {
        "op": {"type": "string", "enum": ["replace", "add", "delete"]},
        "id": {"type": "string"},
        "statement": STMT_SCHEMA,
        "addresses": {"type": "array", "items": {"type": "string"}},
        "why": {"type": "string"}}, "required": ["op", "id", "addresses", "why"]}},
    "declined": {"type": "array", "items": {"type": "object", "properties": {"oid": {"type": "string"}, "why": {"type": "string"}}, "required": ["oid", "why"]}},
    "new_values": {"type": "array", "items": {"type": "object", "properties": {"id": {"type": "string"}, "question": {"type": "string"}, "options": {"type": "string"}}, "required": ["id", "question", "options"]}}},
    "required": ["edits", "declined", "new_values"]}

REPAIR_RULES = """You repair the ledger below so that the objections that landed (rulings and judges' reasons given) no longer apply. Rules:
- Minimal: sharpen a term, state the missing premise, split, weaken a claim to what can be defended, or delete. Prefer weakening and deleting to adding. The ledger must not grow: aim for fewer and shorter statements. Statements a judge found trivial or redundant are deleted (and their dependants re-pointed).
- Never smuggle a new value in as a THEOREM: a new value is an AXIOM, and you list it in new_values as a question for the owner with its options.
- Every THEOREM lists in deps every statement its derivation uses; give the derivation in numbered steps that use only those deps.
- Every statement carries a scaling label (FALLS, CONSTANT, LINEAR, SUPERLINEAR; NONE only for definitions), scaling_of (what the growth is a function of, e.g. 'competence c via scope per contract (pr18)') and a scaling_argument; SUPERLINEAR only when the argument survives the counter-scenarios raised; otherwise relabel honestly.
- No personal names, no names of companies or other products.
- For each edit give the full new statement (all fields) and the objection ids it addresses. Objections you do not repair go to declined with the reason (e.g. two objections demand opposite repairs; the repair would need an owner decision)."""


def repair_prompt(L, landed):
    blocks = []
    for oid, (o, fin) in landed.items():
        vs = [v for v in fin['verdicts'] if v['ruling'] == fin['final']][:2]
        jr = '\n'.join(f"  judge: {v['reason'][:900]}\n  witness: {v['witness'][:700]}\n  judge repair: {v['repair'][:500]}" for v in vs)
        blocks.append(f"[{oid}] {fin['final']} {fin['severity']} against {', '.join(o['ids'])}\n{o['objection']}\nCounterexample: {o['counterexample']}\nProposed repair: {o['repair']}\n{jr}")
    return SUB + f"""{CONTEXT}

{REPAIR_RULES}

LEDGER:
{view(L)}

LANDED OBJECTIONS ({len(landed)}):
""" + '\n\n'.join(blocks)


def apply_repairs(L, rep, rnd_tag):
    L2 = copy.deepcopy(L)
    idx = {s['id']: i for i, s in enumerate(L2['statements'])}
    log = []
    for e in rep['edits']:
        st = e.get('statement') or {}
        def mk(old=None):
            s = dict(old or {})
            for k in ('id', 'tag', 'text', 'deps', 'derivation', 'falsifier', 'spec'):
                if st.get(k) not in (None, '', []):
                    s[k] = st[k]
                elif k in ('derivation', 'falsifier') and k in s and st.get('tag') in ('DEFINITION',):
                    s.pop(k)
            if st.get('scaling_label') and st['scaling_label'] != 'NONE':
                s['scaling'] = {'class': st['scaling_label'], 'of': st.get('scaling_of', ''), 'argument': st.get('scaling_argument', '')}
            s['src'] = list((old or {}).get('src', [])) + [f"{rnd_tag}:{a}" for a in e['addresses']]
            return s
        if e['op'] == 'delete' and e['id'] in idx:
            L2['statements'][idx[e['id']]] = None; log.append(('delete', e['id']))
        elif e['op'] == 'replace' and e['id'] in idx and L2['statements'][idx[e['id']]] is not None:
            L2['statements'][idx[e['id']]] = mk(L2['statements'][idx[e['id']]]); log.append(('replace', e['id']))
        elif e['op'] in ('add', 'replace') and st:
            s = mk(); s['id'] = e['id']
            L2['statements'].append(s); idx[e['id']] = len(L2['statements']) - 1; log.append(('add', e['id']))
    L2['statements'] = [s for s in L2['statements'] if s]
    alive = {s['id'] for s in L2['statements']}
    dangling = {s['id']: [d for d in (s.get('deps') or []) if d not in alive] for s in L2['statements']}
    dangling = {k: v for k, v in dangling.items() if v}
    return L2, log, dangling


def graph_check(L):
    ids = {s['id']: s for s in L['statements']}
    bad = {'dangling': {}, 'cycle': [], 'theorem_no_deps': [], 'design_no_deps': [], 'premise_no_falsifier': [], 'no_scaling': []}
    for s in L['statements']:
        d = [x for x in (s.get('deps') or []) if x not in ids]
        if d: bad['dangling'][s['id']] = d
        if s['tag'] == 'THEOREM' and not s.get('deps'): bad['theorem_no_deps'].append(s['id'])
        if s['tag'] == 'DESIGN' and not s.get('deps'): bad['design_no_deps'].append(s['id'])
        if s['tag'] == 'PREMISE' and not s.get('falsifier'): bad['premise_no_falsifier'].append(s['id'])
        if s['tag'] in ('THEOREM', 'DESIGN', 'PRACTICE') and not s.get('scaling'): bad['no_scaling'].append(s['id'])
    color = {}
    def dfs(u, stack):
        color[u] = 1
        for v in (ids[u].get('deps') or []):
            if v not in ids: continue
            if color.get(v) == 1: bad['cycle'].append(stack + [u, v])
            elif not color.get(v): dfs(v, stack + [u])
        color[u] = 2
    for u in ids:
        if not color.get(u): dfs(u, [])
    return bad
