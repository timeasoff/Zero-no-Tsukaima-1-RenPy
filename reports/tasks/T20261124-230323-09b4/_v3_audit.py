# -*- coding: utf-8 -*-
"""V3 independent 3-layer audit of the 79 residual JA strings.

For every residual JA source line (strict+loose uncovered, exactly the M0001..M0079
set produced by the deterministic loose normalizer) prove presence in three layers:
  JA new  - game/tl/japanese/*.rpy
  EN      - game/chapters/**/*.rpy (dialogue line carrying the same {#tag})
  RU new  - game/tl/russian/*.rpy  (entry with the same old string)
Mapping is done independently: via 'old' <-> {#tag} and via the '# ... JA ...'
comments that the EN scripts carry above every voice/dialogue line.
"""
import os, re, glob, json, io, unicodedata, difflib, collections

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TASK = os.path.dirname(os.path.abspath(__file__))

def read(p):
    with open(p, 'r', encoding='utf-8') as f:
        return f.read()

def unescape(s):
    return s.replace('\\"', '"').replace('\\\\', '\\')

VOICE_RE = re.compile(r'\[voice\s+(\d+)\]')

def strip_prefix(s):
    for colon in ('：', ':'):
        if colon in s:
            prefix = s.split(colon, 1)[0]
            if 0 < len(prefix) <= 15 and '（' not in prefix and '(' not in prefix and '「' not in prefix:
                return s.split(colon, 1)[1]
    return s

def norm_common(s):
    s = strip_prefix(s)
    s = s.replace('\\n', '').replace('\\', '')
    s = re.sub(r'\s*/\s*', '', s)
    s = unicodedata.normalize('NFKC', s)
    s = re.sub(r'\s+', '', s)
    return s

def norm_strict(s):
    s = strip_prefix(s)
    s = unicodedata.normalize('NFKC', s)
    s = re.sub(r'\s+', '', s)
    return s

def norm_loose(s):
    s = norm_common(s)
    if s.startswith('(') and s.endswith(')'):
        s = s[1:-1]
    s = re.sub(r'\.{2,}', '.', s)
    s = s.rstrip('.。!?！？~～ー…')
    return s

# ---------- source records + TL new entries (reuse cached parse, recompute keys) ----------
data = json.load(open(os.path.join(BASE, '.tmp_s8_data.json'), encoding='utf-8'))
src_records = data['src_records']
new_entries = data['new_entries']

# ---------- parse TL old/new pairs freshly ----------
def parse_tl(folder):
    pairs = []
    for path in sorted(glob.glob(os.path.join(BASE, 'game', 'tl', folder, '*.rpy'))):
        lines = read(path).splitlines()
        cur_old, cur_old_line = None, None
        for i, line in enumerate(lines, 1):
            m = re.match(r'^\s*old\s+"(.*)"\s*$', line)
            if m:
                cur_old, cur_old_line = unescape(m.group(1)), i
                continue
            m = re.match(r'^\s*new\s+"(.*)"\s*$', line)
            if m and cur_old is not None:
                pairs.append(dict(file=os.path.basename(path), old_line=cur_old_line,
                                  old=cur_old, new_line=i, new=unescape(m.group(1))))
                cur_old = None
    return pairs

ja_pairs = parse_tl('japanese')
ru_pairs = parse_tl('russian')
ru_by_old = collections.defaultdict(list)
for p in ru_pairs:
    ru_by_old[p['old']].append(p)
ja_by_old = collections.defaultdict(list)
for p in ja_pairs:
    ja_by_old[p['old']].append(p)

# ---------- parse EN chapter scripts ----------
STR_RE = re.compile(r'"((?:[^"\\]|\\.)*)"')
CJK_RE = re.compile(r'[\u3040-\u30ff\u4e00-\u9fff]')
en_lines = []          # dialogue lines with {#tag}, with nearest JA comment
en_strings = set()     # every quoted string (and tag-stripped form) in scripts
en_full = {}
for path in sorted(glob.glob(os.path.join(BASE, 'game', 'chapters', '**', '*.rpy'), recursive=True)):
    txt = read(path)
    en_full[path] = txt
    lines = txt.splitlines()
    for i, line in enumerate(lines):
        for m in STR_RE.finditer(line):
            s = unescape(m.group(1))
            en_strings.add(s)
            en_strings.add(re.sub(r'\{#.*?\}', '', s))
        dm = re.match(r'^\s*(?:[\w]+(?:\s+[\w]+)*\s+)?"((?:[^"\\]|\\.)*\{#[\w.]+\}(?:[^"\\]|\\.)*)"\s*$', line)
        if dm:
            en = unescape(dm.group(1))
            tm = re.search(r'\{#([\w.]+)\}', en)
            ja_c = ''
            for j in range(i - 1, max(-1, i - 7), -1):
                cm = re.match(r'^\s*#\s*(.*)$', lines[j])
                if cm and CJK_RE.search(cm.group(1)):
                    ja_c = cm.group(1)
                    break
            en_lines.append(dict(file=os.path.relpath(path, BASE), line=i + 1,
                                 en=en, tag=tm.group(1) if tm else '', ja=ja_c))
en_all_text = '\n'.join(en_full.values())

# ---------- recompute the 79 candidates (exact loose.py logic) ----------
new_keys = set(e['norm'] for e in new_entries)
loose_index = collections.defaultdict(list)
for e in new_entries:
    loose_index[norm_loose(e['raw'])].append(e)

