#!/usr/bin/env python3
"""Generate i18n tests for DIALOGUE lines, not just choices.

For each EN dialogue string with a tl old->new pair, a testcase asserts that
the translated text is actually displayed (not the English fallback).

Usage:
  python tools/qa_generate_i18n_dialogs.py scan   # coverage report
  python tools/qa_generate_i18n_dialogs.py gen    # game/qa_i18n_dialog_<lang>_ch<N>.rpy

Grouped by chapter so a chapter can be run alone:
  renpy game test qa_i18n_dialog_russian_ch1
"""
import re, glob, json, sys, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TL = ROOT / '.tmp/renpy_qa/tl_map.json'


def collect_dialogues():
    """list of {file, chapter, label, index_in_label, text} for each dialogue line."""
    out = []
    for f in sorted((ROOT / 'game/chapters').rglob('*.rpy')):
        rel = f.relative_to(ROOT / 'game').as_posix()
        ch = rel.split('/')[1].replace('.rpy','')
        label, idx = None, 0
        for ln, line in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
            m = re.match(r'^label\s+([A-Za-z0-9_]+)\s*:', line)
            if m:
                label, idx = m.group(1), 0
            dm = re.match(r'^\s*([a-zA-Z_][A-Za-z0-9_]*)\s+"([^"]*)"\s*$', line)
            if dm and label:
                text = re.sub(r'\{#.*?\}', '', dm.group(2)).strip()
                if text:
                    idx += 1
                    out.append(dict(file=rel, chapter=ch, label=label,
                                    index=idx, line=ln, text=text))
    return out


def esc(s):
    return s.replace('\\', '\\\\').replace('"', '\\"')


def scan():
    data = json.loads(TL.read_text(encoding='utf-8'))
    dlgs = collect_dialogues()
    per = collections.Counter(d['chapter'] for d in dlgs)
    lines = [
        '# QA: покрытие перевода диалогов (все реплики сценария, не только выборы).',
        f'Всего диалоговых строк: **{len(dlgs)}**.\n',
        '| Язык | С парой tl | Без пары (EN-fallback) |\n|---|---|---|\n',
    ]
    for lg, name in (('ru','RU'),('ja','JA')):
        have = sum(1 for d in dlgs if d['text'] in data[lg])
        lines.append(f'| {name} | {have} | {len(dlgs)-have} |\n')
    lines.append('\n## По главам (RU)\n\n| глава | строк | с парой |\n|---|---|---|\n')
    for ch in sorted(per, key=lambda x: (not x.isdigit(), int(x) if x.isdigit() else 999)):
        cd = [d for d in dlgs if d['chapter'] == ch]
        have = sum(1 for d in cd if d['text'] in data['ru'])
        lines.append(f'| {ch} | {len(cd)} | {have} |\n')
    (ROOT/'reports/qa/2026-11-20_i18n_dialog_coverage.md').write_text(''.join(lines), encoding='utf-8')
    print('dialogues', len(dlgs), 'translated',
          {lg: sum(1 for d in dlgs if d['text'] in data[lg]) for lg in ('ru','ja')})


def gen(lang):
    key = {'russian':'ru','japanese':'ja'}[lang]
    data = json.loads(TL.read_text(encoding='utf-8'))[key]
    dlgs = [d for d in collect_dialogues() if d['text'] in data]
    by_ch = collections.defaultdict(list)
    for d in dlgs:
        by_ch[d['chapter']].append(d)
    for ch, items in by_ch.items():
        suite = f'qa_i18n_dialog_{lang}_ch{ch}'
        out = [
            f'# Сгенерировано tools/qa_generate_i18n_dialogs.py — {lang}, глава {ch}.',
            f'testsuite {suite}:',
            '    setup:',
            '        skip until screen "main_menu" timeout 30.0',
            f'        run Language("{lang}")',
            '    teardown:',
            '        exit',
            '',
        ]
        for n, d in enumerate(items):
            tr = data[d['text']]
            out += [
                f'    testcase d_{n:04d}:',
                f'        description "{d["file"]}:{d["line"]} {esc(tr)[:44]}"',
                '        $ qa_reset_state()',
                f'        run Jump("{d["label"]}")',
                f'        advance until "{esc(tr)}" timeout 60.0',
                f'        assert "{esc(tr)}"',
            ]
        dest = ROOT / f'game/qa_i18n_dialog_{lang}_ch{ch}.rpy'
        dest.write_text('\n'.join(out)+'\n', encoding='utf-8')
    print(lang, 'chapters', len(by_ch), 'cases', len(dlgs))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'scan'
    if cmd == 'scan': scan()
    elif cmd == 'gen':
        gen('russian'); gen('japanese')
    else: print(__doc__)
