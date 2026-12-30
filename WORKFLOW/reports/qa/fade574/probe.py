from pathlib import Path
import os,subprocess,uuid
root=Path.cwd()
d=root/'.tmp'/('fade8'+uuid.uuid4().hex[:8])
(d/'game').mkdir(parents=True)
print(d,flush=True)
t='''testsuite fade8qa:
    testcase runprobe:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        $ _preferences.skip_unseen = True
        run Start("ch5_8_kirche_play")
        skip until "……… …… …" timeout 40.0
        pause 1.1
        assert eval (renpy.music.get_playing(channel="music") is None)
        assert eval (store._fx_bg_name == "black" or renpy.showing("black"))
        advance until "That was quite a passionate performance" timeout 10.0
        pause 1.1
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t18)
        run Jump("ch5_8_tabitha_play")
        skip until "……… …… …" timeout 40.0
        pause 1.1
        assert eval (renpy.music.get_playing(channel="music") is None)
        advance until "You looked like a real princess" timeout 10.0
        pause 1.1
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t18)
        run Jump("ch16_1_scene_660")
        skip until "……… …… …" timeout 40.0
        pause 1.1
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t12)
        advance until "Hehe. Time to take matters" timeout 10.0
        pause 1.1
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t12)
'''
(d/'game/test.rpy').write_text(t,'utf8')
sdk=root/'.tmp/p1sdk'
env=dict(os.environ,RENPY_SEARCHPATH=str(root/'RENPY_GAME/game'),APPDATA=str(d/'app'),RENPY_PATH_TO_SAVES=str(d/'local'),RENPY_RENDERER='angle2')
env.pop('SDL_AUDIODRIVER',None)
with (d/'run.log').open('wb') as f:
 p=subprocess.run([sdk/'lib/py3-windows-x86_64/python.exe',sdk/'renpy.py',d,'test','fade8qa','--savedir',d/'profile'],env=env,stdout=f,stderr=-2,timeout=180)
raise SystemExit(p.returncode)
