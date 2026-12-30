"""Prepare an internal Windows QA build. Never copy player state or QA hooks."""
from pathlib import Path
import hashlib, os, shutil, subprocess, uuid, zipfile

root = Path(__file__).resolve().parents[1]
sdk = root / ".tmp/p1sdk"
work = root / ".tmp" / ("candidate-" + uuid.uuid4().hex[:8])
app = work / "ZnT1"
game = app / "game"
game.mkdir(parents=True)
print(work, flush=True)

def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

for name in ("renpy", "lib"):
    shutil.copytree(sdk/name, app/name, ignore=shutil.ignore_patterns("__pycache__", "*.log"))
for suffix in (".exe", ".py"):
    shutil.copyfile(sdk/("renpy"+suffix), app/("ZnT1"+suffix))
source = root / "RENPY_GAME/game"
allowed = {".rpy", ".png", ".webp", ".webm", ".mp3", ".ogg", ".ttf", ".ttc", ".otf", ".json"}
for base, dirs, names in os.walk(source, followlinks=True):
    dirs[:] = [n for n in dirs if n.lower() not in {"cache","saves","tests_scritps","tests",".git","__pycache__"}]
    for name in names:
        p = Path(base)/name
        if p.suffix.lower() not in allowed:
            continue
        dst = game/p.relative_to(source)
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(p,dst)
        if sha(p)!=sha(dst):
            raise ValueError(p)
env=dict(os.environ, APPDATA=str(work/"appdata"), RENPY_PATH_TO_SAVES=str(work/"local"), SDL_AUDIODRIVER="dummy")
env.pop("RENPY_SEARCHPATH",None)
with (work/"compile.log").open("wb") as stream:
    subprocess.run([app/"lib/py3-windows-x86_64/python.exe",app/"ZnT1.py",app,"compile","--savedir",work/"profile"],cwd=app,env=env,stdout=stream,stderr=-2,check=True)
archive = work/"ZnT1-0.1.2-win64-QA.zip"
with zipfile.ZipFile(archive,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=1) as z:
    for p in sorted(app.rglob("*")):
        if not p.is_file() or "__pycache__" in p.parts or p.name in {"log.txt","errors.txt","traceback.txt"}:
            continue
        z.write(p,p.relative_to(work).as_posix(),compress_type=zipfile.ZIP_STORED if p.suffix in allowed-{".rpy",".json"} else zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(archive) as z:
    if z.testzip() is not None:
        raise ValueError("CRC")
    z.extractall(work/"clean")
    with (work/"manifest.sha256").open("w",encoding="utf8") as manifest:
        for name in z.namelist():
            path=work/"clean"/name
            digest=sha(path)
            if digest!=sha(work/name):
                raise ValueError(name)
            print(digest,name,file=manifest)
print(sha(archive),archive.stat().st_size,len(z.namelist()),flush=True)
