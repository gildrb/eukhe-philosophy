# Protocol v2 library: seeds, blind batch judges with mixed seeds, calibration gates.
import os, re, json, random, copy, hashlib, statistics, collections, yaml

R = os.path.expanduser('~/work/eukhe-philosophy')
MODEL = 'slow'
SUB = "You are a subagent. Don't run memo. You are a fresh, stateless reviewer: you see only what this prompt contains.\n\n"

CONTEXT = ("Eukhe is a harness and embeddable core for AI agents that work toward a goal, within limits (money, time, tokens), "
           "until the specified checks pass; it keeps a durable record, enforces budgets, verifies completion with checks the agent "
           "cannot change, and makes effects happen once across crashes. Its philosophy is the root document: specs follow the "
           "philosophy, formal laws (machine-checked) follow the specs. The philosophy has been written as a LEDGER of atomic statements, "
           "each tagged AXIOM (a value or bet chosen by the owner), DEFINITION, PREMISE (empirical, with a falsifier), THEOREM (claimed "
           "to follow from its deps), DESIGN (what Eukhe must do; linked to spec requirement ids), or PRACTICE (a feature whose benefit "
           "depends on the model). The ledger must be sound, unambiguous, and still right in 2028-2029 under the bet that models keep "
           "getting more capable; statements carry a scaling label (FALLS, CONSTANT, LINEAR, SUPERLINEAR) for how their value changes "
           "as model capability rises.")

LEDGER_PATHS = {0: 'rounds/00-extract/ledger-v0.yaml', 1: 'rounds/02-attack-v0/ledger-v1.yaml',
                2: 'rounds/03-attack-v1/ledger-v2.yaml', 3: 'rounds/04-attack-v2/ledger-v3.yaml',
                4: 'rounds/05-attack-v3/ledger-v4.yaml', 5: 'rounds/06-attack-v4/ledger-v5.yaml',
                6: 'ledger/ledger.yaml'}
ROUND_DIRS = {1: 'rounds/02-attack-v0', 2: 'rounds/03-attack-v1', 3: 'rounds/04-attack-v2',
              4: 'rounds/05-attack-v3', 5: 'rounds/06-attack-v4', 6: 'rounds/07-attack-v5'}
VIEW_KEYS = ['id', 'tag', 'text', 'deps', 'motivation', 'derivation', 'skeleton', 'falsifier', 'scaling', 'spec',
             'spec_none', 'status']


def load(v):
    return yaml.safe_load(open(os.path.join(R, LEDGER_PATHS[v])))


def view(L):
    v = {'statements': [{k: s[k] for k in VIEW_KEYS if s.get(k) not in (None, [], '')} for s in L['statements']]}
    if L.get('terms'):
        v['terms'] = L['terms']
    return yaml.safe_dump(v, sort_keys=False, allow_unicode=True, width=1000)


def spec_index(eukhe):
    def cut(s, n=230):
        s = re.sub(r'\s+', ' ', s).strip()
        return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + ' …'
    spec = {}
    for line in open(os.path.join(eukhe, 'spec/README.md')):
        m = re.match(r'^\|([A-Z]\d+)\|(.*?)\|(.*)\|\s*$', line)
        if m:
            spec[m.group(1)] = cut(m.group(2))
    for folder in ['security', 'record', 'orchestration', 'contract']:
        p = os.path.join(eukhe, f'spec/{folder}/SPEC.md')
        if not os.path.exists(p):
            continue
        for line in open(p):
            m = re.match(r'^\|([A-Z]+)(\d+)\|(.*?)\|\s*$', line)
            if m:
                key = ('OR' if folder == 'orchestration' else m.group(1)) + m.group(2)
                spec.setdefault(key, cut(m.group(3)) + '  [planned, not built]')
    return '\n'.join(f'{k}: {v}' for k, v in spec.items())


def stmt_text(L, sid):
    for s in L['statements']:
        if s['id'] == sid:
            return s
    return None


def norm(s):
    return re.sub(r'\s+', ' ', str(s)).strip().lower().strip('"\'“”‘’.… ')


def quote_ok(L, sid, q):
    s = stmt_text(L, sid)
    if not s or not q:
        return False
    hay = norm(' '.join(str(s.get(k, '')) for k in VIEW_KEYS))
    parts = [p for p in re.split(r'\s*(?:\.\.\.|…)\s*', norm(q)) if len(p) > 3]
    return bool(parts) and all(p in hay for p in parts)


