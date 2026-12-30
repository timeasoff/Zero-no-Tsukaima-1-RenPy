from pathlib import Path as P
import sys,os,subprocess,uuid
root=P.cwd()
sdk=root/'.tmp/sdk26'
d=root/'.tmp'/('focus8'+uuid.uuid4().hex[:5])
(d/'game').mkdir(parents=True)
print(d,flush=True)
t=(P(__file__).parent/(sys.argv[1]+'.rpy.txt')).read_text('utf8')
(d/'game/test.rpy').write_text(t,'utf8')
env=dict(os.environ,RENPY_SEARCHPATH=str(root/'RENPY_GAME/game'),APPDATA=str(d/'app'),RENPY_PATH_TO_SAVES=str(d/'local'),RENPY_RENDERER='angle2',SDL_AUDIODRIVER='disk')
with (d/'run.log').open('wb') as log:
 p=subprocess.run([sdk/'lib/py3-windows-x86_64/python.exe',sdk/'renpy.py',d,'test','focus8','--savedir',d/'profile'],cwd=d,env=env,stdout=log,stderr=-2,timeout=170)
assert p.returncode==0 and 'Status: PASSED' in (d/'run.log').read_text('utf8',errors='replace')
