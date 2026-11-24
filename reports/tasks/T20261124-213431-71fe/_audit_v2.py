# -*- coding: utf-8 -*-
"""V1 independent verification, corrected: new content of commit 8f6f70a in ch 2,3,10,11,14,15."""
import os, re, csv, io, subprocess, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
GAME = os.path.join(ROOT, "game")
CHAPTERS = [2, 3, 10, 11, 14, 15]
COMMIT = "8f6f70a"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_audit_v2.txt")

def rp(*p): return os.path.join(ROOT, *p)
def rel(p): return os.path.relpath(p, ROOT).replace("\\", "/")
def unesc(raw): return raw[1:-1].replace('\\"', '"').replace('\\\\', '\\')

STR = r'"(?:[^"\\]|\\.)*"'
STR_RE = re.compile(STR)
TAG_RE = re.compile(r'\{#([A-Za-z0-9_.]+)\}')
JA_RE = re.compile(r'^\s*#\s*JA\[([^\]]+)\]\s*:\s*(.*?)\s*$')
VOICEID_RE = re.compile(r'\[voice\s+(\d+)\]')
VOICE_RE = re.compile(r'^\s*voice\s+(' + STR + r')\s*$')
LABEL_RE = re.compile(r'^\s*label\s+([A-Za-z_][A-Za-z0-9_]*)\s*(?:\(|:)')
TL_OLD_RE = re.compile(r'^\s*old\s+(' + STR + r')\s*$')
TL_NEW_RE = re.compile(r'^\s*new\s+(' + STR + r')\s*$')
HUNK_RE = re.compile(r'^@@\s+-\d+(?:,\d+)?\s+\+(\d+)(?:,\d+)?\s+@@')

out = []
def w(s=""): out.append(s)

# ---- tl pairs ----
pairs = {"japanese": {}, "russian": {}}
dup_old = []
for lang in pairs:
    d = os.path.join(GAME, "tl", lang)
    for name in sorted(os.listdir(d)):
        if not name.endswith(".rpy"): continue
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
                    pairs[lang].setdefault(last_old[0], []).append((unesc(m.group(1)), rel(path), last_old[1]))
                    last_old = None
    for key, vals in pairs[lang].items():
        if len(vals) > 1:
            dup_old.append((lang, key, vals))

# ---- manifest ----
manifest = {}
with open(rp("references", "voice_id_map.csv"), encoding="utf-8", newline="") as fh:
    rd = csv.reader(fh); next(rd)
    for row in rd:
        if len(row) >= 2 and row[0].strip():
            manifest.setdefault(row[0].strip(), row[1].strip())

# ---- source corpora ----
src_chapters = {}
for folder in ("chapters", "events_full"):
    d = rp("ps2_source", folder)
    for name in os.listdir(d):
        if not name.endswith(".txt"): continue
        with open(os.path.join(d, name), encoding="utf-8") as fh:
            src_chapters[(folder, name)] = fh.read()

def norm(s): return re.sub(r'[\s\u3000/]+', '', s)

def source_for(ch):
    want = "CHAPTER %02d " % (ch + 1)
    for (folder, name), text in src_chapters.items():
        if folder == "chapters" and want in text[:300]:
            return name
    return None

src_norm = {}
for ch in CHAPTERS:
    name = source_for(ch)
    src_norm[ch] = ""
    if name:
        for (folder, fname), text in src_chapters.items():
            if fname == name:
                src_norm[ch] += norm(text)
all_src_norm = norm("".join(src_chapters.values()))

# ---- added lines from commit (path, new_lineno, text) ----
paths = []
for ch in CHAPTERS:
    d = os.path.join(GAME, "chapters", str(ch))
    paths += [rel(os.path.join(d, n)) for n in sorted(os.listdir(d)) if n.endswith(".rpy")]
