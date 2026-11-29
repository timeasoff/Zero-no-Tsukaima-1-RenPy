"""Copy original PS2 PNGs for unmapped id(K) into SOURCE/converted_resourses/text/IMAGES/by_id/<id>.png
Mapping: decimal id from image_id_map.csv -> hex token in SCENEDAT.BIN_%08X.
"""
import csv, re, glob, os, shutil

BASE = '/workspace'
SRC = BASE + '/SOURCE/converted_resourses/text/IMAGES'
DST = BASE + '/SOURCE/converted_resourses/text/IMAGES/by_id'
os.makedirs(DST, exist_ok=True)

rows = [l for l in open(BASE+'/references/image_id_map.csv', encoding='utf-8') if not l.lstrip().startswith('#')]
reg = list(csv.DictReader(rows))
unknown = {int(x['image_id']) for x in reg
           if (x.get('image_id') or '').isdigit() and not (x.get('filename') or '').strip()}

# index all SCENEDAT PNGs by hex token
idx = {}
for f in glob.glob(SRC + '/*/SCENEDAT.BIN_*.PNG'):
    m = re.search(r'SCENEDAT\.BIN_([0-9A-F]{8})', os.path.basename(f))
    if m:
        idx.setdefault(int(m.group(1), 16), []).append(f)

copied, missing = 0, []
for n in sorted(unknown):
    hits = idx.get(n, [])
    if not hits:
        missing.append(n); continue
    # prefer bg, then cg, then chara
    order = {'bg': 0, 'cg': 1, 'chara': 2}
    hits.sort(key=lambda p: order.get(os.path.basename(os.path.dirname(p)), 9))
    shutil.copy2(hits[0], os.path.join(DST, '%d.png' % n))
    copied += 1
print('unmapped ids:', len(unknown), 'copied:', copied, 'no original:', len(missing))
print('missing sample:', missing[:20])