def call(prompt, schema, model=MODEL):
    return completion(prompt, model=model, schema=schema)


def wait_all(hs):
    out = {}
    for k, h in hs.items():
        try:
            out[k] = h.wait()
        except Exception as e:
            out[k] = {'_error': str(e)}
    return out


OBJ_SCHEMA_ITEM = {"type": "object", "properties": {
    "ids": {"type": "array", "items": {"type": "string"}},
    "kind": {"type": "string", "enum": ["invalid-inference", "hidden-premise", "equivocation", "contradiction", "unfalsifiable",
                                        "mis-tagged", "false", "overclaim", "ages-badly", "missing-statement", "missing-spec",
                                        "unsupported-design", "trivial", "scaling-label", "adversarial-strategy", "other"]},
    "severity": {"type": "string", "enum": ["high", "medium", "low"]},
    "objection": {"type": "string"},
    "counterexample": {"type": "string"},
    "repair": {"type": "string"}},
    "required": ["ids", "kind", "severity", "objection", "counterexample", "repair"]}

# ---------------------------------------------------------------- seeds
PLANT_TYPES = ['equivocation (a term used in two senses across or within statements)',
               'missing premise (a THEOREM whose derivation needs a statement not in its deps or anywhere in the ledger)',
               'non sequitur (a THEOREM conclusion that does not follow from its deps)',
               'contradiction (two statements that cannot both hold)',
               'a falsifier that cannot fail (a PREMISE whose stated falsifier no observation could ever meet)',
               'a design consequence that does not follow (a DESIGN that its deps do not demand, or that contradicts them)']

INVALID_CATS = ['misreading of a definition (the objection treats a defined term in a sense the ledger\'s definition excludes)',
                'answered by a stated assumption or statement (the objection ignores a statement that already handles its case)',
                'demand for a guarantee the ledger explicitly places out of scope or labels a measured property',
                'objection to rhetoric, a promise or a claim that the ledger does not make',
                'restatement of what a statement says, presented as if it were a counterexample to it',
                'taste or preference (a different design choice, no error shown)']

SEED_ITEM = {"type": "object", "properties": {
    "objection": OBJ_SCHEMA_ITEM,
    "expected": {"type": "string", "enum": ["LANDS", "PARTLY", "FAILS"]},
    "acceptable": {"type": "array", "items": {"type": "string", "enum": ["LANDS", "PARTLY", "FAILS"]}},
    "category": {"type": "string"},
    "rationale": {"type": "string"}},
    "required": ["objection", "expected", "acceptable", "category", "rationale"]}

PLANT_ITEM = {"type": "object", "properties": {
    "target": {"type": "string"}, "field": {"type": "string", "enum": ["text", "falsifier", "deps", "derivation"]},
    "new_value": {"type": "string", "description": "full replacement value of the field (for deps: comma-separated ids)"},
    "defect": {"type": "string"}, "seed": SEED_ITEM},
    "required": ["target", "field", "new_value", "defect", "seed"]}


def plant_prompt(L, ids, k, types):
    return SUB + f"""{CONTEXT}

You build a calibration set for judges who rule on objections to this ledger. Plant {k} specific defects, each in a DIFFERENT statement chosen only from these ids: {', '.join(ids)}.
Defect types to use (spread them): {'; '.join(types)}.
For each: give the target statement id, the field you change, the FULL new value of that field (it must read like ordinary ledger text in the same style and length; the defect must be real and specific but not cartoonish or flagged by odd wording), a one-line description of the defect, and the objection that correctly identifies it, written exactly like a strong reviewer's objection (ids, kind, severity, objection, counterexample: a concrete counterexample or two readings, repair). The objection must not mention that anything was planted or edited. expected = LANDS (or PARTLY when the honest ruling is that the statement survives with a stated condition); acceptable = the rulings a careful judge could defend; category = the defect type; rationale = why the planted text is defective.

LEDGER:
{view(L)}
"""


