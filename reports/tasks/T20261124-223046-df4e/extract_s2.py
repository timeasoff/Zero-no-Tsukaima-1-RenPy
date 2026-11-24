# -*- coding: utf-8 -*-
import os, re

base = r"C:\Users\user\.local\share\opencode\worktree\44cc87\jolly-knight"
root = os.path.join(base, "ps2_source")

def find(folder, needle):
    for n in os.listdir(os.path.join(root, folder)):
        if n.startswith(needle):
            return os.path.join(root, folder, n)
    raise SystemExit("not found: " + needle)

ch = find("chapters", "chapter_16_")
ev = find("events_full", "chapter_16_")
print("CHAPTER FILE:", os.path.basename(ch).encode("unicode_escape").decode())
print("EVENTS FILE:", os.path.basename(ev).encode("unicode_escape").decode())

wanted = list(range(628, 634))
wset = set(wanted)

def extract(path, out, evfile=False):
    lines = open(path, encoding="utf-8").read().splitlines()
    buf = []
    keep = False
    cur = None
    for ln in lines:
        if evfile:
            m = re.match(r"^## SCENE (\d+)", ln)
        else:
            m = re.match(r"^---- SCENE (\d+) ----", ln)
        if m:
            cur = int(m.group(1))
            keep = cur in wset
        if keep:
            buf.append(ln)
    open(out, "w", encoding="utf-8").write("\n".join(buf) + "\n")
    print("wrote", out, "lines", len(buf))

extract(ch, os.path.join(base, "reports", "tasks", "T20261124-223046-df4e", "S2_chapter_extract.txt"))
extract(ev, os.path.join(base, "reports", "tasks", "T20261124-223046-df4e", "S2_events_extract.txt"), evfile=True)
