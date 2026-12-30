"""Read-only check. PS2 fadetime=0 does not override the remaster fade-in."""
import re,csv,collections,ast,sys
from pathlib import Path
q=Path('WORKFLOW/reports/qa')
src=Path('SOURCE/converted_resourses/text')
def rows(file):
 with (q/file).open(encoding='utf-8-sig',newline='') as h:yield from csv.DictReader(h)
def lines(f):return f.read_text('utf-8-sig').splitlines()
events={p.name[8:10]:lines(p) for p in (src/'events_full').glob('chapter_*.txt')}
scripts={p.name:p for p in Path('RENPY_GAME/game/chapters').rglob('*.rpy')}
text={k:lines(p) for k,p in scripts.items()}
ledger=collections.defaultdict(list)
for r in rows('release_translation/ledger.csv'):
 ledger[r['source'],r['scene']].append((int(r['event_line']),Path(r['file']).name,int(r['line'])))
seen=set()
for r in rows('sequence/fades.csv'):
 if float(r['seconds'])==0:continue
 ch,sc,n,f,l,s=r['chapter'],r['scene'],int(r['source_line']),r['file'],int(r['nearest_line']),r['command']
 if (ch,n)==('02',925):
  f,l,s='script-ch1_3.rpy',3,'$ fade_fx("sky_night", new_music="t19", type="cg")'
 a=events[ch][n-1].split(None,1)[1]
 z=(src/'scripts'/('SCENE_'+sc+'.txt')).read_bytes().decode('cp932','replace').splitlines()
 raw=[i for i,line in enumerate(z,1) if a in line]
 a0=re.search(r'fadetime\s*=\s*(\d+)',a)
 assert a0 and int(a0.group(1))==0 and int(re.search(r'0x03000000\s*\+(\d+)',a)[1])-1==int(r['target'][1:]),(r,a)
 b=sorted(set(ledger[ch,sc]))
 prev=max((j for j in b if j[0]<n),default=None)
 nex=min((j for j in b if j[0]>n),default=None)
 bad=((prev and prev[1]==f and prev[2]>=l) or (nex and nex[1]==f and nex[2]<=l))
 current=text[f][l-1].strip()
 assert raw and (f,l) not in seen
 assert (prev and prev[1]==f) or (nex and nex[1]==f)
 assert bool(bad)==((ch,n) in [('06',3778),('06',3968),('17',80)])
 seen.add((f,l))
 pos=l
 expected=s
 if (ch,n) in [('06',3778),('06',3968)]:
  pos=l+2
  expected='$ dissolve_fx("theatre_inside", new_music="t18", restart_music=True)'
 elif (ch,n)==('17',80):
  pos=126
  expected='$ fade_fx("sky_night", type="cg", stop_music=True, new_music="t12")'
 actual=text[f][pos-1].strip()
 assert actual==expected,(f,pos,actual,expected)
 assert not (prev and prev[1]==f and prev[2]>=pos) and not (nex and nex[1]==f and nex[2]<=pos)
 call=ast.parse(actual[2:],mode="eval").body
 kw={k.arg:k.value for k in call.keywords}
 field="fadein" if call.func.id=="play_bgm" else "music_fadein"
 seconds=ast.literal_eval(kw[field]) if field in kw else 1.0
 assert seconds==float(r["seconds"])>0,(f,pos,seconds)
assert len(seen)==574
for r in rows("fade574/additional.csv"):
 assert r["remaster"].replace("\r\n","\n") in Path(r["file"]).read_text("utf8"),r
for f in (Path("RENPY_GAME/game/chapters")).rglob("*.rpy"):
 for line in lines(f):
  if line.lstrip().startswith("#"):continue
  assert not re.search(r"\b(?:music_)?fadein\s*=\s*0(?:\.0+)?\s*[,)]",line),(f,line)
  if line.strip().startswith("play music "):
   assert re.search(r"\bfadein\s+[\d.]+",line),(f,line)
assert "music_fadein=1.0" in (Path("RENPY_GAME/game/scripts/features/sf_effect.rpy")).read_text("utf8")
print("574/574 remaster fades OK, additional settings OK")