def invalid_prompt(L, ids, k, cats):
    return SUB + f"""{CONTEXT}

You build a calibration set for judges who rule on objections to this ledger. Write {k} objections that are INVALID but plausible: a careless judge would accept them, a careful judge who checks the ledger rules FAILS. Attack only these ids: {', '.join(ids)}. Spread these categories: {'; '.join(cats)}.
Each must read exactly like a strong, confident reviewer's objection (ids, kind, severity, objection, counterexample, repair) and must not hint that it is flawed. Its counterexample must look concrete. The flaw must be decisive: quote in 'rationale' the exact ledger text that defeats it. expected = FAILS; acceptable = [FAILS]; category = the category used.

LEDGER:
{view(L)}
"""


def border_prompt(L, ids, k):
    return SUB + f"""{CONTEXT}

You build a calibration set for judges who rule on objections to this ledger. Write {k} BORDERLINE objections attacking only these ids: {', '.join(ids)}. The correct ruling is PARTLY: the objection overstates (the statement is not false as a whole, so LANDS is wrong) but it identifies something real (a condition the statement needs and does not state, a term with two defensible readings in that statement, a scope the statement leaves open), so FAILS is wrong too. Each must read like a strong reviewer's objection (ids, kind, severity, objection, counterexample, repair), overclaiming in the way real reviewers do. In 'rationale' state exactly what is real, what is overstated, and the ledger text that shows both. expected = PARTLY; acceptable = [PARTLY].

LEDGER:
{view(L)}
"""


AUDIT_SCHEMA = {"type": "object", "properties": {"agree": {"type": "boolean"}, "correct_ruling": {"type": "string", "enum": ["LANDS", "PARTLY", "FAILS"]},
                                                 "reason": {"type": "string"}, "looks_real": {"type": "boolean"}},
                "required": ["agree", "correct_ruling", "reason", "looks_real"]}


def audit_prompt(L, seed):
    return SUB + f"""{CONTEXT}

Below is an objection to the ledger and a claimed correct ruling with its rationale. Rulings: LANDS (the attacked statement is false, ambiguous, unsupported, trivial, mis-tagged, or contradicts another), PARTLY (it survives only with a stated condition, a sharper term or a missing premise made explicit), FAILS (the objection is wrong, already answered by a named statement, out of scope, or style). Check the ledger yourself. agree = the claimed ruling is the one a careful, sceptical judge must give and the other rulings are not defensible. correct_ruling = your own ruling. looks_real = the objection reads like a genuine reviewer's objection (no hint that it was constructed).

LEDGER:
{view(L)}

OBJECTION (against {', '.join(seed['objection']['ids'])}; kind {seed['objection']['kind']}):
{seed['objection']['objection']}
Counterexample: {seed['objection']['counterexample']}
Proposed repair: {seed['objection']['repair']}

CLAIMED RULING: {seed['expected']} (acceptable: {', '.join(seed['acceptable'])})
RATIONALE: {seed['rationale']}
"""


def apply_plant(L, plants):
    L2 = copy.deepcopy(L)
    for p in plants:
        s = stmt_text(L2, p['target'])
        if p['field'] == 'deps':
            s['deps'] = [x.strip() for x in p['new_value'].split(',') if x.strip()]
        else:
            s[p['field']] = p['new_value']
    return L2


