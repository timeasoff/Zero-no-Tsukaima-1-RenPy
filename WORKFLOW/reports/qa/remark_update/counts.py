"""Reproduce the counts in REMARK from the project root."""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import json
import re

game = Path('RENPY_GAME/game')
qa = Path('WORKFLOW/reports/qa')
source = Path('SOURCE/converted_resourses/text/events_full')
for kind, expected in [('cg', 201), ('bg', 94), ('chara', 365)]:
    assets = list((game/'images'/kind).rglob('*.webp'))
    assert len(assets) == len({hashlib.sha256(p.read_bytes()).digest() for p in assets}) == expected
    print(kind, len(assets))
index = json.loads((game/'ps2_images.json').read_text('utf-8-sig'))
assert 'h_moon' not in index and index['ha_moon'][0] == 'cg/ha_moon.webp'
assert all((game/'images'/p).exists() for p in index['ha_moon'])
with (qa/'sequence/voices.csv').open(encoding='utf-8-sig') as h:
    voices = {(r['source'], r['line']): r['status'] for r in csv.DictReader(h)}
assert len(voices) == 17282 and list(voices.values()).count('match') == 15730
for kind, expected in [('bgm', 32), ('sfx', 100)]:
    clips = list((game/'audio'/kind).rglob('*.ogg'))
    assert len(clips) == expected, (kind, len(clips))

# Reviewed against the Japanese dialogue. The two effects are shared by other characters.
exclude = {
    (6,5066): 'Montmorency / Guiche', (6,5311): 'Saito / Guiche',
    (7,212): 'Montmorency / Guiche', (13,1136): 'Haruna / Weatherly',
    (14,1063): 'Ball', (14,1108): 'Ball', (14,1159): 'Ball',
    (19,1143): 'Tabitha / Siesta', (19,1532): 'Saito / Louise', (23,636): 'Siesta',
}
events = Counter()
hits = []
for p in sorted(source.glob('chapter_*.txt')):
    chapter = int(p.name[8:10])
    if not chapter:
        continue
    for line, text in enumerate(p.read_text('utf-8-sig').splitlines(), 1):
        m = re.match(r'^\S+\s+(selectItem|select|moveItem|dateItem)\(', text)
        if m:
            events[m[1]] += 1
        sound = re.search(r'play = \(0x03000000 \+(62|71)\)', text)
        if 'se0' in text and sound:
            reason = exclude.get((chapter, line))
            label = 'ladle' if chapter == 23 and line in (382,454) else 'impact'
            hits.append([chapter,line,sound[1],int(not reason),reason or label])
assert events == dict(selectItem=1031,select=346,moveItem=80,dateItem=40)
assert len(hits) == 52 and sum(r[3] for r in hits) == 42
assert sum(r[3] for r in hits if r[0] in (90,91)) == 20
with (qa/'remark_update/hits.csv').open('w', encoding='utf-8-sig', newline='') as h:
    writer = csv.writer(h)
    writer.writerow(['source_chapter','events_full_line','se0','counted','context'])
    writer.writerows(hits)
print(events, 'hits 42/52')
