#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply pixel-verified decimal-stem -> named image pairs to project refs.

Reads WORKFLOW/reports/image_stem_match.md (produced by match_image_stems.py),
then:
  1. fills filename/notes for those ids in references/image_id_map.csv;
  2. adds missing `image bg/cg <name>` definitions to game/definitions.rpy.

Does NOT touch scripts: run tools/replace_bg_placeholders.py --apply after this.
Dry-run by default; --apply writes.
"""
import argparse
import csv
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = os.path.join(ROOT, "WORKFLOW", "references", "image_id_map.csv")
DEFS = os.path.join(ROOT, "RENPY_GAME", "game", "definitions.rpy")
REPORT = os.path.join(ROOT, "WORKFLOW", "reports", "image_stem_match.md")
TODAY = "2026-11-30"


def read_pairs():
    """-> {int(id): dict} from the strong-used table of the report."""
    with io.open(REPORT, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    try:
        start = lines.index("## Strong matches used in scripts") + 1
        end = lines.index("## Strong matches NOT used in scripts")
    except ValueError:
        return {}
    pairs = {}
    for line in lines[start:end]:
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 8 or not cells[0].isdigit():
            continue
        num = int(cells[0])
        try:
            mae = float(cells[4])
            gap = float(re.search(r"[0-9.]+", cells[6]).group(0)) if cells[6] else 0.0
            uses = int(cells[7])
        except (ValueError, AttributeError):
            continue
        pairs[num] = {
            "kind": cells[1],
            "stem": cells[2],
            "name": cells[3],
            "mae": mae,
            "gap": gap,
            "uses": uses,
        }
    return pairs


def csv_line(fields):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="").writerow(fields)
    return buf.getvalue()


def update_map(pairs, apply):
    with io.open(MAP, encoding="utf-8") as fh:
        lines = fh.read().splitlines(keepends=True)
    changed = 0
    out = []
    for line in lines:
        bare = line.rstrip("\r\n")
        m = re.match(r"^(\d+),", bare)
        if not m or int(m.group(1)) not in pairs:
            out.append(line)
            continue
        num = int(m.group(1))
        fields = next(csv.reader([bare]))
        if len(fields) < 7:
            out.append(line)
            continue
        p = pairs[num]
        evidence = ("пиксельная сверка %s: %s = %s/%s.webp (MAE %.3f, gap %.3f, uses %d)"
                    % (TODAY, p["stem"], p["kind"], p["name"],
                       p["mae"], p["gap"], p["uses"]))
        if p["gap"] < 0.5:
            evidence += "; PROVISIONAL (похожие варианты, gap < 0.5)"
        fields[2] = p["name"]
        fields[4] = evidence
        newline = "\r\n" if line.endswith("\r\n") else "\n"
        out.append(csv_line(fields) + newline)
        changed += 1
    if apply:
        with io.open(MAP, "w", encoding="utf-8", newline="") as fh:
            fh.write("".join(out))
    return changed


def update_defs(pairs, apply):
    with io.open(DEFS, encoding="utf-8", newline="") as fh:
        text = fh.read()
    defined = set()
    for m in re.finditer(r"^image\s+(?:bg\s+|cg\s+)?(\S+)\s*=", text, re.M):
        defined.add(m.group(1))
    missing = []
    for num in sorted(pairs):
        p = pairs[num]
        if p["name"] not in defined:
            missing.append((num, p["kind"], p["name"]))
    if missing and apply:
        block = ["", "# ==== pixel-verified decimal-stem assets (%s) ====" % TODAY]
        for _num, kind, name in missing:
            block.append('image %s %s = "%s/%s.webp"' % (kind, name, kind, name))
        text = text.rstrip() + "\n" + "\n".join(block) + "\n"
        with io.open(DEFS, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
    return missing


def clean_comments(pairs, apply):
    """Drop stale 'заглушка' wording in comment lines that now name an asset."""
    names = [p["name"] for p in pairs.values()]
    pattern = re.compile(r"заглушк(?:а|и|ой|ами)\s*", re.I)
    files, lines = 0, 0
    for dirpath, _dirs, filenames in os.walk(os.path.join(ROOT, "RENPY_GAME", "game")):
        if os.sep + "tl" + os.sep in dirpath + os.sep:
            continue
        for name in filenames:
            if not name.endswith(".rpy"):
                continue
            path = os.path.join(dirpath, name)
            with io.open(path, encoding="utf-8", newline="") as fh:
                text = fh.read()
            out, hit = [], False
            for line in text.splitlines(keepends=True):
                body = line.rstrip("\r\n")
                if (body.strip().startswith("#")
                        and pattern.search(body)
                        and any(re.search(r"\b" + re.escape(n) + r"\b", body)
                                for n in names)):
                    new = pattern.sub("", body)
                    new = re.sub(r"\s{2,}", " ", new).replace("( ", "(")
                    if new != body:
                        line = new + line[len(body):]
                        hit = True
                out.append(line)
            if hit:
                files += 1
                lines += 1
                if apply:
                    with io.open(path, "w", encoding="utf-8", newline="") as fh:
                        fh.write("".join(out))
    return files, lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--clean-comments", action="store_true",
                    help="fix stale 'заглушка' wording in comments")
    args = ap.parse_args()
    pairs = read_pairs()
    if not pairs:
        print("ERROR: no pairs in report: %s" % REPORT)
        return 1
    changed = update_map(pairs, args.apply)
    missing = update_defs(pairs, args.apply)
    print("%s pairs=%d map_rows=%d new_defs=%d"
          % ("APPLY" if args.apply else "DRY", len(pairs), changed, len(missing)))
    if args.clean_comments:
        files, lines = clean_comments(pairs, args.apply)
        print("comments: files=%d lines=%d" % (files, lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
