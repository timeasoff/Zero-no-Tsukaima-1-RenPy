import re,csv,collections
from pathlib import Path
here=Path(__file__).parent
game=Path('RENPY_GAME/game')
def lines(f):return f.read_text('utf-8-sig').splitlines()
def tl(lang):
    d=collections.defaultdict(set)
    for f in (game/'tl'/lang).rglob('*.rpy'):
        for a,b in re.findall(r'(?m)^\s*old "(.*)"\s*new "(.*)"',f.read_text('utf-8-sig')):d[a].add(b)
    return d
ja,ru=map(tl,['japanese','russian'])
files={f.name[8:10]:lines(f) for f in Path('SOURCE/converted_resourses/text/events_full').glob('chapter_*.txt')}
scripts={str(f):lines(f) for f in (game/'chapters').rglob('*.rpy')}
import unicodedata
def norm(t):return unicodedata.normalize('NFKC',re.sub(r'\s|\\n|\{[^}]*\}|｜','',t)).strip('()')
matches=collections.defaultdict(list)
for a,vals in ja.items():
    for b in vals:matches[norm(b)].append(a)
result=[]
stats=collections.Counter()
for i,r in enumerate(csv.DictReader((here.parent/'release_translation/ledger.csv').open(encoding='utf-8-sig'))):
    coord=r['source']+':'+r['event_line']
    raw=files[r['source']][int(r['event_line'])-1]
    txt=scripts[r['file']][int(r['line'])-1].strip()
    m=re.match(r'(\w+)\s+"(.*)"',txt)
    fields=re.findall(r'"([^"]*)"',raw)
    if not m or not fields:
        stats['parse']+=1
        if stats['parse']<4: print(coord,raw,txt)
        continue
    sp,key=m.groups()
    name,source=fields[0] if len(fields)>1 else '',fields[-1]
    if len(ja[key])!=1 or len(ru[key])!=1:
        stats['keys']+=1
        if stats['keys']<4:print(coord,txt,ja[key],ru[key])
        continue
    value=next(iter(ja[key]))
    x=norm(value).removeprefix(norm(name)+':').strip('()')
    if x==norm(source) and coord not in ['05:837','05:838','05:59']:continue
    options=[k for k in matches[norm(source)] if ru[k]==ru[key] and norm(k)==norm(key)]
    result.append([i,coord,name,sp,source,value,key,'|'.join(options[:2])])
print(stats,len(result))
def letters(s):
    return ''.join(c for c in norm(s) if c.isalnum() or c=='ー')
with (here/'lexical.csv').open('w',encoding='utf-8-sig',newline='') as f:
    csv.writer(f).writerows(row for row in result if letters(row[4])!=letters(row[5]).removeprefix(letters(row[2]) if row[5].startswith(row[2]+'：') else ''))
with (here/'pairs.csv').open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(result)
