#!/usr/bin/env python3
"""Generate i18n choice tests: each translated option must display in RU/JA, not EN.

Usage:
  python tools/qa_generate_i18n_tests.py scan   # rebuild tl map + coverage report
  python tools/qa_generate_i18n_tests.py gen    # game/qa_i18n_matrix.rpy

Falls back silently to EN when tl/old is missing — these tests catch that.
"""
import re, glob, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TLMAP = ROOT / '.tmp/renpy_qa/tl_map.json'
REG = ROOT / '.tmp/renpy_qa/choice_registry_full.json'


def parse_tl(lang):
    mp = {}
    for f in (ROOT / 'game/tl' / lang).glob('*.rpy'):
        if f.name == 'common.rpy':
            continue
        lines = f.read_text(encoding='utf-8').splitlines()
        for i, l in enumerate(lines):
            m = re.match(r'^\s*old\s+"(.*)"\s*$', l)
            if m:
                for j in range(i+1, min(i+6, len(lines))):
                    mn = re.match(r'^\s*new\s+"(.*)"\s*$', lines[j])
                    if mn:
                        mp[m.group(1)] = mn.group(1)
                        break
    return mp


def scan():
    data = {'ru': parse_tl('russian'), 'ja': parse_tl('japanese')}
    TLMAP.parent.mkdir(parents=True, exist_ok=True)
    TLMAP.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
    reg = json.loads(REG.read_text(encoding='utf-8'))
    opts = [o for e in reg for o in e['options']]
    miss = {lg: [o for o in opts if o not in data[lg]] for lg in ('ru','ja')}
    with open(ROOT / 'reports/qa/2026-11-20_i18n_coverage.md', 'w', encoding='utf-8') as f:
        f.write('# QA: покрытие перевода вариантов выбора\n\n')
        f.write(f'Всего вариантов: **{len(opts)}** (из реестра choice matrix).\n\n')
        f.write('| Язык | Переведено | Без перевода (EN-fallback) |\n|---|---|---|\n')
        for lg, name in (('ru','RU'),('ja','JA')):
            f.write(f'| {name} | {len(opts)-len(miss[lg])} | {len(miss[lg])} |\n')
        for lg, name in (('ru','RU'),('ja','JA')):
            f.write(f'\n## Без перевода ({name}) — первые 40\n\n')
            for o in miss[lg][:40]:
                f.write(f'- `{o}`\n')
    print('tl pairs:', {k: len(v) for k,v in data.items()},
          'missing:', {k: len(v) for k,v in miss.items()})


def esc(s):
    return s.replace('\\','\\\\').replace('"','\\"')


def gen():
    data = json.loads(TLMAP.read_text(encoding='utf-8'))
    reg = json.loads(REG.read_text(encoding='utf-8'))
    suites = {
        'russian': ('ru', 'russian'),
        'japanese': ('ja', 'japanese'),
    }
    for sname, (key, langid) in suites.items():
        out = [
            f'# Сгенерировано tools/qa_generate_i18n_tests.py — {sname}: перевод варианта обязан отображаться.',
            f'testsuite qa_i18n_{sname}:',
            '    setup:',
            '        skip until screen "main_menu" timeout 30.0',
            f'        run Language("{langid}")',
            '    teardown:',
            '        exit',
            '',
        ]
        n = 0
        for e in reg:
            for opt in e['options']:
                if opt not in data[key]:
                    continue  # нет перевода — в отчёте покрытия, тест не генерируем
                tr = data[key][opt]
                b = [
                    f'    testcase i18n_{n:04d}:',
                    f'        description "{e["file"]}:{e["line"]} [{sname}] {esc(tr)[:40]}"',
                    '        $ qa_reset_state()',
                    f'        run Jump("{e["label"]}")',
                ]
                for _ in range(e['ordinal'] - 1):
                    b += [
                        '        advance until screen "choice" timeout 30.0',
                        '        click pos (0.5, 0.97)',
                    ]
                b += [
                    '        advance until screen "choice" timeout 30.0',
                    f'        assert "{esc(tr)}"',
                    f'        click "{esc(tr)}"',
                    '        assert eval (not renpy.get_screen("choice"))',
                ]
                out.append('\n'.join(b) + '\n')
                n += 1
        dest = ROOT / f'game/qa_i18n_{sname}.rpy'
        dest.write_text('\n'.join(out), encoding='utf-8')
        print(sname, '->', dest.relative_to(ROOT), n, 'cases')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'scan'
    if cmd == 'scan': scan()
    elif cmd == 'gen': gen()
    else: print(__doc__)
