"""S3 evidence: prove scene 1184 (voice 9048..9053) is ported under ch13_s_* names."""
import csv
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


src = read(os.path.join(ROOT, "ps2_source", "chapters", "chapter_14_炎の予感.txt"))
block = src.split("---- SCENE 1184 ----", 1)[1].split("---- SCENE 1185 ----", 1)[0]
ids = [int(n) for n in re.findall(r"\[voice (\d+)\]", block)]
target = [n for n in ids if 9048 <= n <= 9053]

manifest = {}
with open(os.path.join(ROOT, "references", "voice_id_map.csv"), encoding="utf-8") as f:
    for row in csv.reader(f):
        if len(row) >= 2 and row[0] and row[1].isdigit():
            manifest.setdefault(int(row[1]), []).append(row[0])

refs = {}
for base, _dirs, files in os.walk(os.path.join(ROOT, "game", "chapters")):
    for fn in files:
        if not fn.endswith(".rpy"):
            continue
        path = os.path.join(base, fn)
        rel = os.path.relpath(path, ROOT).replace("\\", "/")
        for i, line in enumerate(read(path).splitlines(), 1):
            m = re.match(r'\s*voice\s+"([^"]+)"', line)
            if m:
                refs.setdefault(m.group(1), []).append((rel, i))

print("scene 1184 [voice N] ids:", ids)
print("target 9048..9053 present in scene:", target)
for vid in target:
    names = manifest.get(vid, [])
    used = [(n, refs.get(n, [])) for n in names]
    print("id=%d manifest=%s refs=%s" % (vid, names, used))

script = read(os.path.join(ROOT, "game", "chapters", "13", "script-ch13_4.rpy"))
tags = re.findall(r'\{#(ch13_[a-z]+_\d+)\}', script)
print("script-ch13_4 tags:", len(tags), "unique:", len(set(tags)))
for lang in ("japanese", "russian"):
    tl = read(os.path.join(ROOT, "game", "tl", lang, "ch13_4_dialogs.rpy"))
    tl_old = re.findall(r'\bold "([^"]*\{#[^}]+\})"', tl)
    missing = [t for t in sorted(set(tags)) if not any(t in s for s in tl_old)]
    print("tl/%s pairs=%d missing_tags=%s" % (lang, len(tl_old), missing))

ok = all(
    any(refs.get(n) for n in manifest.get(vid, [])) for vid in target
) and len(ids) >= 6
print("VERDICT:", "PORTED / W2 FALSE POSITIVE" if ok else "MISSING")
