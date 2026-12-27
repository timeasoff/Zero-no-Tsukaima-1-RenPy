"""Resume trusted, pre-extra-RNG QA slots in disposable copies."""
import csv
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from uuid import uuid4
from qa_release_routes import ROOT, ROUTES

def main(source):
    source = source.resolve()
    sdk = ROOT / ".tmp/sdk26"
    dest = ROOT / ".tmp" / ("legacy-" + uuid4().hex[:10])
    dest.mkdir()
    print(dest, flush=True)
    def play(pair):
        route, slot = pair
        folder = dest / route / slot
        old = source / "roundtrip" / route
        saves = folder / "saves"
        saves.mkdir(parents=True)
        (folder/"game").mkdir()
        name = f"qa-{route}-{slot}-LT1.save"
        shutil.copy2(old / "saves" / name, saves / name)
        trace = folder / "story.trace"
        env = dict(os.environ, RENPY_SEARCHPATH=str(ROOT/"RENPY_GAME/game"), ZNT_ROUTE=route, ZNT_TRACE=str(trace),
                   ZNT_SAVE_TEST="restart", ZNT_LEGACY_SLOT=slot, ZNT_EXPLORE="0",
                   ZNT_SAVED_TRACE=str(old / "story.trace"), SDL_AUDIODRIVER="dummy",
                   PYTHONUTF8="1", ZNT_ART="original", RENPY_RENDERER="angle2")
        env.pop("ZNT_SHOTS", None)
        log = folder / "run.log"
        with log.open("wb") as stream:
            result = subprocess.run([sdk / "lib/py3-windows-x86_64/python.exe", sdk / "renpy.py",
                folder,"test","qa_natural","--savedir",saves],cwd=ROOT,env=env,
                stdout=stream,stderr=subprocess.STDOUT,timeout=240)
        lines = trace.read_text("utf8").splitlines() if trace.exists() else []
        ok = (result.returncode == 0 and "Status: PASSED" in log.read_text("utf8",errors="replace")
              and any(s.startswith(f"RESTART qa-{route}-{slot} ") for s in lines)
              and f"END {list(ROUTES).index(route)+1} {route}" in lines
              and any(s.startswith("LABEL "+ROUTES[route]+" ") for s in lines))
        return [source.name,route,slot,ROUTES[route],"PASS" if ok else "FAIL"]
    with (dest/"legacy.csv").open("w",encoding="utf8",newline="") as f, ThreadPoolExecutor(2) as pool:
        writer = csv.writer(f,lineterminator="\n")
        writer.writerow(["source","route","slot","epilogue","result"])
        results = []
        for row in pool.map(play,[(r,s) for r in ROUTES for s in ("route","map")]):
            print(row,flush=True)
            writer.writerow(row)
            f.flush()
            results.append(row[-1])
        assert results==["PASS"]*12

if __name__=="__main__":
    main(Path(sys.argv[1]))