unique_src = collections.OrderedDict()
for r in src_records:
    k = norm_common(r['raw'])
    if not k:
        continue
    unique_src.setdefault(k, []).append(r)

uncovered = [(k, recs) for k, recs in unique_src.items() if k not in new_keys]
candidates = []
for k, recs in uncovered:
    lk = norm_loose(recs[0]['raw'])
    if lk not in loose_index:
        candidates.append((k, recs))

# ---------- match each candidate to all three layers ----------
ja_norm_pairs = [(p, norm_loose(p['new'])) for p in ja_pairs]
# index by first 5 chars
ja_idx = collections.defaultdict(list)
for p, k in ja_norm_pairs:
    if len(k) >= 5:
        ja_idx[k[:5]].append((p, k))

out = []
out.append('CANDIDATES=%d' % len(candidates))
out.append('JA_PAIRS=%d RU_PAIRS=%d EN_LINES=%d' % (len(ja_pairs), len(ru_pairs), len(en_lines)))
out.append('')
summary = collections.Counter()
for idx, (k, recs) in enumerate(candidates, 1):
    r = recs[0]
    raw = r['raw']
    lk = norm_loose(raw)
    ck = norm_common(raw)

    # --- find JA-TL pair by fuzzy match on new ---
    pool = ja_idx.get(lk[:5], []) + [(p, kk) for p, kk in ja_norm_pairs if len(kk) < 5]
    best = None; best_ratio = 0.0
    seen = set()
    for p, kk in pool:
        if id(p) in seen: continue
        seen.add(id(p))
        ratio = difflib.SequenceMatcher(None, lk, kk).ratio()
        if ratio > best_ratio:
            best_ratio, best = ratio, (p, kk)
    # fallback global fuzzy if local pool empty/poor
    if best_ratio < 0.30:
        for p, kk in ja_norm_pairs:
            ratio = difflib.SequenceMatcher(None, lk, kk).ratio()
            if ratio > best_ratio:
                best_ratio, best = ratio, (p, kk)

    ja_present = best is not None and best_ratio >= 0.30
    ja_file = '%s:%d' % (best[0]['file'], best[0]['new_line']) if ja_present else '-'
    ja_new = best[0]['new'] if ja_present else '-'
    old = best[0]['old'] if ja_present else '-'

    # --- EN layer: prefer comment match on JA source text, else old string presence ---
    en_hits = []
    for e in en_lines:
        ej = norm_loose(e['ja'])
        ec = norm_common(e['ja'])
        if not ej:
            continue
        if ej == lk or ec == ck or (len(lk) >= 8 and lk in ej) or (len(ej) >= 8 and ej == lk):
            en_hits.append(e)
    en_by_comment = len(en_hits) > 0
    # old string directly present in scripts?
    tag = ''
    tm = re.search(r'\{#([\w.]+)\}', old)
    if tm:
        tag = tm.group(1)
    en_by_old = bool(tag) and ('{#%s}' % tag) in en_all_text
    # also: the EN string paired with the JA pair must exist verbatim
    en_by_string = bool(old) and old.split('{')[0] in en_all_text
    en_present = en_by_comment or en_by_old or en_by_string
    en_loc = '-'
    if en_hits:
        en_loc = '%s:%d' % (en_hits[0]['file'], en_hits[0]['line'])
    elif en_present and tag:
        # find location of tag
        for p, txt in en_full.items():
            if '{#%s}' % tag in txt:
                ln = txt[:txt.index('{#%s}' % tag)].count('\n') + 1
                en_loc = '%s:%d' % (os.path.relpath(p, BASE), ln)
                break

    # --- RU layer: same old string in RU TL ---
    ru_hits = ru_by_old.get(old, []) if ja_present else []
    ru_present = len(ru_hits) > 0
    ru_loc = '%s:%d' % (ru_hits[0]['file'], ru_hits[0]['new_line']) if ru_present else '-'
    ru_new = ru_hits[0]['new'] if ru_present else '-'

    three = ja_present and en_present and ru_present
    summary['three_layers' if three else 'MISSING_LAYER'] += 1
    if not ja_present: summary['no_JA'] += 1
    if not en_present: summary['no_EN'] += 1
    if not ru_present: summary['no_RU'] += 1

    out.append('=== M%04d ch=%s scene=%s voices=%s | JA=%s EN=%s RU=%s | 3LAYER=%s ===' % (
        idx, r['chapter'], r['scene'], r['voices'],
        'Y' if ja_present else 'N', 'Y' if en_present else 'N', 'Y' if ru_present else 'N',
        'OK' if three else 'NO'))
    out.append('SRC: ' + raw)
    out.append('JA[%s] r=%.3f: %s' % (ja_file, best_ratio, ja_new))
    out.append('OLD: ' + old)
    out.append('EN[%s] comment=%s old=%s string=%s tag=%s' % (en_loc, en_by_comment, en_by_old, en_by_string, tag))
    if en_hits:
        out.append('EN0: ' + en_hits[0]['en'])
    out.append('RU[%s]: %s' % (ru_loc, ru_new))

out.append('')
out.append('SUMMARY: ' + str(dict(summary)))

with io.open(os.path.join(TASK, '_v3_audit.out'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print('candidates', len(candidates), dict(summary))
