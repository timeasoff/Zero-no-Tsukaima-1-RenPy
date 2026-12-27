"""Four SDK tests and three normal launches using disposable profiles."""
from pathlib import Path
from uuid import uuid4
import os
import shutil
import subprocess

root = Path(__file__).resolve().parents[1]
sdk = root / ".tmp/sdk26"
folder = root / ".tmp" / ("persist-" + uuid4().hex[:10])
(folder / "game").mkdir(parents=True)
print(folder, flush=True)
(folder/"profile").mkdir()
slot = "qa-louise-map-LT1.save"
shutil.copy2(root/".tmp/release-558976664d3a/roundtrip/louise/saves"/slot, folder/"profile"/slot)
for mode, minimum in (("write",17),("read",13),("ja",11),("en",16)):
    env = dict(os.environ,RENPY_SEARCHPATH=str(root/"RENPY_GAME/game"),
               ZNT_PERSIST_TEST=mode, ZNT_PROFILE=str(folder), SDL_AUDIODRIVER="dummy", PYTHONUTF8="1", RENPY_RENDERER="angle2")
    log = folder / (mode+".log")
    with log.open("wb") as stream:
        proc = subprocess.run([sdk/"lib/py3-windows-x86_64/python.exe",sdk/"renpy.py",
            folder,"test","qa_persistence","--savedir",folder/"profile"],cwd=root,env=env,
            stdout=stream,stderr=subprocess.STDOUT,timeout=140)
    lines = log.read_text("utf8",errors="replace")
    print(mode, [s for s in lines.splitlines() if "Assertions" in s or "Error:" in s or "INITIAL" in s][:3])
    assert proc.returncode==0 and "Status: PASSED" in lines and int(next(
        line for line in lines.splitlines() if "Assertions" in line).split(":")[1].split("|")[0]) >= minimum

# SDK test mode requests a fixed window. Exercise the display preference
# under the normal renderer, in a separate disposable game.
display = folder / "display"
(display / "game").mkdir(parents=True)
(display / "game/display_probe.rpy").write_text("""
init 999 python:
    config.always_shown_screens.append("qa_display_probe")
    def qa_display_check(expected):
        actual = _preferences.fullscreen
        print("DISPLAY", expected, actual, flush=True)
        if actual != expected:
            renpy.quit(status=1)
        renpy.save_persistent()
        renpy.quit()

screen qa_display_probe():
    if renpy.get_screen("main_menu"):
        if os.environ["QA_DISPLAY"] == "set":
            timer 0.3 action Preference("display", "fullscreen")
            timer 2.0 action Function(qa_display_check, True)
        elif os.environ["QA_DISPLAY"] == "restore":
            timer 0.3 action Function(qa_verify_fullscreen)
            timer 1.0 action Preference("display", "window")
            timer 2.5 action Function(qa_display_check, False)
        else:
            timer 0.5 action Function(qa_display_check, False)

init python:
    def qa_verify_fullscreen():
        print("RESTORED", _preferences.fullscreen, flush=True)
        if not _preferences.fullscreen:
            renpy.quit(status=1)
""", encoding="utf8")
for mode in ("set","restore","window"):
    log = display / (mode+".log")
    env.pop("ZNT_PERSIST_TEST", None)
    env["QA_DISPLAY"] = mode
    env["RENPY_SKIP_SPLASHSCREEN"] = "1"
    with log.open("wb") as stream:
        proc = subprocess.run([sdk/"lib/py3-windows-x86_64/python.exe",sdk/"renpy.py",
            display,"--savedir",display/"profile"],cwd=root,env=env,
            stdout=stream,stderr=subprocess.STDOUT,timeout=80)
    lines = log.read_text("utf8",errors="replace")
    expected = mode == "set"
    print(mode, lines[-180:],flush=True)
    assert proc.returncode == 0 and f"DISPLAY {expected} {expected}" in lines
    assert mode != "restore" or "RESTORED True" in lines
