"""Run or verify qa_natural against an unpacked qa_candidate_win build."""
import argparse
import csv
import os
import shutil
import subprocess
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from qa_release_routes import ROOT, ROUTES, verify


def play(app, folder, route):
    hooks = folder / ("hook_" + route)
    hooks.mkdir()
    shutil.copyfile(ROOT / "RENPY_GAME/game/TESTS_SCRITPS/qa_natural.rpy", hooks / "qa_natural.rpy")
    for mode in ("baseline", "roundtrip", "restart"):
        dest = folder / mode / route
        (dest / "game").mkdir(parents=True)
        saved = folder / "roundtrip" / route if mode == "restart" else dest
        env = dict(os.environ, RENPY_SEARCHPATH=str(app / "game") + "::" + str(hooks),
                   ZNT_ROUTE=route, ZNT_TRACE=str(dest / "story.trace"), ZNT_SAVE_TEST=mode,
                   ZNT_ART="original", ZNT_EXPLORE="0", ZNT_QA_SEED="2701",
                   ZNT_SAVED_TRACE=str(saved / "story.trace"), SDL_AUDIODRIVER="dummy",
                   PYTHONUTF8="1", APPDATA=str(saved / "app"),
                   RENPY_PATH_TO_SAVES=str(saved / "local"), RENPY_RENDERER="angle2")
        with (dest / "run.log").open("wb") as stream:
            subprocess.run([app / "lib/py3-windows-x86_64/python.exe", app / "ZnT1.py",
                            dest, "test", "qa_natural", "--savedir", saved / "saves"],
                           cwd=app, env=env, stdout=stream, stderr=subprocess.STDOUT,
                           check=True, timeout=300)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--verify-only", help="Existing run subdirectory")
    args = parser.parse_args()
    base = args.candidate.resolve()
    folder = base / (args.verify_only or "qa" + uuid.uuid4().hex[:8])
    if folder.resolve().parent != base:
        parser.error("Expected a run directly inside the candidate directory")
    if not args.verify_only:
        folder.mkdir()
        print(folder, flush=True)
        with ThreadPoolExecutor(3) as pool:
            list(pool.map(lambda route: play(base / "clean/ZnT1", folder, route), ROUTES))
    rows = [verify(folder, route) for route in ROUTES]
    with (folder / "results.csv").open("w", newline="", encoding="utf8") as output:
        csv.writer(output).writerows(rows)
    print(len(rows), "routes passed")


if __name__ == "__main__":
    main()
