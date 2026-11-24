# -*- coding: utf-8 -*-
"""Scene coverage: PS2 source scenes vs port labels for chapters 2,3,10,11,14,15."""
import os, re, io

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_coverage_v1.txt")
SCENE_RE = re.compile(r'^---- SCENE (\d+) ----')
LABEL_RE = re.compile(r'^\s*label\s+([A-Za-z_][A-Za-z0-9_]*)')

chapters = [2, 3, 10, 11, 14, 15]
out = []
def w(s=""): out.append(s)

def source_chapter(ch):
    want = "CHAPTER %02d " % (ch + 1)
    d = os.path.join(ROOT, "ps2_source", "chapters")
    for n in sorted(os.listdir(d)):
        if not n.endswith(".txt"): continue
        with open(os.path.join(d, n), encoding="utf-8") as fh:
            head = fh.read(400)
        if want in head: return n
    return None

for ch in chapters:
    name = source_chapter(ch)
    w("=== project ch%d <- %s ===" % (ch, name))
    src_scenes = []
    with open(os.path.join(ROOT, "ps2_source", "chapters", name), encoding="utf-8") as fh:
        for line in fh:
            m = SCENE_RE.match(line)
            if m: src_scenes.append(int(m.group(1)))
    labels = set()
    files = []
    d = os.path.join(ROOT, "game", "chapters", str(ch))
    for n in sorted(os.listdir(d)):
        if n.endswith(".rpy"): files.append(os.path.join(d, n))
    files.append(os.path.join(ROOT, "game", "chapters", "extra", "script-ch11_extra.rpy"))
    for p in files:
        if not os.path.exists(p): continue
        with open(p, encoding="utf-8") as fh:
            for line in fh:
                m = LABEL_RE.match(line)
                if m: labels.add(m.group(1))
    # a scene is covered if label ending with scene number exists (allow suffixes)
    covered, missing = [], []
    for s in src_scenes:
        pat = re.compile(r'(?:^|_)0*%d(?:$|_)' % s)
        if any(pat.search(l) for l in labels): covered.append(s)
        else: missing.append(s)
    w("source scenes=%d, covered=%d, no label=%d" % (len(src_scenes), len(covered), len(missing)))
    w("no-label scenes: %s" % missing)
    w()

with io.open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
print("COVERAGE_WRITTEN")
