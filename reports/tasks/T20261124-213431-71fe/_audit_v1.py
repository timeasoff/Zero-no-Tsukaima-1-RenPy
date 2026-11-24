# -*- coding: utf-8 -*-
"""Independent verification V1: chapters 2,3,10,11,14,15.
Read-only analysis; writes UTF-8 report to _audit_v1.txt.
"""
import os, re, csv, io, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
GAME = os.path.join(ROOT, "game")
CHAPTERS = [2, 3, 10, 11, 14, 15]

def rp(*p):
    return os.path.join(ROOT, *p)

def rel(p):
    return os.path.relpath(p, ROOT).replace("\\", "/")

def unesc(raw):
    body = raw[1:-1]
    return body.replace('\\"', '"').replace('\\\\', '\\')

STR = r'"(?:[^"\\]|\\.)*"'
STR_RE = re.compile(STR)
TAG_RE = re.compile(r'\{#([A-Za-z0-9_.]+)\}')
JA_RE = re.compile(r'^\s*#\s*JA\[([^\]]+)\]\s*:\s*(.*?)\s*$')
VOICE_RE = re.compile(r'^\s*voice\s+(' + STR + r')\s*$')
LABEL_RE = re.compile(r'^\s*label\s+([A-Za-z_][A-Za-z0-9_]*)\s*(?:\(|$)')
JUMP_RE = re.compile(r'^\s*(?:jump|call)\s+([A-Za-z_][A-Za-z0-9_]*)\s*(?:\(|$)')
TL_OLD_RE = re.compile(r'^\s*old\s+(' + STR + r')\s*$')
TL_NEW_RE = re.compile(r'^\s*new\s+(' + STR + r')\s*$')

out = []
def w(s=""):
    out.append(s)

# ---- collect scope files ----
scope_files = []
for ch in CHAPTERS:
    d = os.path.join(GAME, "chapters", str(ch))
    for name in sorted(os.listdir(d)):
        if name.endswith(".rpy"):
            scope_files.append(os.path.join(d, name))
extra = rp("game", "chapters", "extra", "script-ch11_extra.rpy")
if os.path.exists(extra):
    scope_files.append(extra)

# ---- parse tl pairs ----
pairs = {"japanese": {}, "russian": {}}
dup_tl = []
for lang in pairs:
    d = os.path.join(GAME, "tl", lang)
    for name in sorted(os.listdir(d)):
        if not name.endswith(".rpy"):
            continue
        path = os.path.join(d, name)
        last_old = None
        with open(path, encoding="utf-8") as fh:
            for i, line in enumerate(fh, 1):
                m = TL_OLD_RE.match(line)
                if m:
                    last_old = (unesc(m.group(1)), i)
                    continue
                m = TL_NEW_RE.match(line)
                if m and last_old:
                    key = last_old[0]
                    pairs[lang].setdefault(key, []).append((unesc(m.group(1)), rel(path), last_old[1]))
                    last_old = None
    for key, vals in pairs[lang].items():
        if len(vals) > 1:
            dup_tl.append((lang, key, vals))

# ---- manifest ----
voice_manifest = {}
manifest_dups = []
with open(rp("references", "voice_id_map.csv"), encoding="utf-8", newline="") as fh:
    rd = csv.reader(fh)
    header = next(rd)
    for row in rd:
        if len(row) < 2 or not row[0].strip():
            continue
        name = row[0].strip()
        vid = row[1].strip()
        if name in voice_manifest:
            manifest_dups.append((name, voice_manifest[name], vid))
        voice_manifest[name] = vid

# ---- source corpus (per chapter) ----
src_chapter_files = {}
for name in os.listdir(rp("ps2_source", "chapters")):
    if name.endswith(".txt"):
        with open(rp("ps2_source", "chapters", name), encoding="utf-8") as fh:
            src_chapter_files[name] = fh.read()

def norm(s):
    return re.sub(r'[\s\u3000/]+', '', s)

chapter_src_norm = {}

# source chapter mapping: project ch N -> source chapter N+1, except N=0 -> 1
def source_chapter_for(ch):
    want = "CHAPTER %02d " % (ch + 1)
    for name, text in src_chapter_files.items():
        if text.startswith("=") and want in text[:300]:
            return name
    return None

for ch in CHAPTERS:
    name = source_chapter_for(ch)
    chapter_src_norm[ch] = norm(src_chapter_files[name]) if name else ""

all_src_norm = norm("".join(src_chapter_files.values()))

# ---- scan scope scripts ----
tags = {}          # tag -> list of records
missing_pair = []
old_mismatch = []
ja_comment_mismatch = []
voice_missing = []
voice_id_mismatch = []
scene_labels = collections.defaultdict(set)
leaks = []
strings_total = 0