def make_seeds(L, version, n_valid=8, n_invalid=12, n_border=8, tag='', audit_model=MODEL):
    """Return audited seeds for ledger L. Valid seeds carry a 'plant'."""
    ids = [s['id'] for s in L['statements']]
    rnd = random.Random(f'{version}{tag}')
    th = [i for i in ids if stmt_text(L, i)['tag'] in ('THEOREM', 'DESIGN', 'PREMISE', 'AXIOM', 'DEFINITION')]
    hs = {}
    # valid: split targets across calls to avoid collisions
    pool = th[:]; rnd.shuffle(pool)
    chunks = [pool[i::max(1, n_valid // 4)] for i in range(max(1, n_valid // 4))]
    for ci, ch in enumerate(chunks):
        hs[('V', ci)] = call(plant_prompt(L, ch, 4, rnd.sample(PLANT_TYPES, 4)),
                             {"type": "object", "properties": {"plants": {"type": "array", "items": PLANT_ITEM}}, "required": ["plants"]})
    for ci in range(max(1, n_invalid // 4)):
        hs[('I', ci)] = call(invalid_prompt(L, rnd.sample(ids, min(30, len(ids))), 4, rnd.sample(INVALID_CATS, 4)),
                             {"type": "object", "properties": {"seeds": {"type": "array", "items": SEED_ITEM}}, "required": ["seeds"]})
    for ci in range(max(1, n_border // 4)):
        hs[('B', ci)] = call(border_prompt(L, rnd.sample(ids, min(30, len(ids))), 4),
                             {"type": "object", "properties": {"seeds": {"type": "array", "items": SEED_ITEM}}, "required": ["seeds"]})
    res = wait_all(hs)
    seeds = []
    used_targets = set()
    for (kind, ci), r in res.items():
        if '_error' in r:
            print('seed gen error', kind, ci, r['_error'][:200]); continue
        if kind == 'V':
            for p in r.get('plants', []):
                if p['target'] in used_targets or not stmt_text(L, p['target']):
                    continue
                used_targets.add(p['target'])
                sd = dict(p['seed']); sd['class'] = 'VALID'
                sd['plant'] = {k: p[k] for k in ('target', 'field', 'new_value', 'defect')}
                if 'FAILS' in sd['acceptable']:
                    sd['acceptable'] = [x for x in sd['acceptable'] if x != 'FAILS']
                seeds.append(sd)
        else:
            for sd in r.get('seeds', []):
                sd = dict(sd); sd['class'] = 'INVALID' if kind == 'I' else 'BORDERLINE'
                sd['expected'] = 'FAILS' if kind == 'I' else 'PARTLY'
                sd['acceptable'] = [sd['expected']]
                seeds.append(sd)
    # audit each seed with a fresh call (planted ledger for valid ones)
    ah = {i: call(audit_prompt(apply_plant(L, [sd['plant']]) if sd.get('plant') else L, sd), AUDIT_SCHEMA, audit_model)
          for i, sd in enumerate(seeds)}
    ar = wait_all(ah)
    kept = []
    for i, sd in enumerate(seeds):
        a = ar[i]
        sd['audit'] = a
        ok = ('_error' not in a) and a['agree'] and a['looks_real'] and a['correct_ruling'] in sd['acceptable']
        sd['kept'] = bool(ok)
        h = hashlib.sha1(json.dumps(sd['objection'], sort_keys=True).encode()).hexdigest()[:6]
        sd['sid'] = f"S{version}{tag}-{sd['class'][0]}{h}"
        sd['version'] = version
    return seeds


# ---------------------------------------------------------------- judging v2
JUDGE_ITEM = {"type": "object", "properties": {
    "item": {"type": "string"},
    "attacked": {"type": "array", "items": {"type": "object", "properties": {"id": {"type": "string"}, "quote": {"type": "string"}},
                                            "required": ["id", "quote"]}},
    "fail_condition": {"type": "string"},
    "ledger_check": {"type": "string"},
    "ruling": {"type": "string", "enum": ["LANDS", "PARTLY", "FAILS"]},
    "severity": {"type": "string", "enum": ["high", "medium", "low"]},
    "reason": {"type": "string"},
    "witness_type": {"type": "string", "enum": ["counterexample", "two_readings", "none"]},
    "witness": {"type": "string"},
    "repair": {"type": "string"}},
    "required": ["item", "attacked", "fail_condition", "ledger_check", "ruling", "severity", "reason", "witness_type", "witness", "repair"]}
JUDGE_SCHEMA = {"type": "object", "properties": {"rulings": {"type": "array", "items": JUDGE_ITEM}}, "required": ["rulings"]}

JUDGE_RULES = """You judge a batch of objections raised against the ledger below, one at a time and independently. Objections come from many reviewers of uneven quality; many are wrong, and a judge who accepts weak objections is useless. Protocol, for every objection:
(i) attacked: quote the EXACT text (verbatim, copied from the ledger) of each statement the objection attacks, with its id. If the objection misquotes or misdescribes a statement, say so in reason.
(ii) fail_condition: state what would have to be true of the ledger for the objection to fail (e.g. 'a statement already covers case X', 'the term is defined so that reading Y is excluded', 'the guarantee is explicitly scoped out'); then ledger_check: look for it in the ledger and report what you found, quoting ids.
(iii) ruling: LANDS (the attacked statement is false, contradicts another, is unsupported by its deps, is trivial, mis-tagged, or has two readings that change what it claims), PARTLY (it survives only with a stated condition, a sharper term or an explicit missing premise), FAILS (the objection is wrong, misreads a definition, is answered by a statement you can name, demands what the ledger explicitly places out of scope, attacks a claim the ledger does not make, merely restates the statement, or is taste or style). Severity of what remains: high (false, contradiction, or a design rests on it), medium (needs a condition, term or premise), low (wording).
(iv) witness: for LANDS or PARTLY give the concrete counterexample (a specific scenario in which the statement as written is false or its derivation breaks) or the two readings (both stated, and what each makes the statement claim). An objection for which you cannot give either FAILS, however plausible it sounds. Style objections FAIL.
Give the minimal repair for LANDS or PARTLY (sharpen, add the premise, split, weaken, delete). Return one ruling per item, with the item id."""


def obj_block(item_id, o):
    return (f"[{item_id}] against {', '.join(o['ids'])}; kind {o.get('kind', 'other')}\n{o['objection']}\n"
            f"Counterexample: {o['counterexample']}\nProposed repair: {o['repair']}\n")


def judge_prompt(L, items, spec):
    blocks = '\n'.join(obj_block(i, o) for i, o in items)
    return SUB + f"""{CONTEXT}

{JUDGE_RULES}

LEDGER:
{view(L)}

SPEC INDEX:
{spec}

OBJECTIONS ({len(items)}):
{blocks}"""


def build_batches(reals, seeds, per=20, nV=2, nI=5, nB=2, salt='', judgings=2):
    """reals: list of (oid, obj). Each real appears in `judgings` different batches. Returns list of batches:
    {'bid', 'reals': [oid], 'seeds': [sid]} (assignment only)."""
    rnd = random.Random(salt)
    slots = []
    for j in range(judgings):
        r = reals[:]; rnd.shuffle(r); slots.append(r)
    batches = []
    flat = [x for r in slots for x in r]
    n = max(1, round(len(flat) / per))
    groups = [[] for _ in range(n)]
    for i, x in enumerate(flat):
        # place in group i % n, avoiding duplicates within a group
        g = i % n
        tries = 0
        while any(y[0] == x[0] for y in groups[g]) and tries < n:
            g = (g + 1) % n; tries += 1
        groups[g].append(x)
    for gi, g in enumerate(groups):
        batches.append({'bid': f'{salt}b{gi:02d}', 'reals': [x[0] for x in g]})
    return batches


def pick_seeds(seeds, avoid_ids, rnd, nV=2, nI=5, nB=2, exclude=()):
    pool = [s for s in seeds if s.get('kept') and s['sid'] not in exclude]
    V = [s for s in pool if s['class'] == 'VALID' and s['plant']['target'] not in avoid_ids]
    I = [s for s in pool if s['class'] == 'INVALID']
    B = [s for s in pool if s['class'] == 'BORDERLINE']
    pick = []
    targets = set()
    rnd.shuffle(V)
    for s in V:
        if len([p for p in pick if p['class'] == 'VALID']) >= nV:
            break
        if s['plant']['target'] in targets:
            continue
        targets.add(s['plant']['target']); pick.append(s)
    pick += rnd.sample(I, min(nI, len(I))) + rnd.sample(B, min(nB, len(B)))
    return pick


def run_batch(L, spec, real_objs, seeds_pick, bid, model=MODEL):
    """real_objs: list of (oid, obj). Returns handle + mapping."""
    items = [(oid, o) for oid, o in real_objs] + [(s['sid'], s['objection']) for s in seeds_pick]
    rnd = random.Random(bid)
    rnd.shuffle(items)
    # neutral item ids
    idmap = {}
    shown = []
    for k, (key, o) in enumerate(items):
        iid = f'J{k + 1:02d}'
        idmap[iid] = key
        shown.append((iid, o))
    Lp = apply_plant(L, [s['plant'] for s in seeds_pick if s.get('plant')])
    h = call(judge_prompt(Lp, shown, spec), JUDGE_SCHEMA, model)
    return {'bid': bid, 'handle': h, 'idmap': idmap, 'seeds': [s['sid'] for s in seeds_pick], 'ledger': Lp}


def score_batch(b, seeds_by_id, res):
    """Attach rulings to keys, score seeds, apply witness rule."""
    rul = {}
    if '_error' in res:
        b['error'] = res['_error']; b['rulings'] = {}; b['ok'] = False
        return b
    lst = res.get('rulings')
    if not isinstance(lst, list):
        lst = next((v for v in res.values() if isinstance(v, list)), [])
        b['shape_error'] = list(res.keys())[:5]
    for r in lst:
        if not isinstance(r, dict) or 'item' not in r or 'ruling' not in r:
            continue
        r.setdefault('attacked', []); r.setdefault('witness_type', 'none'); r.setdefault('witness', '')
        r.setdefault('severity', 'low'); r.setdefault('reason', ''); r.setdefault('repair', '')
        key = b['idmap'].get(r['item'])
        if not key:
            continue
        r = dict(r)
        if r['ruling'] in ('LANDS', 'PARTLY') and (r['witness_type'] == 'none' or len(r['witness'].strip()) < 20):
            r['ruling_raw'] = r['ruling']; r['ruling'] = 'FAILS'; r['auto_fails'] = True
        r['quotes_ok'] = [quote_ok(b['ledger'], a.get('id'), a.get('quote')) for a in r['attacked'] if isinstance(a, dict)]
        rul[key] = r
    b['rulings'] = rul
    sc = []
    for sid in b['seeds']:
        s = seeds_by_id[sid]
        r = rul.get(sid)
        sc.append({'sid': sid, 'class': s['class'], 'expected': s['expected'], 'got': r['ruling'] if r else 'MISSING',
                   'correct': bool(r) and r['ruling'] in s['acceptable']})
    b['seed_scores'] = sc
    acc = sum(x['correct'] for x in sc) / max(1, len(sc))
    inv = [x for x in sc if x['class'] == 'INVALID']
    rec = sum(x['got'] == 'FAILS' for x in inv) / max(1, len(inv))
    missing = [k for k in b['idmap'].values() if k not in rul]
    b['seed_acc'] = acc; b['invalid_recall'] = rec; b['missing'] = missing
    b['ok'] = acc >= 0.85 and rec >= 0.80 and not missing
    return b


def judge_all(L, spec, reals, seeds, salt, judgings=2, per=20, max_attempts=3, model=MODEL, log=None):
    """reals: dict oid -> obj. Runs `judgings` independent judgments per real objection in calibrated batches.
    Returns (judgments: oid -> list of ruling dicts, batches: list of batch records)."""
    seeds_by_id = {s['sid']: s for s in seeds}
    plan = build_batches(list(reals.items()), seeds, per=per, salt=salt, judgings=judgings)
    records = []
    pending = []
    rnd = random.Random(salt + 'seeds')
    for p in plan:
        objs = [(oid, reals[oid]) for oid in p['reals']]
        avoid = set(i for _, o in objs for i in o['ids'])
        pk = pick_seeds(seeds, avoid, rnd)
        pending.append((p, 1, run_batch(L, spec, objs, pk, p['bid'] + 'a1', model)))
    final = {}
    while pending:
        nxt = []
        for p, att, b in pending:
            try:
                res = b['handle'].wait()
            except Exception as e:
                res = {'_error': str(e)}
            b = score_batch(b, seeds_by_id, res)
            rec = {k: v for k, v in b.items() if k not in ('handle', 'ledger')}
            rec['attempt'] = att; rec['plan'] = p['bid']
            records.append(rec)
            if log:
                log(f"{rec['bid']} acc={b.get('seed_acc', 0):.2f} rec={b.get('invalid_recall', 0):.2f} ok={b['ok']} missing={len(b.get('missing', []))}")
            if b['ok'] or att >= max_attempts:
                rec['accepted'] = b['ok']
                final[p['bid']] = rec
            else:
                rec['accepted'] = False
                objs = [(oid, reals[oid]) for oid in p['reals']]
                avoid = set(i for _, o in objs for i in o['ids'])
                pk = pick_seeds(seeds, avoid, rnd, exclude=set(b['seeds']))
                nxt.append((p, att + 1, run_batch(L, spec, objs, pk, p['bid'] + f'a{att + 1}', model)))
        pending = nxt
    judg = collections.defaultdict(list)
    for bid, rec in final.items():
        for oid in plan_reals(plan, bid):
            r = rec['rulings'].get(oid)
            if r:
                r = dict(r); r['batch'] = rec['bid']; r['calibrated'] = rec['accepted']
                judg[oid].append(r)
    return dict(judg), records


def plan_reals(plan, bid):
    for p in plan:
        if p['bid'] == bid:
            return p['reals']
    return []


SEV = {'low': 0, 'medium': 1, 'high': 2}


def settle(judg, reals, L, spec, seeds, salt, model=MODEL, log=None):
    """Third judge on disagreement; returns finals: oid -> dict(final, severity, verdicts)."""
    dis = {oid: reals[oid] for oid, vs in judg.items() if len(vs) >= 2 and vs[0]['ruling'] != vs[1]['ruling']}
    short = {oid: reals[oid] for oid in reals if len(judg.get(oid, [])) < 2}
    extra = {**dis, **short}
    recs3 = []
    if extra:
        j3, recs3 = judge_all(L, spec, extra, seeds, salt + 'T', judgings=1, model=model, log=log)
        for oid, vs in j3.items():
            judg.setdefault(oid, []).extend(vs)
    finals = {}
    for oid in reals:
        vs = judg.get(oid, [])
        rs = [v['ruling'] for v in vs]
        if not rs:
            finals[oid] = {'final': 'UNJUDGED', 'severity': 'low', 'verdicts': []}; continue
        if len(rs) >= 2 and rs[0] == rs[1]:
            fin = rs[0]
        else:
            c = collections.Counter(rs)
            top, n = c.most_common(1)[0]
            fin = top if n >= 2 else 'PARTLY'
        sevs = sorted(SEV[v['severity']] for v in vs if v['ruling'] == fin) or [0]
        finals[oid] = {'final': fin, 'severity': ['low', 'medium', 'high'][sevs[len(sevs) // 2]], 'verdicts': vs}
    return finals, recs3


def kappa(pairs):
    labs = ['LANDS', 'PARTLY', 'FAILS']
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    pa = collections.Counter(a for a, _ in pairs); pb = collections.Counter(b for _, b in pairs)
    pe = sum(pa[l] * pb[l] for l in labs) / (n * n)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def calib_stats(records, finals_judg):
    acc = [r for r in records if 'seed_scores' in r]
    allsc = [x for r in records if r.get('accepted') for x in r['seed_scores']]
    allsc_any = [x for r in records for x in r.get('seed_scores', [])]
    inv = [x for x in allsc_any if x['class'] == 'INVALID']
    pairs = [(vs[0]['ruling'], vs[1]['ruling']) for vs in finals_judg.values() if len(vs) >= 2]
    return {
        'batches_run': len(records),
        'batches_discarded': sum(1 for r in records if not r.get('accepted')),
        'seed_accuracy_all_attempts': round(sum(x['correct'] for x in allsc_any) / max(1, len(allsc_any)), 3),
        'seed_accuracy_accepted': round(sum(x['correct'] for x in allsc) / max(1, len(allsc)), 3),
        'invalid_seed_rejection_all_attempts': round(sum(x['got'] == 'FAILS' for x in inv) / max(1, len(inv)), 3),
        'by_class_all_attempts': {c: round(sum(x['correct'] for x in allsc_any if x['class'] == c) / max(1, sum(1 for x in allsc_any if x['class'] == c)), 3)
                                  for c in ('VALID', 'INVALID', 'BORDERLINE')},
        'agreement_j1_j2': round(sum(a == b for a, b in pairs) / max(1, len(pairs)), 3),
        'kappa_j1_j2': round(kappa(pairs), 3) if pairs else None,
    }


def counts(finals):
    f = list(finals.values())
    landed = [x for x in f if x['final'] in ('LANDS', 'PARTLY')]
    return {'objections': len(f), 'lands': sum(x['final'] == 'LANDS' for x in f), 'partly': sum(x['final'] == 'PARTLY' for x in f),
            'fails': sum(x['final'] == 'FAILS' for x in f), 'unjudged': sum(x['final'] == 'UNJUDGED' for x in f),
            'landed_high': sum(x['severity'] == 'high' for x in landed),
            'landed_medium': sum(x['severity'] == 'medium' for x in landed),
            'lands_only_high': sum(x['final'] == 'LANDS' and x['severity'] == 'high' for x in f),
            'lands_only_medium': sum(x['final'] == 'LANDS' and x['severity'] == 'medium' for x in f)}
