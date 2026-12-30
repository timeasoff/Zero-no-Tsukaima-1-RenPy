"""Test REMARK in all languages. Optional argument: unpacked ZnT1 directory."""
from pathlib import Path as P
import os,uuid,subprocess,sys
root=P(__file__).resolve().parents[1]
sdk=P(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'.tmp/sdk26'
packed=(sdk/'ZnT1.py').exists()
entry=sdk/('ZnT1.py' if packed else 'renpy.py')
game=sdk/'game' if packed else root/'RENPY_GAME/game'
assert entry.is_file() and (game/'REMARK/remark.rpy').exists()
d=root/'.tmp'/('remark8'+uuid.uuid4().hex[:5])
(d/'game').mkdir(parents=True)
print(d,flush=True)
for lang in ['russian','english','japanese']:
 f=d/lang
 f.mkdir()
 t="""init python:
    config.always_shown_screens.append("rem_qa_buttons")
    def rem_qa_pick():
        i=renpy.rem_qa_request
        renpy.rem_qa_request=None
        items=renpy.get_screen("choice").scope["items"]
        print("PICK",i,[a.caption for a in items],flush=True)
        return renpy.run(items[i].action)
screen rem_qa_buttons():
    if getattr(renpy,"rem_qa_request",None) is not None and renpy.get_screen("choice"):
        timer 0.02 action Function(rem_qa_pick)
testsuite remarkqa:
    testcase play:
        skip until screen "main_menu" timeout 30.0
        run Language(%s)
        $ _preferences.skip_unseen = True
        $ _preferences.text_cps = 0
        assert eval (remark_available and not remark_missing_images)
        run Start("ch12_4")
        skip fast until screen "choice" timeout 160.0
        assert eval (len(renpy.get_screen("choice").scope["items"]) == 3)
        $ renpy.rem_qa_request=0
        $ renpy.restart_interaction()
        pause 0.35
        skip until screen "remark_title_card" timeout 20.0
        pause 0.5
        $ qa_art_capture("end")
        keysym "K_SPACE"
        pause 0.6
        $ qa_art_capture("invite")
"""%repr(None if lang=='english' else lang)
 for j,(n,i) in enumerate([(2,1),(14,0)]+[(2,0)]*13+[(14,13)]):
  t+='        skip fast until screen "choice" timeout 70.0\n        pause 0.3\n        assert eval (len(renpy.get_screen("choice").scope["items"]) == %s)\n'%n
  if j in [0,1,7,9,11]:t+='        $ qa_art_capture("menu%s")\n'%j
  t+='        $ renpy.rem_qa_request=%s\n        $ renpy.restart_interaction()\n        pause 0.35\n'%i
 t+='        skip fast until screen "main_menu" timeout 30.0\n'
 t+='        run Start("remark_numbers")\n'
 for pattern,shot in [('15,730' if lang!='russian' else '15 730','voices'),('1,031' if lang!='russian' else '1 031','branches')]:
  t+='        skip until "'+pattern+'" timeout 15.0\n        pause 0.6\n        $ qa_art_capture("'+shot+'")\n'
 t+='        skip until "201" timeout 12.0\n        pause 0.6\n        $ qa_art_capture("art")\n        skip until "42" timeout 15.0\n        pause 0.6\n        $ qa_art_capture("hits")\n'
 t+='        run Jump("remark_sprites")\n        skip until screen "remark_pair" timeout 20.0\n'
 for method in ["manual","Real-ESRGAN","Grok","Nano Banana 3"]:
  t+='        pause 0.6\n        assert screen "remark_pair"\n        $ qa_art_capture("'+method+'")\n        keysym "K_SPACE"\n'
 t+='        run Jump("remark_future")\n        skip until "Telegram" timeout 12.0\n        pause 0.6\n        $ qa_art_capture("support")\n        exit\n'
 if packed:
  t=(root/'RENPY_GAME/game/TESTS_SCRITPS/qa_artwork.rpy').read_text('utf8').split('testsuite')[0]+t
 (d/'game/test.rpy').write_text(t,'utf8')
 env=dict(os.environ,RENPY_SEARCHPATH=str(game),APPDATA=str(f/'app'),RENPY_PATH_TO_SAVES=str(f/'local'),RENPY_RENDERER='angle2',ZNT_SHOTS=str(f),SDL_AUDIODRIVER='dummy',PYTHONUTF8='1')
 with (f/'run.log').open('wb') as log:
  p=subprocess.run([sdk/'lib/py3-windows-x86_64/python.exe',entry,d,'test','remarkqa','--savedir',f/'saves'],env=env,stdout=log,stderr=-2,timeout=240)
 print(lang,p.returncode,flush=True)
 if p.returncode or 'Status: PASSED' not in (f/'run.log').read_text('utf8',errors='replace'):sys.exit(1)
