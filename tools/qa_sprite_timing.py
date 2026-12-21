"""Read-only comparison of visible sprites at adjacent PS2 and Ren'Py voice cues."""
import argparse
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / 'RENPY_GAME/game'
REF = ROOT / 'WORKFLOW/references'


def norm(s):
    return re.sub(r'\{[^}]*\}|[\s/「」『』（）…。、！？!?\\"]', '', s)


def tables():
    sprites = {int(row['id']): row['image'] for row in csv.DictReader(
        (REF / 'ps2_images.csv').read_text('utf-8-sig').splitlines()) if row['kind'] == 'chara'}
    voices = {}
    for line in (REF / 'voice_id_map.csv').read_text('utf-8-sig').splitlines():
        m = re.match(r'([^#,]+),(\d+)', line)
        if m:
            voices[m[1]] = int(m[2])
    translations = {}
    for p in (GAME / 'tl/japanese').glob('*.rpy'):
        translations.update(re.findall(r'(?m)^\s*old "(.*)"\s+new "(.*)"', p.read_text('utf-8-sig')))
    return sprites, voices, translations


def source(n, sprites):
    path = next((ROOT / 'SOURCE/converted_resourses/text/chapters').glob(f'chapter_{n+1:02d}_*.txt'))
    records, by_id, by_text = [], defaultdict(list), defaultdict(list)
    layers, text, scene = {}, '', None
    for ln, line in enumerate(path.read_text('utf-8-sig').splitlines(), 1):
        if m := re.match(r'---- SCENE (\d+)', line):
            scene = int(m[1])
            layers, text = {}, ''
        # The PS2 text export calls lay0 LAYER even for Tabitha sprites.
        if m := re.search(r'\[(?:SPRITE|LAYER)\s+(lay\d+)\s+(.*)', line):
            layer, args = m.groups()
            if 'hide' in args:
                layers.pop(layer, None)
            elif img := re.search(r'image=\+(\d+)', args):
                num = int(img[1])
                layers[layer] = sprites.get(num) or sprites.get(num-1) or f'?{num}'
        if '：' in line and not line.startswith('  ['):
            text = line.partition('：')[2]
        elif not line.startswith('  ['):
            text += line
        if m := re.search(r'\[voice (\d+)\]', line):
            by_id[int(m[1])].append(len(records))
            by_text[norm(text.split('[voice')[0])].append(len(records))
            records.append((scene, ln, set(layers.values())))
            text = ''
    return records, by_id, by_text


def script(path, voices, translations, by_id, by_text, stats):
    lines = path.read_text('utf-8-sig').splitlines()
    state, group, last = None, 0, None
    for ln, line in enumerate(lines, 1):
        code = line.strip()
        if not code or code.startswith('#'):
            continue
        if re.match(r'(label |jump |return|menu:|if |elif |else:|scene )', code):
            group += 1
            state = None
        if 'show_sprites(' in code or 'sprites=' in code:
            arg = re.split(r'show_sprites\(|sprites=', code)[-1].split('#')[0]
            state = set(re.findall(r'["\x27]([a-z]+(?: \d+)?(?: (?:angry|shy|sad|happy))?)["\x27]', arg))
            state -= {'left', 'right', 'center', 'normal', 'big', 'tall', 'fade', 'dissolve'}
            last = ln
        elif re.search(r'\b(?:fade|flash|dissolve)_fx\(', code):
            state = None
            group += 1
        if not (m := re.match(r'voice "([^"]+)"', code)):
            continue
        stats['voices'] += 1
        candidates = by_id.get(voices.get(m[1]), [])
        if len(candidates) != 1:
            say = next((re.match(r'^\s*\w+ "(.*)"', s) for s in lines[ln:ln+4]
                        if re.match(r'^\s*\w+ "(.*)"', s)), None)
            ja = norm(translations.get(say[1], '')) if say else ''
            candidates = by_text.get(ja, []) if ja else []
        if len(candidates) != 1:
            group += 1
            continue
        stats['aligned'] += 1
        if state is not None:
            yield group, candidates[0], ln, m[1], last, state


def audit(n, data, broad=False):
    records, by_id, by_text = source(n, data[0])
    stats = Counter()
    for p in sorted((GAME / 'chapters' / str(n)).glob('*.rpy')):
        cues = list(script(p, *data[1:], by_id, by_text, stats))
        for j, (group, i, ln, name, last, state) in enumerate(cues):
            scene, src, expected = records[i]
            if state == expected:
                stats['exact'] += 1
                continue
            stats['different'] += 1
            if not broad:
                # Require agreement on both sides of the mismatched cue.
                if not 0 < j < len(cues)-1 or not 0 < i < len(records)-1:
                    continue
                if any(tag.startswith('?') for tag in expected):
                    continue
                if any(cues[j+k][:2] != (group, i+k) or records[i+k][0] != scene
                       or cues[j+k][-1] != records[i+k][2] for k in (-1, 1)):
                    continue
            for step in (1, -1):
                if not 0 <= j+step < len(cues) or cues[j+step][:2] != (group, i+step):
                    continue
                other, _, adjacent = records[i+step]
                if other != scene:
                    continue
                delta = state ^ expected
                if adjacent == state or (broad and delta & (adjacent ^ expected)):
                    status = 'EARLY' if step == 1 else 'LATE'
                    print(p.stem, ln, name, last, scene, src, status, sorted(state-expected), sorted(expected-state))
                    stats[status] += 1
                    if not broad:
                        break
    print(n, dict(stats))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--broad', action='store_true', help='Include partial matches and multi-cue differences')
    parser.add_argument('chapters', nargs='*', type=int, default=list(range(29)))
    args = parser.parse_args()
    data = tables()
    for n in args.chapters:
        audit(n, data, args.broad)