paths.append("game/chapters/extra/script-ch11_extra.rpy")
proc = subprocess.run(["git", "show", "--format=", "--unified=0", COMMIT, "--"] + paths,
                      cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
added = []
cur = None
new_ln = 0
for line in proc.stdout.splitlines():
    if line.startswith("+++ b/"):
        cur = line[6:]
    elif line.startswith("@@"):
        m = HUNK_RE.match(line)
        new_ln = int(m.group(1)) if m else 0
    elif cur and line.startswith("+") and not line.startswith("+++"):
        added.append((cur, new_ln, line[1:]))
        new_ln += 1
    elif cur and line.startswith(" "):
        new_ln += 1

# ---- full file lines cache ----
filelines = {}
def lines_of(path):
    if path not in filelines:
        with open(rp(path), encoding="utf-8") as fh:
            filelines[path] = fh.read().splitlines()
    return filelines[path]

def ch_of(path):
    m = re.search(r'chapters[\\/](\d+)[\\/]', path)
    return int(m.group(1)) if m else 11

missing_pair, old_bad, ja_vs_comment, ja_vs_source, voice_bad, dup_new_tags = [], [], [], [], [], []
new_tags = {}
new_voices = []
new_labels = []
added_strings = 0

for path, ln, text in added:
    for sm in STR_RE.finditer(text):
        body = unesc(sm.group(0))
        tm = TAG_RE.search(body)
        if not tm: continue
        tag = tm.group(1)
        added_strings += 1
        rec = dict(tag=tag, text=body, file=path, line=ln, ch=ch_of(path))
        new_tags.setdefault(tag, []).append(rec)
        for lang in ("japanese", "russian"):
            vals = pairs[lang].get(body)
            if not vals:
                missing_pair.append((lang, tag, body, path, ln))
            elif len(vals) > 1:
                old_bad.append(("MULTI", lang, tag, body, path, ln, vals))
        jp = pairs["japanese"].get(body)
        # JA comment after the dialogue (within 4 lines)
        fl = lines_of(path)
        after = None
        for k in range(ln, min(ln + 4, len(fl))):
            m = JA_RE.match(fl[k])
            if m:
                after = m
                break
        if jp and after:
            ja_new = jp[0][0]
            if norm(ja_new) != norm(after.group(2)):
                ja_vs_comment.append((tag, ja_new, after.group(2), path, ln))
        if jp:
            ja_new = jp[0][0]
            n = norm(ja_new)
            if n and n not in src_norm.get(rec["ch"], "") and n not in all_src_norm:
                ja_vs_source.append((tag, ja_new, path, ln, rec["ch"]))
    m = VOICE_RE.match(text)
    if m:
        name = unesc(m.group(1))
        fl = lines_of(path)
        vid = None
        for k in range(max(0, ln - 4), ln):
            vm = VOICEID_RE.search(fl[k])
            if vm:
                vid = vm.group(1)
        got = manifest.get(name)
        new_voices.append((name, got, vid, path, ln))
        if not got or (vid and got != vid):
            voice_bad.append((name, got, vid, path, ln))
    m = LABEL_RE.match(text)
    if m:
        new_labels.append((m.group(1), path, ln))

for tag, v in new_tags.items():
    if len(v) > 1:
        dup_new_tags.append((tag, [(x["file"], x["line"], x["text"]) for x in v]))

# ---- counts per chapter/part (strings & voices) ----
counts = collections.Counter()
for ch in CHAPTERS:
    d = os.path.join(GAME, "chapters", str(ch))
    for name in sorted(os.listdir(d)):
        if not name.endswith(".rpy"): continue
        p = rel(os.path.join(d, name))
        with open(rp(p), encoding="utf-8") as fh:
            txt = fh.read()
        counts[(ch, name)] = (len(TAG_RE.findall(txt)), len(re.findall(r'^\s*voice\s+', txt, re.M)))
p = "game/chapters/extra/script-ch11_extra.rpy"
with open(rp(p), encoding="utf-8") as fh: txt = fh.read()
counts[(11, "extra/script-ch11_extra.rpy")] = (len(TAG_RE.findall(txt)), len(re.findall(r'^\s*voice\s+', txt, re.M)))

w("=== V1 CORRECTED AUDIT OF NEW CONTENT (commit %s), chapters %s ===" % (COMMIT, CHAPTERS))
w("added rpy lines=%d, added tagged strings=%d, added voice lines=%d, added labels=%d" % (len(added), added_strings, len(new_voices), len(new_labels)))
w("tl duplicate old keys: ja=%d ru=%d" % (sum(1 for x in dup_old if x[0]=='japanese'), sum(1 for x in dup_old if x[0]=='russian')))
w()
w("--- A. missing old/new pair for new EN strings ---")
for x in missing_pair[:50]: w(repr(x))
w("total=%d" % len(missing_pair))
w()
w("--- B. duplicate old key for new EN string ---")
for x in old_bad[:50]: w(repr((x[0],x[1],x[2],x[3],x[4],len(x[6]))))
w("total=%d" % len(old_bad))
w()
w("--- C. JA tl new vs script JA comment (new strings) ---")
for x in ja_vs_comment[:100]: w(repr(x))
w("total=%d" % len(ja_vs_comment))
w()
w("--- D. JA tl new not found in source (new strings) ---")
for x in ja_vs_source[:100]: w(repr(x))
w("total=%d" % len(ja_vs_source))
w()
w("--- E. new voice name/id problems ---")
for x in voice_bad[:100]: w(repr(x))
w("total=%d (checked %d new voices)" % (len(voice_bad), len(new_voices)))
w()
w("--- F. duplicate tag among added strings ---")
for x in dup_new_tags[:50]: w(repr(x))
w("total=%d" % len(dup_new_tags))
w()
w("--- G. counts (tags, voices) per file ---")
for k in sorted(counts): w("%s %s: tags=%d voices=%d" % (k[0], k[1], counts[k][0], counts[k][1]))
w()
w("--- H. added labels ---")
for x in new_labels[:200]: w(repr(x))
w("total=%d" % len(new_labels))

with io.open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
print("AUDIT_V2_WRITTEN")
