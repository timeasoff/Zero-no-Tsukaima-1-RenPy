"""Run from the repository root. Six isolated touch UI tests using the local SDK."""
from pathlib import Path
import os,subprocess,sys,uuid

r=Path.cwd()
d=r/'.tmp'/('actions'+uuid.uuid4().hex[:8])
(d/'game').mkdir(parents=True)
print(d,flush=True)
t="""label probe_start:
    $ persistent.ps2_art = bool(int(os.environ["ART"]))
    $ _preferences.text_cps = 0
    $ _preferences.afm_time = 0.4
    $ _preferences.skip_unseen = True
    commander "Where did the explosion happen?"
    $ pstage = 1
    $ _preferences.afm_enable = False
    commander "Where did the explosion happen?"
    commander "Where did the explosion happen?"
    $ pstage = 2
    menu:
        "Let Louise explain":
            pass
    return
label p1stress:
    k "Well, Louise, once you set your mind on something, you forget everything else. That's no good for an operation like this. Just look at how you ended up playing the lead!{#ch18_k_021}"
    k "Apparently the Musketeers moved in right away to capture the cannons across the city, but they're so badly outmatched they can barely hold their ground.{#ch8_k_001}"
    th "……… …… …{#ch20_th_001}"
    th "Smack!!!"
    menu:
        "Maybe that's how Louise and the others were trying to cure you?{#ch3_m1322b}":
            pass
        "So what if it was luck? It all worked out, didn't it?":
            pass
        "An interactive story about the remaster ⬅️⬅️⬅️":
            pass
    return
testsuite actionsqa:
    testcase runprobe:
        skip until screen "main_menu" timeout 30.0
        run Language(os.getenv("LANGQA") or None)
        run Start("probe_start")
        skip until screen "say" timeout 30.0
        $ renpy.notify(_("Quick save complete."))
        pause 0.45
        $ qa_art_capture("notify")
        click pos (0.045, 0.08)
        pause 2.5
        assert eval (pstage == 1)
        click pos (0.045, 0.20)
        pause 1.0
        assert screen "choice"
        assert eval (pstage == 2)
        $ qa_art_capture("skip")
        run Jump("p1stress")
        pause 0.6
        $ qa_art_capture("long1")
        keysym "K_SPACE"
        pause 0.6
        $ qa_art_capture("long2")
        keysym "K_SPACE"
        pause 0.6
        $ qa_art_capture("pause")
        keysym "K_SPACE"
        pause 0.6
        $ qa_art_capture("sfx")
        keysym "K_SPACE"
        pause 0.6
        assert screen "choice"
        $ qa_art_capture("longchoice")
        exit
"""
(d/'game/probe.rpy').write_text(t,encoding="utf8")
sdk=r/'.tmp/sdk26'
for lang in ['russian','japanese','']:
 for art in ['0','1']:
  f=d/((lang or 'english')+art)
  f.mkdir()
  with (f/'run.log').open('wb') as log:
   p=subprocess.run([sdk/'lib/py3-windows-x86_64/python.exe',sdk/'renpy.py',d,'test','actionsqa','--savedir',f/'profile'],env=dict(os.environ,RENPY_SEARCHPATH=str(r/'RENPY_GAME/game'),SDL_AUDIODRIVER='dummy',RENPY_RENDERER='angle2',ZNT_SHOTS=str(f),LANGQA=lang,ART=art,RENPY_VARIANT='touch pc'),stdout=log,stderr=log,timeout=100)
  if p.returncode:sys.exit(1)
