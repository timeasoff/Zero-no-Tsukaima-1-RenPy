#!/usr/bin/env python3
"""
Проверка оформления мыслей: в EN и RU не должно быть '(мысль)' или '_(мысль)_'.

Правило проекта: реплика, которая в JA-источнике стоит в скобках, оформляется
через персонажа `th` (курсив задаёт сам персонаж). Дополнительные скобки и
подчёркивания в EN/RU — двойное оформление и ошибка.

Исключение: японский `new` — канон, там скобки допустимы; запрещены только
подчёркивания '_..._'.

    python tools/check_thought_format.py [--chapter ЦЕЛЬ]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from output_util import ensure_safe_output, safe_print  # noqa: E402
from targets import resolve_target, TargetError  # noqa: E402

ROOT = Path(__file__).parent.parent
GAME = ROOT / "RENPY_GAME" / "game"
CHAPTERS = GAME / "chapters"
TL = GAME / "tl"
REPORT = ROOT / "WORKFLOW" / "reports" / "check_thought_format.md"

CODE_SPEAKERS = {
    "voice", "scene", "show", "hide", "jump", "call", "with", "define",
    "image", "transform", "play", "stop", "queue", "window", "pause",
    "python", "return", "pass", "if", "elif", "else", "while", "for",
    "translate", "camera", "at", "using", "style", "$",
}
RE_SPEAKER = re.compile(r'^\s*(?P<sp>[A-Za-z_][\w.]*)\s+"(?P<body>.*)"\s*$')
RE_BARE = re.compile(r'^\s*"(?P<body>.*)"\s*$')
RE_TL = re.compile(r'^\s*(?P<kw>old|new)\s+"(?P<body>.*)"\s*$')
RE_TAG = re.compile(r"\{#[^}]*\}")


def extract(line: str):
    s = line.strip()
    if not s or s.startswith("#"):
        return None
    m = RE_TL.match(line)
    if m:
        return m.group("kw"), m.group("body")
    m = RE_SPEAKER.match(line)
    if m:
        if m.group("sp") in CODE_SPEAKERS:
            return None
        return None, m.group("body")
    m = RE_BARE.match(line)
    if m:
        return None, m.group("body")
    return None


def bad(body: str, allow_parens: bool) -> bool:
    s = RE_TAG.sub("", body).strip()
    if s.startswith("_") and s.endswith("_") and len(s) > 2:
        return True
    if not allow_parens and s.startswith("(") and s.endswith(")") and len(s) > 2:
        return True
    return False


def main() -> int:
    ensure_safe_output()
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--chapter", help="цель по tools/targets.py")
    args = ap.parse_args()

    files = None
    if args.chapter:
        try:
            files = resolve_target(ROOT, args.chapter).files
        except TargetError as e:
            print("BAD_TARGET", e)
            return 2

    errors = []
    checked = 0

    # 1) EN: script strings
    for f in (files if files is not None else sorted(CHAPTERS.rglob("*.rpy"))):
        rel = f.relative_to(ROOT).as_posix()
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            ex = extract(line)
            if ex and ex[0] is None and ex[1] and bad(ex[1], allow_parens=False):
                errors.append((rel, i, "EN", ex[1][:90]))
            checked += 1 if ex and ex[0] is None and ex[1] else 0

    # scope for tl: old texts from selected EN files
    scope = None
    if files is not None:
        scope = set()
        for f in files:
            for line in f.read_text(encoding="utf-8").splitlines():
                ex = extract(line)
                if ex and ex[0] is None and ex[1]:
                    scope.add(ex[1])

    # 2) RU/JA: only `new` strings; JA allows parentheses
    for lang, allow_parens in (("russian", False), ("japanese", True)):
        d = TL / lang
        pending_old = None
        for f in sorted(d.glob("*.rpy")):
            if f.name == "common.rpy":
                continue
            rel = f.relative_to(ROOT).as_posix()
            lines = f.read_text(encoding="utf-8").splitlines()
            for i, line in enumerate(lines, 1):
                ex = extract(line)
                if not ex:
                    continue
                kw, body = ex
                if kw == "old":
                    pending_old = body
                    continue
                if kw == "new":
                    if scope is not None and (pending_old is None or pending_old not in scope):
                        pending_old = None
                        continue
                    pending_old = None
                    checked += 1
                    if bad(body, allow_parens=allow_parens):
                        errors.append((rel, i, lang.upper(), body[:90]))

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    out = [
        "# check_thought_format",
        "",
        "Проверено строк: %d" % checked,
        "Ошибок: %d" % len(errors),
        "",
    ]
    for rel, i, lang, body in errors:
        out.append("- [%s] %s:%d — %s" % (lang, rel, i, body))
    REPORT.write_text("\n".join(out) + "\n", encoding="utf-8")
    for ln in out:
        safe_print(ln)
    safe_print("report: %s" % REPORT.as_posix())
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
