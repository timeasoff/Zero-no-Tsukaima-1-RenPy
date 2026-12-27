"""Run six real Ren'Py routes with isolated slots and compare resumed traces.

Windows: python tools/qa_release_routes.py --sdk .tmp/sdk26
"""
import argparse
import ast
import csv
import os
from pathlib import Path
import subprocess
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
ROUTES = dict(louise="ch20_scene_770", kirche="ch16_1_scene_665",
              tabitha="ch28_2_scene_1008", siesta="ch24_1_scene_899",
              henrietta="ch9_scene_430", haruna="ch12_4_scene_544")


def run(sdk, folder, route, mode):
    dest = folder / mode / route
    dest.mkdir(parents=True)
    saved = folder / "roundtrip" / route if mode == "restart" else dest
    env = dict(os.environ, ZNT_ROUTE=route, ZNT_TRACE=str(dest / "story.trace"),
               ZNT_SAVE_TEST=mode, ZNT_ART="original", ZNT_EXPLORE="0",
               ZNT_SAVED_TRACE=str(saved / "story.trace"), SDL_AUDIODRIVER="dummy",
               PYTHONUTF8="1", ZNT_QA_SEED="2701")
    env.pop("ZNT_SHOTS", None)
    cmd = [sdk / "lib/py3-windows-x86_64/python.exe", sdk / "renpy.py",
           "RENPY_GAME", "test", "qa_natural", "--savedir", saved / "saves"]
    with (dest / "run.log").open("wb") as stream:
        subprocess.run(cmd, cwd=ROOT, env=env, stdout=stream, stderr=subprocess.STDOUT,
                       check=True, timeout=300)


def verify(folder, route):
    number = list(ROUTES).index(route) + 1
    traces = {}
    for mode in ("baseline", "roundtrip", "restart"):
        dest = folder / mode / route
        log = (dest / "run.log").read_text(encoding="utf8", errors="replace")
        lines = (dest / "story.trace").read_text(encoding="utf8").splitlines()
        if "Status: PASSED" not in log or f"END {number} {route}" not in lines:
            raise ValueError(f"{dest}: missing successful ending")
        labels = [line.split()[1] for line in lines if line.startswith("LABEL ")]
        if labels.count("ps2_movie_1") != 1 or ROUTES[route] not in labels:
            raise ValueError(f"{dest}: unexpected epilogue path")
        if route == "haruna":
            for scene in (1899, 1904, 1909, 1914):
                if labels[labels.index(f"ch11_x_{scene}") + 1] != "ch11_map483":
                    raise ValueError(f"{scene}: no map return")
        traces[mode] = lines
    baseline, loaded, restart = traces.values()
    for suffix in ("map", "route"):
        slot = f"qa-{route}-{suffix}"
        prefix = "SAVE " + slot + " "
        start, = [i for i, line in enumerate(loaded) if line.startswith(prefix)]
        snapshot = loaded[start][len(prefix):]
        end = loaded.index("RESUME " + slot + " " + snapshot, start + 1)
        # Drop only the discarded timeline between saving and reloading.
        loaded = loaded[:start] + loaded[end + 1:]
    events = lambda rows: [s for s in rows if s.startswith(("MENU ", "MAP ", "LIKE ", "END "))]
    if events(baseline) != events(loaded):
        raise ValueError(f"{route}: decisions or sympathy changed after load")
    ix = restart.index("RESTART " + slot + " " + snapshot)
    # A new process may roll another future tndl_pick. Compare every main
    # decision and every point change, and report optional menus separately.
    expected = events(baseline)[len(events(loaded[:start])):]
    actual = events(restart[ix + 1:])
    def main_events(rows):
        return [r for r in rows if not r.startswith("MENU game/chapters/extra/sp")]
    if main_events(actual) != main_events(expected):
        raise ValueError(f"{route}: restarted path differs")
    state = ast.literal_eval(snapshot)
    return [route, number, ROUTES[route], *state[3], state[5],
            *(sum(s.startswith(tag) for s in baseline) for tag in ("LIKE ", "MENU ", "MAP ")),
            "same" if actual == expected else "different", "PASS"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sdk", type=Path, default=ROOT / ".tmp/sdk26")
    args = parser.parse_args()
    folder = ROOT / ".tmp" / ("release-" + uuid4().hex[:12])
    folder.mkdir(parents=True)
    print(folder, flush=True)
    failures = []
    with (folder / "routes.csv").open("w", encoding="utf8", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(["route", "id", "epilogue", *ROUTES, "tundele_at_save",
                         "updates", "menus", "map_choices", "restart_random_menus", "result"])
        for route in ROUTES:
            try:
                for mode in ("baseline", "roundtrip", "restart"):
                    run(args.sdk.resolve(), folder, route, mode)
                row = verify(folder, route)
                writer.writerow(row)
                output.flush()
                print(row, flush=True)
            except (OSError, ValueError, IndexError, subprocess.SubprocessError) as error:
                failures.append(route)
                print(route, error, flush=True)
    if failures:
        raise SystemExit("Failed: " + ", ".join(failures))


if __name__ == "__main__":
    main()
