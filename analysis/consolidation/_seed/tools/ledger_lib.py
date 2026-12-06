"""Shared definitions for the A303656 consolidation ledger (standard library only)."""
import json, lzma, os, re

CLAIM_TYPES = ['PROVED', 'CONDITIONAL', 'FINITE', 'OBSERVATIONAL', 'HEURISTIC', 'UNKNOWN', 'NONE']
POLARITY = ['POSITIVE', 'NEGATIVE', 'NEUTRAL']
STATUS = ['SPINE_CANDIDATE', 'SUPPORTING', 'SUPERSEDED', 'DUPLICATE', 'DRIFT', 'ABANDONED', 'INFRA']
VERIFICATION = ['NONE', 'SELF_CHECK', 'INDEPENDENT_REPLAY', 'REFEREED']
CONFIDENCE = ['HIGH', 'MEDIUM', 'LOW']

SEED_FIELDS = ['pr', 'title', 'url', 'state', 'draft', 'merged', 'created_at', 'updated_at', 'base_ref', 'head_ref',
               'head_sha', 'merge_base', 'n_files', 'primary_dir', 'main_doc', 'seed_route', 'seed_method', 'batch_id']
SEMANTIC_FIELDS = ['route', 'route_proposal', 'subroute', 'headline', 'claim_type', 'conditions', 'polarity', 'status',
                   'depends_on_prs', 'depends_on_external', 'supersedes', 'superseded_by', 'duplicate_of', 'drift_ref',
                   'key_numbers', 'verification', 'verification_refs', 'verify_cmd', 'defects', 'evidence',
                   'confidence', 'notes', 'classified_by', 'pass']
ALL_FIELDS = SEED_FIELDS + SEMANTIC_FIELDS


def here(*p):
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), *p)


def open_any(path):
    return lzma.open(path, 'rt', encoding='utf-8') if path.endswith('.xz') else open(path, encoding='utf-8')


def load_jsonl(path):
    rows = []
    with open_any(path) as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if line:
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError as e:
                    raise SystemExit(f'{path}:{i}: invalid JSON: {e}')
    return rows


def write_jsonl(path, rows):
    with open(path, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + '\n')


def route_ids(taxonomy_path=None):
    tax = json.load(open(taxonomy_path or here('..', 'schema', 'route_taxonomy.json'), encoding='utf-8'))
    return [r['id'] for r in tax['routes']] + ['OTHER']


def norm(s):
    return re.sub(r'\s+', ' ', s or '').strip()


def quote_sources(digest):
    """Map (path, line) -> text for every line the digest contains verbatim."""
    src = {}
    if digest.get('main_doc') and digest.get('main_doc_head'):
        for i, line in enumerate(digest['main_doc_head'].split('\n'), 1):
            src[(digest['main_doc'], i)] = line
    for cl in digest.get('claim_lines', []):
        m = re.match(r'^(.*?):(\d+): (.*)$', cl, re.S)
        if m:
            src.setdefault((m.group(1), int(m.group(2))), m.group(3))
    if digest.get('body_head'):
        src[('PR_BODY', 0)] = digest['body_head']
    return src


def check_quote(ev, digest, git_show=None):
    """Return None if the quote is found verbatim, else a reason string."""
    q = norm(ev.get('quote'))
    if not q:
        return 'empty quote'
    src = quote_sources(digest)
    key = (ev.get('path'), ev.get('line'))
    if key in src and q in norm(src[key]):
        return None
    if key in src and q.rstrip('.…') in norm(src[key]):
        return None
    if git_show and ev.get('path') not in (None, 'PR_BODY'):
        text = git_show(digest['head_sha'], ev['path'])
        if text is not None:
            lines = text.split('\n')
            ln = ev.get('line') or 0
            if 1 <= ln <= len(lines) and q in norm(lines[ln - 1]):
                return None
            return f'quote not on {ev["path"]}:{ln} at head'
    return 'quote not found in digest (pass --repo to check against git)'


