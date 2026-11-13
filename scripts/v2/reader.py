# Blind reader test of proposed/PHILOSOPHY.md: three fresh readers answer 12 questions from the text alone;
# one fresh grader per reader scores each answer against the key (1 = every element of the key, nothing contradicting it).
# Load after lib.py and pool.py.

def load_questions(path=None):
    s = open(path or os.path.join(R, 'rounds/reader-test/questions.md')).read()
    qs = re.findall(r'^\d+\. \*\*Q:\*\* (.+?)\n\s+- \*\*Key:\*\* (.+?)$', s, re.M)
    return [q for q, _ in qs], [k for _, k in qs]


READER_TEMPLATE = ("You are a subagent. Don't run memo.\n\nRead the text below, then answer the questions from the text alone. "
                   "Answer each in one to three sentences. Return only a JSON object mapping question numbers (\"1\"..\"12\") to answers.\n\n"
                   "=== TEXT ===\n<TEXT>\n=== QUESTIONS ===\n<QUESTIONS>")
READER_SCHEMA = {"type": "object", "properties": {str(i): {"type": "string"} for i in range(1, 13)}, "required": [str(i) for i in range(1, 13)]}
GRADE_SCHEMA = {"type": "object", "properties": {"scores": {"type": "array", "items": {"type": "object", "properties": {
    "q": {"type": "integer"}, "score": {"type": "integer", "enum": [0, 1]}, "why": {"type": "string"}}, "required": ["q", "score", "why"]}}},
    "required": ["scores"]}


def grade_prompt(qs, keys, ans):
    items = '\n\n'.join(f"{i + 1}. Q: {q}\nKEY: {k}\nANSWER: {ans.get(str(i + 1), '')}" for i, (q, k) in enumerate(zip(qs, keys)))
    return (SUB + "You grade a reader's answers against an answer key. Score 1 when the answer contains every element of the key "
            "(alternatives the key allows count; extra correct detail is fine) and nothing that contradicts the key; else 0. "
            "Give a one-line reason per question.\n\n" + items)


def reader_run(text, qs, keys, n=3):
    qtext = '\n'.join(f'{i + 1}. {q}' for i, q in enumerate(qs))
    prompt = READER_TEMPLATE.replace('<TEXT>', text).replace('<QUESTIONS>', qtext)
    ans = wait_all({f'R{i + 1}': call(prompt, READER_SCHEMA) for i in range(n)})
    grades = wait_all({r: call(grade_prompt(qs, keys, a), GRADE_SCHEMA) for r, a in ans.items()})
    scores = {r: sum(x['score'] for x in g['scores']) for r, g in grades.items()}
    missed = collections.Counter(x['q'] for g in grades.values() for x in g['scores'] if not x['score'])
    return {'text': text, 'text_bytes': len(text.encode()), 'answers': ans, 'grades': grades, 'scores': scores,
            'missed': dict(missed), 'prompt': prompt}
