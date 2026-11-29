#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Match decimal-stem image placeholders (SCENEDAT.BIN_NNN...TM2_0000.webp)
to named webp assets in images/{bg,cg} by pixel mean absolute error.

Read-only analysis. Writes a UTF-8 report to
WORKFLOW/reports/image_stem_match.md and prints an ASCII summary.
Evidence: identical content + very low RGB MAE means the named asset is the
corresponding identifier. Two passes: small thumbnails for all pairs, then
full-size (resized) MAE for the best candidate only.
"""
import io
import os
import re
import sys

from PIL import Image, ImageChops, ImageStat

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME = os.path.join(ROOT, "RENPY_GAME", "game")
IMAGES = os.path.join(GAME, "images")
REPORT = os.path.join(ROOT, "WORKFLOW", "reports", "image_stem_match.md")

STEM_RE = re.compile(r"^SCENEDAT\.BIN_0*(\d+)\.TM2_0000$")
THUMB = (128, 96)
MAX_MAE = 5.0


def script_usages():
    """-> {stem_basename: count} for all non-tl .rpy under game/."""
    counts = {}
    for dirpath, _dirs, files in os.walk(GAME):
        if os.sep + "tl" + os.sep in dirpath + os.sep:
            continue
        for name in files:
            if not name.endswith(".rpy"):
                continue
            path = os.path.join(dirpath, name)
            with io.open(path, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
            for stem in re.findall(r"SCENEDAT\.BIN_0*\d+\.TM2_0000", text):
                counts[stem] = counts.get(stem, 0) + 1
    return counts


def thumb(path):
    with Image.open(path) as im:
        return im.convert("RGB").resize(THUMB, Image.BILINEAR)


def mae(a, b):
    stat = ImageStat.Stat(ImageChops.difference(a, b))
    return sum(stat.mean) / len(stat.mean)


def full_mae(a_path, b_path):
    with Image.open(a_path) as ia, Image.open(b_path) as ib:
        size = ia.size
        target = (min(ia.size[0], ib.size[0]), min(ia.size[1], ib.size[1]))
        if ia.size != target:
            ia = ia.resize(target, Image.LANCZOS)
        if ib.size != target:
            ib = ib.resize(target, Image.LANCZOS)
        return mae(ia.convert("RGB"), ib.convert("RGB")), size


def folder_matches(folder, usages):
    stems, named = {}, {}
    for name in os.listdir(folder):
        if not name.endswith(".webp"):
            continue
        base = name[:-5]
        m = STEM_RE.match(base)
        path = os.path.join(folder, name)
        if m:
            stems[int(m.group(1))] = (base, path, thumb(path))
        else:
            named[base] = (path, thumb(path))
    rows = []
    for num in sorted(stems):
        base, path, t = stems[num]
        # pass 1: top-3 candidates on thumbnails
        scored = []
        for nb, (np_, nt) in sorted(named.items()):
            scored.append((mae(t, nt), nb, np_))
        scored.sort()
        # pass 2: full-size MAE for the top two candidates (ambiguity check)
        first, size = full_mae(path, scored[0][2])
        second = full_mae(path, scored[1][2])[0] if len(scored) > 1 else None
        rows.append({
            "id": num,
            "stem": base,
            "uses": usages.get(base, 0),
            "best": scored[0][1],
            "mae": first,
            "second": scored[1][1] if len(scored) > 1 else None,
            "second_mae": second,
            "gap": (second - first) if second is not None else None,
            "size": size,
        })
    return rows


def main():
    usages = script_usages()
    rows = []
    for kind in ("bg", "cg"):
        folder = os.path.join(IMAGES, kind)
        if os.path.isdir(folder):
            for r in folder_matches(folder, usages):
                r["kind"] = kind
                rows.append(r)
    rows.sort(key=lambda r: (-r["uses"], r["kind"], r["id"]))

    strong = [r for r in rows if r["mae"] <= MAX_MAE]
    used_strong = [r for r in strong if r["uses"] > 0]

    os.makedirs(os.path.dirname(REPORT), exist_ok=True)
    with io.open(REPORT, "w", encoding="utf-8", newline="") as fh:
        fh.write("# Decimal-stem images vs named assets (pixel MAE)\n\n")
        fh.write("* threshold: full-size MAE <= %.1f\n" % MAX_MAE)
        fh.write("* gap = second-best MAE - best MAE (small gap = ambiguous)\n")
        fh.write("* stems on disk: %d; strong matches: %d; strong AND used in scripts: %d\n\n"
                 % (len(rows), len(strong), len(used_strong)))
        fh.write("## Strong matches used in scripts\n\n")
        fh.write("| id | kind | stem | name | MAE | 2nd | gap | uses |\n|---|---|---|---|---|---|---|---|\n")
        for r in used_strong:
            fh.write("| %d | %s | %s | %s | %.3f | %s (%.3f) | %.3f | %d |\n"
                     % (r["id"], r["kind"], r["stem"], r["best"], r["mae"],
                        r["second"] or "-", r["second_mae"] or 0,
                        r["gap"] or 0, r["uses"]))
        fh.write("\n## Strong matches NOT used in scripts\n\n")
        fh.write("| id | kind | stem | name | MAE |\n|---|---|---|---|---|\n")
        for r in strong:
            if r["uses"] == 0:
                fh.write("| %d | %s | %s | %s | %.3f |\n"
                         % (r["id"], r["kind"], r["stem"], r["best"], r["mae"]))
        fh.write("\n## Stems with no strong match (used in scripts)\n\n")
        fh.write("| id | kind | stem | best | MAE | uses |\n|---|---|---|---|---|---|\n")
        for r in rows:
            if r["uses"] and r not in strong:
                fh.write("| %d | %s | %s | %s | %.3f | %d |\n"
                         % (r["id"], r["kind"], r["stem"],
                            r["best"] or "-",
                            r["mae"],
                            r["uses"]))

    print("stems=%d strong=%d strong_used=%d report=%s"
          % (len(rows), len(strong), len(used_strong),
             os.path.relpath(REPORT, ROOT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
