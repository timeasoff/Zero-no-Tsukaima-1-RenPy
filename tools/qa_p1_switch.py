"""Run from the repository root. Six isolated touch UI tests using the local SDK."""
from pathlib import Path
import os,subprocess,sys,uuid

r=Path.cwd()
d=r/'.tmp'/('actions'+uuid.uuid4().hex[:8])
(d/'game').mkdir(parents=True)
print(d,flush=True)
t="""label ui_language_probe:
    $ persistent.ps2_art = bool(int(os.environ["ART"]))
    $ _preferences.text_cps = 0
    commander "Where did the explosion happen?"
    return
testsuite actionsqa:
    testcase runprobe:
        skip until screen "main_menu" timeout 30.0
        run Language(None)
        run Start("ui_language_probe")
        skip until screen "say" timeout 30.0
        run Language('russian')
        pause 0.6
        assert "Где произошёл взрыв?"
        $ qa_art_capture("switch_russian")
        run ShowMenu("preferences")
        skip until screen "preferences" timeout 10.0
        keysym "K_ESCAPE"
        skip until screen "say" timeout 10.0
        assert "Где произошёл взрыв?"
        run Language('japanese')
        pause 0.6
        assert "どこで爆発だ！"
        $ qa_art_capture("switch_japanese")
        run ShowMenu("preferences")
        skip until screen "preferences" timeout 10.0
        keysym "K_ESCAPE"
        skip until screen "say" timeout 10.0
        assert "どこで爆発だ！"
        run Language(None)
        pause 0.6
        assert "Where did the explosion happen?"
        $ qa_art_capture("switch_None")
        run ShowMenu("preferences")
        skip until screen "preferences" timeout 10.0
        keysym "K_ESCAPE"
        skip until screen "say" timeout 10.0
        assert "Where did the explosion happen?"
        exit
"""
(d/'game/probe.rpy').write_text(t,encoding="utf8")
sdk=r/'.tmp/sdk26'
for lang in ['switch']:
 for art in ['0','1']:
  f=d/((lang or 'english')+art)
  f.mkdir()
  with (f/'run.log').open('wb') as log:
   p=subprocess.run([sdk/'lib/py3-windows-x86_64/python.exe',sdk/'renpy.py',d,'test','actionsqa','--savedir',f/'profile'],env=dict(os.environ,RENPY_SEARCHPATH=str(r/'RENPY_GAME/game'),SDL_AUDIODRIVER='dummy',RENPY_RENDERER='angle2',ZNT_SHOTS=str(f),LANGQA=lang,ART=art,RENPY_VARIANT='pc'),stdout=log,stderr=log,timeout=100)
  if p.returncode:sys.exit(1)
