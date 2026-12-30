from pathlib import Path
import os,subprocess,uuid
r=Path.cwd()
d=r/'.tmp'/('ui'+uuid.uuid4().hex[:6])
(d/'game').mkdir(parents=True)
print(d,flush=True)
t='testsuite p1ui:\n    testcase matrix:\n'
def add(s):
 global t
 t+='        '+s+'\n'
def shot(n):
 add('pause 0.6')
 add(f'$ qa_art_capture("{k}_{n}")')
add('run Language(None)')
add('skip until screen "main_menu" timeout 30.0')
import sys; mode=bool(int(sys.argv[1]))
if True:
 for lang in [(None,'russian','japanese')[int(sys.argv[2])]]:
  k=str(int(mode))+(lang or 'english')
  add(f'$ persistent.ps2_art = {mode}')
  add(f'run Language({lang!r})')
  shot('main')
  add('run Start("ch0")')
  add('skip until screen "say" timeout 40.0')
  add('$ _preferences.text_cps = 0')
  add('keysym "K_SPACE"')
  shot('say')
  for s in ['preferences','history','save','load']:
   add(f'run ShowMenu("{s}")')
   add(f'skip until screen "{s}" timeout 10.0')
   shot(s)
   add('keysym "K_ESCAPE"')
   add('skip until screen "say" timeout 10.0')
  add('run Jump("ch1_2")')
  add('advance until screen "choice" timeout 60.0')
  shot('choice')
  add('$ zero_tundele = 100')
  for l,n in [('ch13_1_map563','map'),('ch1_10','date')]:
   add(f'run Jump("{l}")')
   n_screen="portrait_choice_screen" if n=="date" else "sprite_choice_screen"
   add(f'advance until screen "{n_screen}" timeout 60.0')
   shot(n)
  add('run MainMenu(confirm=False)')
  add('skip until screen "main_menu" timeout 30.0')
add('exit')
(d/'game/p1.rpy').write_text(t)
sdk=r/'.tmp/sdk26'
with (d/'run.log').open('wb') as f:
 subprocess.run([sdk/'lib/py3-windows-x86_64/python.exe',sdk/'renpy.py',d,'test','p1ui','--savedir',d/'profile'],env=dict(os.environ,RENPY_SEARCHPATH=str(r/'RENPY_GAME/game'),SDL_AUDIODRIVER='dummy',RENPY_RENDERER='angle2',ZNT_SHOTS=str(d)),stdout=f,stderr=f,timeout=360)
