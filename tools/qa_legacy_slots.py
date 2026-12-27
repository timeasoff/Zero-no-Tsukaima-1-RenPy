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

def main(source, progress=False):
    source = source.resolve()
    sdk = ROOT / ".tmp/sdk26"
    dest = ROOT / ".tmp" / ("legacy-" + uuid4().hex[:10])
    dest.mkdir()
    print(dest, flush=True)
    cleared = ""
    def play(pair):
        route, slot = pair
        folder = dest / route / (slot + "-repeat" if len(cleared) == 6 else slot)
        old = source / "roundtrip" / route
        saves = (dest if progress else folder) / "saves"
        saves.mkdir(parents=True, exist_ok=progress)
        (folder/"game").mkdir(parents=True)
        name = f"qa-{route}-{slot}-LT1.save"
        shutil.copy2(old / "saves" / name, saves / name)
        trace = folder / "story.trace"
        env = dict(os.environ, RENPY_SEARCHPATH=str(ROOT/"RENPY_GAME/game"), ZNT_ROUTE=route, ZNT_TRACE=str(trace),
                   ZNT_SAVE_TEST="restart", ZNT_LEGACY_SLOT=slot, ZNT_EXPLORE="0",
                   ZNT_SAVED_TRACE=str(old / "story.trace"), SDL_AUDIODRIVER="dummy",
                   PYTHONUTF8="1", ZNT_ART="original", RENPY_RENDERER="angle2")
        env.pop("ZNT_SHOTS", None)
        if progress:
            env["ZNT_CLEAR_BEFORE"] = cleared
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
        if progress:
            # One profile, six endings, then replay the first from an old slot.
            rows = (play((r, "route")) for r in [*ROUTES, next(iter(ROUTES))])
        else:
            rows = pool.map(play,[(r,s) for r in ROUTES for s in ("route","map")])
        for row in rows:
            print(row,flush=True)
            writer.writerow(row)
            f.flush()
            results.append(row[-1])
            if progress:
                assert row[-1] == "PASS"
                cleared += str(list(ROUTES).index(row[1])+1)
        assert results==["PASS"]*(7 if progress else 12)

if __name__=="__main__":
    main(Path(sys.argv[1]), "--progress" in sys.argv[2:])