def validate_row(row, seed, digest, routes, known_prs, git_show=None):
    """Return (errors, warnings) for one ledger row."""
    E, W = [], []
    n = row.get('pr')
    if seed is None:
        return [f'#{n}: not in seed'], W
    for k in SEED_FIELDS:
        if row.get(k) != seed.get(k):
            E.append(f'#{n}: seed field {k} changed ({row.get(k)!r} != {seed.get(k)!r})')
    extra = set(row) - set(ALL_FIELDS)
    if extra:
        E.append(f'#{n}: unknown fields {sorted(extra)}')
    for k in SEMANTIC_FIELDS:
        if k not in row:
            E.append(f'#{n}: missing field {k}')
    if E:
        return E, W

    def enum(k, vals):
        if row[k] not in vals:
            E.append(f'#{n}: {k}={row[k]!r} not in {vals}')

    def text(k, lo, hi, nullable=False):
        v = row[k]
        if v is None and nullable:
            return
        if not isinstance(v, str) or not (lo <= len(v) <= hi):
            E.append(f'#{n}: {k} must be a string of length {lo}..{hi}')

    def prlist(k):
        v = row[k]
        if not isinstance(v, list) or any(not isinstance(x, int) for x in v):
            E.append(f'#{n}: {k} must be a list of PR numbers'); return []
        for x in v:
            if x == n:
                E.append(f'#{n}: {k} contains the PR itself')
            elif x not in known_prs:
                E.append(f'#{n}: {k} references unknown PR #{x}')
        return v

    enum('route', routes)
    if row['route'] == 'WAVE3':
        E.append(f'#{n}: WAVE3 is a seed bucket only; set the mathematical route')
    if (row['route'] == 'OTHER') != bool(row['route_proposal']):
        E.append(f'#{n}: route_proposal is required exactly when route is OTHER')
    text('subroute', 1, 60)
    text('headline', 20, 240)
    enum('claim_type', CLAIM_TYPES)
    enum('polarity', POLARITY)
    enum('status', STATUS)
    enum('verification', VERIFICATION)
    enum('confidence', CONFIDENCE)
    if not isinstance(row['conditions'], list) or any(not isinstance(c, str) or not c for c in row['conditions']):
        E.append(f'#{n}: conditions must be a list of non-empty strings')
    elif (row['claim_type'] == 'CONDITIONAL') != bool(row['conditions']):
        E.append(f'#{n}: conditions must be non-empty exactly when claim_type is CONDITIONAL')
    if row['status'] == 'INFRA' and row['claim_type'] != 'NONE':
        E.append(f'#{n}: INFRA rows have claim_type NONE')
    if row['claim_type'] == 'NONE' and row['status'] not in ('INFRA', 'DUPLICATE', 'ABANDONED'):
        E.append(f'#{n}: claim_type NONE only with status INFRA, DUPLICATE or ABANDONED')
    if row['claim_type'] == 'NONE' and row['polarity'] != 'NEUTRAL':
        E.append(f'#{n}: claim_type NONE requires polarity NEUTRAL')
    deps = prlist('depends_on_prs'); sup = prlist('supersedes'); supb = prlist('superseded_by')
    if not isinstance(row['depends_on_external'], list) or any(not isinstance(x, str) for x in row['depends_on_external']):
        E.append(f'#{n}: depends_on_external must be a list of strings')
    if row['status'] == 'SUPERSEDED' and not supb:
        E.append(f'#{n}: SUPERSEDED requires superseded_by')
    d = row['duplicate_of']
    if row['status'] == 'DUPLICATE':
        if not isinstance(d, int) or d not in known_prs or d == n:
            E.append(f'#{n}: DUPLICATE requires duplicate_of = another existing PR')
    elif d is not None:
        E.append(f'#{n}: duplicate_of only with status DUPLICATE')
    if row['status'] == 'DRIFT':
        if not row['drift_ref']:
            E.append(f'#{n}: DRIFT requires drift_ref (the PR or decision that closed the line)')
    elif row['drift_ref'] not in (None, ''):
        E.append(f'#{n}: drift_ref only with status DRIFT')
    kn = row['key_numbers']
    if not isinstance(kn, list) or len(kn) > 8 or any(
            not isinstance(x, dict) or not isinstance(x.get('name'), str) or not isinstance(x.get('value'), str)
            or set(x) - {'name', 'value', 'unit'} for x in kn):
        E.append(f'#{n}: key_numbers must be at most 8 objects with string name, value and optional unit')
    vr = row['verification_refs']
    if not isinstance(vr, list):
        E.append(f'#{n}: verification_refs must be a list')
    elif (row['verification'] in ('INDEPENDENT_REPLAY', 'REFEREED')) != bool(vr):
        E.append(f'#{n}: verification_refs required exactly for INDEPENDENT_REPLAY or REFEREED')
    text('verify_cmd', 1, 300, nullable=True)
    if not isinstance(row['defects'], list) or len(row['defects']) > 6 or any(
            not isinstance(x, str) or len(x) > 200 for x in row['defects']):
        E.append(f'#{n}: defects must be at most 6 strings of at most 200 characters')
    ev = row['evidence']
    if not isinstance(ev, list):
        E.append(f'#{n}: evidence must be a list'); ev = []
    need = 0 if row['status'] in ('INFRA', 'DUPLICATE') else (2 if row['status'] == 'SPINE_CANDIDATE' else 1)
    if len(ev) < need:
        E.append(f'#{n}: status {row["status"]} needs at least {need} evidence item(s)')
    for e in ev:
        if not isinstance(e, dict) or set(e) - {'path', 'line', 'quote'} or not isinstance(e.get('line'), int):
            E.append(f'#{n}: evidence items are {{path, line, quote}}'); continue
        if len(norm(e.get('quote')).split(' ')) > 25:
            E.append(f'#{n}: evidence quote longer than 25 words')
        why = check_quote(e, digest, git_show)
        if why:
            W.append(f'#{n}: {why}: {e.get("path")}:{e.get("line")}')
    if row['status'] == 'SPINE_CANDIDATE':
        if row['claim_type'] not in ('PROVED', 'CONDITIONAL', 'FINITE'):
            E.append(f'#{n}: SPINE_CANDIDATE needs claim_type PROVED, CONDITIONAL or FINITE')
        if row['confidence'] == 'LOW':
            E.append(f'#{n}: SPINE_CANDIDATE cannot have confidence LOW')
    text('notes', 0, 400)
    text('classified_by', 1, 120)
    if row['pass'] not in (1, 2):
        E.append(f'#{n}: pass must be 1 or 2')
    return E, W


def make_git_show(repo):
    import subprocess
    cache = {}

    def show(sha, path):
        k = (sha, path)
        if k not in cache:
            r = subprocess.run(['git', '-C', repo, 'show', f'{sha}:{path}'], capture_output=True)
            cache[k] = r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None
        return cache[k]
    return show
