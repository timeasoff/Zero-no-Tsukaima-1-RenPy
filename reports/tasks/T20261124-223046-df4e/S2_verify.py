# -*- coding: utf-8 -*-
"""S2 verification: chapter_16 (project 15) scenes 628-633, voices 13053..13064."""
import os, re, json

base = r"C:\Users\user\.local\share\opencode\worktree\44cc87\jolly-knight"
out = []
def p(s=""):
    out.append(str(s))

# 1. manifest: requested voice ids -> names
ids = [13053, 13054, 13055, 13057, 13058, 13059, 13060, 13064]
csv = open(os.path.join(base, "references", "voice_id_map.csv"), encoding="utf-8").read().splitlines()
id2names = {}
for line in csv:
    if "," not in line:
        continue
    name, vid = line.split(",", 1)
    vid = vid.strip()
    if vid.isdigit():
        id2names.setdefault(int(vid), []).append(name.strip())

p("=== 1. MANIFEST (voice id -> voice_name) ===")
for vid in ids:
    p("%d -> %s" % (vid, id2names.get(vid, [])))

# 2. all script voice refs
scripts = []
for root, _dirs, files in os.walk(os.path.join(base, "game", "chapters")):
    for f in files:
        if f.endswith(".rpy"):
            scripts.append(os.path.join(root, f))
refs = {}
for path in scripts:
    for i, ln in enumerate(open(path, encoding="utf-8"), 1):
        m = re.match(r'\s*voice\s+"([^"]+)"', ln)
        if m:
            refs.setdefault(m.group(1), []).append((os.path.relpath(path, base), i))

p("")
p("=== 2. SCRIPT voice refs for mapped names ===")
for vid in ids:
    names = id2names.get(vid, [])
    for name in names:
        p("%s (id=%d): %s" % (name, vid, refs.get(name, [])))

# 3. requested 'canonical' names ch13_s_* -- are they in manifest / refs?
p("")
p("=== 3. 'canonical' names from task text ===")
for suf in ["053", "054", "055", "057", "058", "059", "060", "064"]:
    name = "ch13_s_" + suf
    # in manifest?
    in_manifest = [v for v, ns in id2names.items() if name in ns]
    p("%s: manifest_id=%s script_refs=%s" % (name, in_manifest, refs.get(name, [])))

# 4. scene labels & transitions in project 15
p("")
p("=== 4. SCENE LABELS in game/chapters/15 ===")
labels = {}
for path in scripts:
    rel = os.path.relpath(path, base)
    if not rel.replace("\\", "/").startswith("game/chapters/15/"):
        continue
    for i, ln in enumerate(open(path, encoding="utf-8"), 1):
        m = re.match(r'\s*label\s+(\S+)\s*:', ln)
        if m:
            labels[m.group(1)] = (rel, i)
for sc in range(628, 634):
    hits = [k for k in labels if "_scene_%d" % sc in k]
    p("scene %d -> %s" % (sc, [(k, labels[k]) for k in sorted(hits)]))

# 5. TL pairs for the 8 mapped names, both locales
p("")
p("=== 5. TL old/new pairs (both locales) ===")
for vid in ids:
    name = id2names.get(vid, [None])[0]
    for lang in ["japanese", "russian"]:
        tldir = os.path.join(base, "game", "tl", lang)
        found = []
        for f in os.listdir(tldir):
            if not f.endswith(".rpy"):
                continue
            txt = open(os.path.join(tldir, f), encoding="utf-8").read()
            if "{#%s}" % name in txt:
                # count old occurrences
                cnt = len(re.findall(r'old\s+"[^"]*\{#%s\}' % re.escape(name), txt))
                found.append((f, cnt))
        p("id=%d name=%s lang=%s -> %s" % (vid, name, lang, found))

# 6. [NO JA] counts in ch15 TL files
p("")
p("=== 6. [NO JA] counts in ch15 TL files ===")
for lang in ["japanese", "russian"]:
    tldir = os.path.join(base, "game", "tl", lang)
    for f in os.listdir(tldir):
        if f.startswith("ch15") and f.endswith(".rpy"):
            txt = open(os.path.join(tldir, f), encoding="utf-8").read()
            p("%s/%s: NO_JA=%d" % (lang, f, txt.count("[NO JA]")))

open(os.path.join(base, "reports", "tasks", "T20261124-223046-df4e", "S2_verify.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("verification written")
