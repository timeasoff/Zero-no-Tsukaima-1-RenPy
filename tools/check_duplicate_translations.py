#!/usr/bin/env python3
"""
Проверка дублей переводов в game/tl/{japanese,russian}/**.

ERROR:
  * один и тот же `old` встречается более одного раза (как `"…….{#id}"`);
  * одна и та же пара `old`/`new` повторяется дословно.
INFO:
  * одинаковое `new` у разных `old` — норма (разные реплики переводятся
    одинаково); выводится сводкой, но не считается ошибкой.

    python tools/check_duplicate_translations.py
"""
from __future__ import annotations

import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from output_util import ensure_safe_output, safe_print  # noqa: E402

ROOT = Path(__file__).parent.parent
TL = ROOT / "RENPY_GAME" / "game" / "tl"
REPORT = ROOT / "WORKFLOW" / "reports" / "check_duplicate_translations.md"
RE_TL = re.compile(r'^\s*(?P<kw>old|new)\s+"(?P<body>.*)"\s*$')


def main() -> int:
    ensure_safe_output()
    errors = []
    lines_out = ["# check_duplicate_translations", ""]
    total_info = 0

    for lang in ("japanese", "russian"):
        pairs = []
        for f in sorted((TL / lang).glob("*.rpy")):
            if f.name == "common.rpy":
                continue
            rel = f.relative_to(ROOT).as_posix()
            lines = f.read_text(encoding="utf-8").splitlines()
            for i, line in enumerate(lines):
                m = RE_TL.match(line)
                if m and m.group("kw") == "old" and i + 1 < len(lines):
                    n = RE_TL.match(lines[i + 1])
                    if n and n.group("kw") == "new":
                        pairs.append((rel, i + 1, m.group("body"), n.group("body")))

        by_old = defaultdict(list)
        by_pair = defaultdict(list)
        by_new = defaultdict(list)
        for rel, i, old, new in pairs:
            by_old[old].append((rel, i))
            by_pair[(old, new)].append((rel, i))
            by_new[new].append((rel, i, old))

        dup_old = {k: v for k, v in by_old.items() if len(v) > 1}
        dup_pair = {k: v for k, v in by_pair.items() if len(v) > 1}
        repeated_new = {k: v for k, v in by_new.items() if len(v) > 1}
        extra_new = sum(len(v) - 1 for v in repeated_new.values())
        total_info += extra_new

        lines_out.append("## %s" % lang)
        lines_out.append("")
        lines_out.append("Пар: %d; дублей old: %d; дублей пар: %d" %
                         (len(pairs), len(dup_old), len(dup_pair)))
        lines_out.append("Одинаковое new у разных old: %d значений, %d лишних записей (INFO)" %
                         (len(repeated_new), extra_new))
        for old, places in sorted(dup_old.items()):
            errors.append((lang, "DUP_OLD", old, places))
        for (old, new), places in sorted(dup_pair.items()):
            if old not in dup_old:
                errors.append((lang, "DUP_PAIR", "%s -> %s" % (old, new), places))
        lines_out.append("")

    lines_out.append("Ошибок: %d" % len(errors))
    for lang, kind, text, places in errors:
        locs = ", ".join("%s:%d" % p for p in places[:4])
        lines_out.append("- [%s/%s] %s — %s" % (lang, kind, locs, text[:90]))

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines_out) + "\n", encoding="utf-8")
    for ln in lines_out:
        safe_print(ln)
    safe_print("report: %s" % REPORT.as_posix())
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
