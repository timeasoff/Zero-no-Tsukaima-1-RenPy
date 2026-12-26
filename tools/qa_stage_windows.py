"""Export PS2 stage/event cues between unique consecutive voice IDs for manual review."""
import ast
import csv
import re
from collections import defaultdict, Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]
game = root / "RENPY_GAME/game/chapters"


def rows(name):
    with (root / "WORKFLOW/references" / name).open(encoding="utf-8-sig") as src:
        yield from csv.reader(src)


def lines(path):
    return enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1)


def background(line):
    if m := re.match(r'\$ (?:fade|flash|dissolve)_fx\("([^"]+)"', line):
        return m[1]
    if m := re.match(r'call open_door\("[^"]+",\s*"(?:bg )?([^"]+)"', line):
        return m[1]
    if re.match(r'call open_door\("(?:left|right)"\)', line):
        return "black"
    if line.startswith("$ scene_fx("):
        try:
            call = ast.parse(line[2:], mode="eval").body
        except SyntaxError:
            return
        if isinstance(call, ast.Call):
            bg = next((kw.value for kw in call.keywords if kw.arg == "new_bg"), None)
            if len(call.args) > 1:
                bg = call.args[1]
            if isinstance(bg, ast.Constant) and isinstance(bg.value, str):
                return bg.value


def main():
    images = {r[0]: r[2] for r in rows("image_id_map.csv") if len(r) >= 3}
    voices = {r[0]: r[1] for r in rows("voice_id_map.csv") if len(r) >= 2}
    windows = defaultdict(list)
    for path in sorted(game.rglob("*.rpy")):
        prev = None
        for i, raw in lines(path):
            line = raw.strip()
            if line.startswith(("label ", "jump ", "return", "menu:", "if ", "else:", "elif ")):
                prev = None
            if m := re.match(r'voice "([^"]+)"', line):
                cur = voices.get(m[1])
                if prev and cur:
                    windows[prev, cur].append((f"{path.stem}:{start}-{i}", cues))
                prev, start, cues = cur, i, []
            elif prev and (name := background(line)):
                cues.append(name)

    with (root / "WORKFLOW/reports/qa/stage_windows.csv").open("w", newline="", encoding="utf8") as out:
        writer = csv.writer(out)
        writer.writerow("chapter scene line layer id name window port_order result".split())
        for path in sorted((root / "SOURCE/converted_resourses/text/events_full").glob("chapter_*.txt")):
            chapter = path.name.split("_")[1]
            if chapter == "00":
                continue
            count = Counter()
            prev = scene = None
            pending = []

            def flush(cur):
                matches = windows.get((prev, cur), [])
                where, actual = matches[0] if len(matches) == 1 else ("", [])
                names = [x[-1] for x in pending]
                result = "unanchored" if not where else "equal" if names == actual and "?" not in names else "review"
                for row in pending:
                    writer.writerow([chapter, scene, *row, where, " ".join(actual), result])
                    count[result] += 1
                pending.clear()

            for i, line in lines(path):
                if line.startswith("## SCENE"):
                    flush(None)
                    scene, prev = line.split()[2], None
                elif m := re.search(r'0x04000000 \+(\d+)', line):
                    flush(m[1])
                    prev = m[1]
                elif m := re.search(r'set\("(stage|event)".*?image = \(0x02000000 \+(\d+)', line):
                    pending.append((i, m[1], m[2], images.get(m[2], "?")))
            flush(None)
            print(chapter, dict(count))


if __name__ == "__main__":
    main()
