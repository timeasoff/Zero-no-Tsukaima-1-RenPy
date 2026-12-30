import csv,re,collections
from pathlib import Path
d=Path(__file__).parent
refs=collections.defaultdict(list)
for f in sorted((d.parent/'release_translation').glob('menus*.csv')):
 for r in csv.DictReader(f.open(encoding='utf-8-sig')):
  refs[r.get('source','02').zfill(2),r.get('event_line',r.get('event_line_02','')),r.get('source_JA')].append(f.stem)
counts=collections.Counter()
with (d/'events.csv').open('w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out)
 w.writerow(['chapter','line','type','JA','reports'])
 for f in sorted(Path('SOURCE/converted_resourses/text/events_full').glob('chapter_*.txt')):
  ch=f.name[8:10]
  if ch=='00':continue
  for i,s in enumerate(f.read_text('utf-8-sig').splitlines(),1):
   m=re.search(r'(selectItem|moveItem|dateItem)\("([^"]*)"',s)
   if not m:continue
   typ,j=m.groups()
   a=refs[ch,str(i),j]
   counts[typ,bool(a)]+=1
   w.writerow([ch,i,typ,j,' '.join(a)])
print(counts)
from compare import ja,ru,scripts
with (d/'gaps.csv').open('w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out)
 w.writerow(['chapter','line','JA','candidates'])
 for row in csv.DictReader((d/'events.csv').open(encoding='utf-8-sig')):
  if row['reports']:continue
  j=row['JA']
  hits=set()
  for f,lines in scripts.items():
   if Path(f).parent.name!=str(int(row['chapter'])-1):continue
   for line in lines:
    m=re.search(r'(?:^\s*"([^"]+)":|"text":\s*"([^"]+)")',line)
    if not m:continue
    k=m[1] or m[2]
    if any(j in a for a in ja[k]) and ru[k]:hits.add(k+' / '+next(iter(ru[k])))
  w.writerow([row['chapter'],row['line'],j,' | '.join(sorted(hits))])