for path in scope_files:
    r = rel(path)
    ch = int(re.search(r'chapters[\\/](\d+)[\\/]', r).group(1)) if re.search(r'chapters[\\/](\d+)[\\/]', r) else 11
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    last_ja = None
    last_voice = None
    for i, line in enumerate(lines, 1):
        m = JA_RE.match(line)
        if m:
            last_ja = (m.group(1), m.group(2), i)
            continue
        m = VOICE_RE.match(line)
        if m:
            last_voice = (unesc(m.group(1)), i)
            continue
        m = LABEL_RE.match(line)
        if m:
            scene_labels[ch].add(m.group(1))
        for sm in STR_RE.finditer(line):
            raw = sm.group(0)
            body = unesc(raw)
            if "→ next scene" in body or "next scene" in body:
                leaks.append((r, i, body[:100]))
            tm = TAG_RE.search(body)
            if not tm:
                continue
            tag = tm.group(1)
            strings_total += 1
            rec = dict(tag=tag, text=body, file=r, line=i,
                       ja=(last_ja[1] if last_ja and last_ja[0] != 'null' else None),
                       ja_id=(last_ja[0] if last_ja else None),
                       voice=(last_voice[0] if last_voice and i - last_voice[1] <= 3 else None),
                       ch=ch)
            tags.setdefault(tag, []).append(rec)
            # pair checks
            for lang in ("japanese", "russian"):
                vals = pairs[lang].get(body)
                if not vals:
                    missing_pair.append((lang, tag, body, r, i))
                elif len(vals) > 1:
                    old_mismatch.append(("MULTI", lang, tag, body, r, i, len(vals)))
                elif vals[0][0] != body:
                    old_mismatch.append(("DUPOLD", lang, tag, body, r, i, vals[0][0]))
            # JA fidelity: tl/japanese new vs JA comment in script
            jp = pairs["japanese"].get(body)
            if jp and last_ja and last_ja[0] != 'null':
                ja_new = jp[0][0]
                if norm(ja_new) != norm(last_ja[1]):
                    ja_comment_mismatch.append((tag, ja_new, last_ja[1], r, i))
            # voice manifest check
            if rec["voice"]:
                vname = rec["voice"]
                if vname not in voice_manifest:
                    voice_missing.append((vname, tag, r, i))
                elif last_ja and last_ja[0] not in ('null',) and voice_manifest[vname] != last_ja[0]:
                    voice_id_mismatch.append((vname, voice_manifest[vname], last_ja[0], tag, r, i))

# JA fidelity to source for every JA new paired with a scope tag
ja_not_in_source = []
ja_checked = 0
for tag, recs in tags.items():
    body = recs[0]["text"]
    jp = pairs["japanese"].get(body)
    if not jp:
        continue
    ja_new = jp[0][0]
    ja_checked += 1
    ch = recs[0]["ch"]
    n = norm(ja_new)
    if n not in chapter_src_norm.get(ch, "") and n not in all_src_norm:
        ja_not_in_source.append((tag, ja_new, recs[0]["file"], recs[0]["line"], ch))

# duplicate tags
dup_tags = {t: v for t, v in tags.items() if len(v) > 1}

w("=== V1 INDEPENDENT AUDIT: chapters %s ===" % CHAPTERS)
w()
w("scope_files=%d, strings_with_tag=%d, ja_checked=%d" % (len(scope_files), strings_total, ja_checked))
w("tl pairs: ja=%d ru=%d; duplicate old keys: ja=%d ru=%d" % (
    len(pairs["japanese"]), len(pairs["russian"]),
    sum(1 for x in dup_tl if x[0] == "japanese"), sum(1 for x in dup_tl if x[0] == "russian")))
w("voice manifest rows=%d, duplicate names=%d" % (len(voice_manifest), len(manifest_dups)))
w()
w("--- missing old/new pair (lang, tag, EN, file, line) ---")
for x in missing_pair[:200]:
    w(repr(x))
w("total missing_pair=%d" % len(missing_pair))
w()
w("--- old mismatch / multi old ---")
for x in old_mismatch[:100]:
    w(repr(x))
w("total old_mismatch=%d" % len(old_mismatch))
w()
w("--- JA tl new vs script JA comment mismatch ---")
for x in ja_comment_mismatch[:200]:
    w(repr(x))
w("total ja_comment_mismatch=%d" % len(ja_comment_mismatch))
w()
w("--- JA new not found verbatim in ps2_source ---")
for x in ja_not_in_source[:250]:
    w(repr(x))
w("total ja_not_in_source=%d" % len(ja_not_in_source))
w()
w("--- voice missing in manifest ---")
for x in voice_missing[:100]:
    w(repr(x))
w("total voice_missing=%d" % len(voice_missing))
w()
w("--- voice id vs JA[voice] mismatch ---")
for x in voice_id_mismatch[:100]:
    w(repr(x))
w("total voice_id_mismatch=%d" % len(voice_id_mismatch))
w()
w("--- duplicate tags in scope ---")
for t, v in list(dup_tags.items())[:100]:
    w("%s: %s" % (t, [(x["file"], x["line"]) for x in v]))
w("total dup_tags=%d" % len(dup_tags))
w()
w("--- visible next-scene leaks ---")
for x in leaks[:100]:
    w(repr(x))
w("total leaks=%d" % len(leaks))
w()
w("--- labels per chapter (count) ---")
for ch in CHAPTERS:
    w("ch%s: %d labels" % (ch, len(scene_labels[ch])))

with io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_audit_v1.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
print("AUDIT_WRITTEN")
