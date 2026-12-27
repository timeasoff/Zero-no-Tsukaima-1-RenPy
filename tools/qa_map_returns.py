"""Verify baseline story.trace files produced by qa_release_routes.py."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUBS = {
    24: ("ch1_3", "ch1_4"), 49: ("ch1_8", "ch1_9"),
    100: ("ch2_4_map", "ch2_4_leave"), 120: ("ch2_5_map", "ch2_5_leave"),
    157: ("ch3_2_map", "ch3_2_leave"), 178: ("ch3_map178", "ch3_6"),
    225: ("ch4_2_map", "ch4_2_leave"), 251: ("ch4_4_map", "ch4_4_leave"),
    314: ("ch5_4_map", "ch5_5"), 335: ("ch5_6_map", "ch5_7"),
    355: ("ch6_map355", "ch6_2"), 446: ("ch10_446_map", "ch10_446_leave"),
    471: ("ch11_map471", "ch11_2"), 483: ("ch11_map483", "ch11_3_scene_484"),
    563: ("ch13_1_map563", "ch13_3"), 588: ("ch14_1_map588", "ch14_1_scene_593"),
    599: ("ch14_3_map599", "ch14_3_scene_604"), 795: ("ch21_3_map795", "ch21_3_scene_800"),
    922: ("ch25_2_map922", "ch25_2_scene_927"),
}


def verify(folder):
    with (ROOT / "WORKFLOW/reports/qa/visual_edges/map_sources.csv").open(encoding="utf-8-sig") as f:
        limits = {int(r["scene"]): int(r["limit"]) for r in csv.DictReader(f)}
    assert limits.keys() == HUBS.keys()
    traces = list((folder / "baseline").glob("*/story.trace"))
    assert len(traces) == 6
    visits = {s: set() for s in HUBS}
    print("route,scene,visits,early_leave")
    for path in sorted(traces):
        events = [line.split() for line in path.read_text(encoding="utf-8").splitlines()
                  if line.startswith(("MAP ", "LABEL "))]
        for scene, (hub, end) in HUBS.items():
            idx = [i for i, e in enumerate(events) if e[:2] == ["LABEL", hub]]
            if not idx:
                continue
            info = path.parent.name, scene
            stop = next(i for i in range(idx[0]+1, len(events)) if events[i][:2] == ["LABEL", end])
            assert idx[-1] < stop and all(events[i][-1] == events[stop][-1] for i in idx), info
            seen = set()
            early = False
            for start, finish in zip(idx, idx[1:] + [stop]):
                picks = [e[1] for e in events[start+1:finish] if e[0] == "MAP"]
                if not picks:
                    assert finish == stop and len(seen) == limits[scene], info
                    continue
                assert len(picks) == 1 and len(seen) < limits[scene], info
                target = picks[0]
                if target == end:
                    assert scene in (100, 120, 157, 225, 251) and finish == stop, info
                    assert scene != 100 or seen, info
                    early = True
                    continue
                assert target not in seen and (finish != stop or scene in (24, 49)), info
                assert any(e[:2] == ["LABEL", target] for e in events[start+1:finish]), info
                seen.add(target)
            assert early or len(seen) == limits[scene], info
            visits[scene].update(seen)
            print(*info, len(seen), int(early), sep=",")
    assert all(visits.values()), visits


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
