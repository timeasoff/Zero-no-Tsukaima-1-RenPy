#!/usr/bin/env python3
"""
check_thought_format.py -- проверка оформления мыслей.

Скрипт 2 из набора механических проверок.

Правило: мысль, которая в JA-источнике взята в скобки, оформляется как
отдельная реплика `th` (курсив задаётся самим персонажем), без скобок и без
подчёркиваний `_..._` в EN/RU. В JA `new` скобки допустимы (канон), но
подчёркивания недопустимы нигде.

Проверяются:
  * EN-строки реплик в RENPY_GAME/game/chapters/** (с --chapter -- только цель);
  * `new` в tl/russian (все файлы, кроме common.rpy);
  * `new` в tl/japanese — только подчёркивания (скобки разрешены).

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
TAG = re.compile(r"\{#[^}]*\}")


def read_text(p: Path) -> str:
    return p.read_bytes().decode("utf-8")


def violations(body: str, allow_parens: bool) -> list[str]:
    text = TAG.sub("", body).strip()
    out = []
    if (text.startswith("_(") and text.endswith(")_")) or (
            text.startswith("_") and text.endswith("_") and
            "(" in text and ")" in text):
        out.append("UNDERSCORE_WRAPPED")
    if not allow_parens and text.startswith("(") and text.endswith(")"):
        out.append("PAREN_WRAPPED")
    return out


def main() -> int:
    ensure_safe_output()
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--chapter", help="цель (см. tools/targets.py); по умолчанию все главы")
    args = ap.parse_args()

    errors: list[str] = []
    checked = 0

    # EN dialogue
    try:
        files = resolve_target(ROOT, args.chapter).files if args.chapter else sorted(CHAPTERS.rglob("*.rpy"))
    except TargetError as e:
        safe_print("BAD_TARGET: %s" % e)
        return 2
    for p in files:
        rel = p.relative_to(ROOT).as_posix()
        for i, ln in enumerate(read_text(p).split("\n"), 1):
            m = RE_SPEAKER.match(ln)
            if m and m.group("sp") in CODE_SPEAKERS:
                continue
            body = m.group("body") if m else (RE_BARE.match(ln).group("body") if RE_BARE.match(ln) else None)
            if body is None:
                continue
            checked += 1
            for v in violations(body, allow_parens=False):
                errors.append("[%s] %s:%d EN %s: %s" % (v, rel, i, body[:70]))

    # RU and JA translations
    for lang, allow_parens in (("russian", False), ("japanese", True)):
        for p in sorted((TL / lang).glob("*.rpy")):
            if p.name == "common.rpy":
                continue
            rel = p.relative_to(ROOT).as_posix()
            for i, ln in enumerate(read_text(p).split("\n"), 1):
                m = RE_TL.match(ln)
                if not m or m.group("kw") != "new":
                    continue
                checked += 1
                for v in violations(m.group("body"), allow_parens=allow_parens):
                    errors.append("[%s] %s:%d %s: %s" % (v, rel, i, lang.upper(), m.group("body")[:70]))

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Формат мыслей", "",
        "checked=%d errors=%d" % (checked, len(errors)), "",
    ] + errors
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    safe_print("checked=%d errors=%d report=%s" % (checked, len(errors), REPORT.relative_to(ROOT)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
