#!/usr/bin/env python3
"""
Многоточие в EN-базе: заменить '...' на символ '…'.

Работает по тем же правилам, что check_typography.py --lang en:
только текстовые строки реплик/мысли/выбора в game/chapters/**; код,
комментарии и JA-строки не трогаются. Одновременно синхронизируются
`old "…"` в tl/japanese и tl/russian и точные селекторы в TESTS_SCRITPS.

По умолчанию — сухой прогон: ничего не пишет, возвращает 1, если есть
что исправлять (удобно как фаза pipeline). С --apply — применяет и возвращает 0.

    python tools/fix_en_ellipsis.py [--chapter ЦЕЛЬ] [--apply]
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from output_util import ensure_safe_output, safe_print  # noqa: E402
from targets import resolve_target, TargetError  # noqa: E402

ROOT = Path(__file__).parent.parent
GAME = ROOT / "RENPY_GAME" / "game"
CHAPTERS = GAME / "chapters"
TL = GAME / "tl"
QA = GAME / "TESTS_SCRITPS"
REPORT = ROOT / "WORKFLOW" / "reports" / "fix_en_ellipsis.md"

CODE_SPEAKERS = {
    "voice", "scene", "show", "hide", "jump", "call", "with", "define",
    "image", "transform", "play", "stop", "queue", "window", "pause",
    "python", "return", "pass", "if", "elif", "else", "while", "for",
    "translate", "camera", "at", "using", "style", "$",
}
RE_SPEAKER = re.compile(r'^\s*(?P<sp>[A-Za-z_][\w.]*)\s+"(?P<body>.*)"\s*$')
RE_BARE = re.compile(r'^\s*"(?P<body>.*)"\s*$')
RE_TL = re.compile(r'^\s*(?P<kw>old|new)\s+"(?P<body>.*)"\s*$')


def extract(line: str):
    s = line.strip()
    if not s or s.startswith("#"):
        return None
    m = RE_TL.match(line)
    if m:
        return m.group("kw"), m.group("body"), "tl"
    m = RE_SPEAKER.match(line)
    if m:
        if m.group("sp") in CODE_SPEAKERS:
            return None
        return None, m.group("body"), "script"
    m = RE_BARE.match(line)
    if m:
        return None, m.group("body"), "script"
    return None


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="")


def main() -> int:
    ensure_safe_output()
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--chapter", help="цель по tools/targets.py (глава/часть/файл)")
    ap.add_argument("--apply", action="store_true", help="записать изменения")
    args = ap.parse_args()

    files = None
    if args.chapter:
        try:
            files = resolve_target(ROOT, args.chapter).files
        except TargetError as e:
            print("BAD_TARGET", e)
            return 2

    mapping: dict[str, str] = {}
    stats: Counter = Counter()
    for f in (files if files is not None else sorted(CHAPTERS.rglob("*.rpy"))):
        text = read(f)
        out = []
        changed = False
        for line in text.splitlines(keepends=True):
            ex = extract(line.rstrip("\r\n"))
            if ex and ex[2] == "script" and ex[0] is None and ex[1] and "..." in ex[1]:
                new_body = ex[1].replace("...", "…")
                nl = line.replace('"' + ex[1] + '"', '"' + new_body + '"', 1)
                if nl != line:
                    mapping[ex[1]] = new_body
                    out.append(nl)
                    stats["script_lines"] += 1
                    changed = True
                    continue
            out.append(line)
        if changed:
            stats["script_files"] += 1
            if args.apply:
                write(f, "".join(out))

    for lang in ("japanese", "russian"):
        d = TL / lang
        for f in sorted(d.glob("*.rpy")):
            if f.name == "common.rpy":
                continue
            lines = read(f).splitlines(keepends=True)
            out, changed = [], False
            for line in lines:
                m = RE_TL.match(line.rstrip("\r\n"))
                if m and m.group("kw") == "old" and m.group("body") in mapping:
                    old = m.group("body")
                    nl = line.replace('"' + old + '"', '"' + mapping[old] + '"', 1)
                    out.append(nl)
                    stats["tl_old_" + lang] += 1
                    changed = True
                    continue
                out.append(line)
            if changed:
                if args.apply:
                    write(f, "".join(out))
            stats["tl_files_" + lang] += 1 if changed else 0

    if mapping and QA.exists():
        for f in sorted(QA.glob("*.rpy")):
            text = read(f)
            orig = text
            for old, new in mapping.items():
                text = text.replace('"' + old + '"', '"' + new + '"')
            if text != orig:
                stats["qa_files"] += 1
                if args.apply:
                    write(f, text)

    total = stats["script_lines"]
    mode = "APPLIED" if args.apply else "DRY-RUN"
    lines = [
        "# fix_en_ellipsis — %s" % mode,
        "",
        "EN-строк с '...': %d в %d файлах" % (total, stats["script_files"]),
        "Уникальных EN-строк: %d" % len(mapping),
        "Обновлено old: JA=%d RU=%d" % (stats["tl_old_japanese"], stats["tl_old_russian"]),
        "QA-файлов: %d" % stats["qa_files"],
    ]
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    for ln in lines:
        safe_print(ln)
    safe_print("report: %s" % REPORT.as_posix())
    return 0 if args.apply or total == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
