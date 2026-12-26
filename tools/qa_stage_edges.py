"""Compare voice-bounded PS2 scene paths with literal Ren'Py jumps and fallthroughs.

Read-only with respect to the game. Results describe image names, not visibility.
Dynamic dispatch, conditionals, calls other than open_door and loops are barriers.
"""
import csv
import re
from collections import Counter, defaultdict
from qa_stage_windows import background, game, lines, root, rows

OUT = root / "WORKFLOW/reports/qa/stage_edges.csv"


def source_graph(images):
    scenes = {}
    for p in sorted((root / "SOURCE/converted_resourses/text/events_full").glob("chapter_*.txt")):
        ch = p.name.split("_")[1]
        if ch == "00":
            continue
        node = None
        for i, line in lines(p):
            if line.startswith("## SCENE"):
                key = int(line.split()[2])
                if key in scenes:
                    raise ValueError(f"duplicate scene {key}")
                node = scenes[key] = (ch, [], [])
            elif node:
                _, events, edges = node
                if m := re.search(r'0x04000000 \+(\d+)', line):
                    events.append(("voice", m[1], i))
                elif m := re.search(r'set\("(stage|event)".*?image = \(0x02000000 \+(\d+)', line):
                    events.append(("image", images.get(m[2], "?" + m[2]), i))
                elif m := re.match(r'(GOTO|CHOICE)\s+\w+\(.*?0x01000000 \+(\d+)', line):
                    edges.append((int(m[2]), m[1], i))
    return scenes


def source_paths(scenes):
    def follow(path, cues, edge, steps):
        dst, kind, i = edge
        steps = steps + [f"{kind}@{i}"]
        if dst not in scenes or dst in path or len(path) >= 12:
            yield path + [dst], steps, cues, None
            return
        path = path + [dst]
        _, events, edges = scenes[dst]
        for event, val, line in events:
            if event == "voice":
                yield path, steps, cues, val
                return
            cues = cues + [(dst, line, val)]
        if not edges:
            yield path, steps, cues, None
        for nxt in edges:
            yield from follow(path, cues, nxt, steps)

    for src, (chapter, events, edges) in scenes.items():
        prev, tail = None, []
        for event, val, line in events:
            if event == "voice":
                prev, tail = val, []
            else:
                tail.append((src, line, val))
        for edge in edges:
            for path, steps, cues, cur in follow([src], tail, edge, []):
                yield chapter, path, steps, cues, prev, cur


def port_windows(voices):
    code, labels, menu_exit, prior = {}, {}, {}, {}
    for p in sorted(game.rglob("*.rpy")):
        last = None
        state = ""
        blocks = []
        for i, raw in lines(p):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            key = f"{p.stem}:{i}"
            if key in code:
                raise ValueError(key)
            if last:
                code[last][-1] = key
            if m := re.match(r'label (\w+)\s*:', line):
                if m[1] in labels:
                    raise ValueError(m[1])
                labels[m[1]] = key
            depth = len(raw) - len(raw.lstrip())
            entry = None
            while blocks and depth <= blocks[-1][0]:
                _, options, _ = blocks.pop()
                state = ""
                for option in options:
                    menu_exit[option] = key
            if line == "menu:":
                blocks.append((depth, [], state))
            elif blocks and depth == blocks[-1][0] + 4 and re.match(r'".*"\s*:', line):
                blocks[-1][1].append(key)
                entry = blocks[-1][2]
            # Only propagate a literal background along straight-line code.
            if line.startswith(("label ", "jump ", "call ", "scene ", "return")) or line.endswith(":"):
                state = ""
            if name := background(line):
                state = name
            if entry is not None:
                state = entry
            prior[key] = state
            code[key] = [line, depth, None]
            last = key

    def trace(key, path, cues, seen):
        while key and key not in seen:
            seen.add(key)
            line, indent, nxt = code[key]
            if m := re.match(r'voice "([^"]+)"', line):
                yield voices.get(m[1]), path + [key], cues
                return
            if m := re.match(r'jump (\w+)\s*(?:#.*)?$', line):
                path = path + [key + ">" + m[1]]
                key = labels.get(m[1])
                continue
            if line == "menu:":
                while nxt and code[nxt][1] > indent:
                    option, level, after = code[nxt]
                    if level == indent + 4 and re.match(r'".*"\s*:', option):
                        yield from trace(after, path + [nxt], cues, seen.copy())
                    nxt = after
                return
            if line.startswith(("if ", "elif ", "else:", "return", "jump ", "while ", "python:", "menu ", "scene ")):
                return
            if line.startswith("label "):
                path = path + [key + "=" + line.split(":")[0].split()[1]]
            if name := background(line):
                cues = cues + [name]
            elif line.startswith(("call ", "$ renpy.jump", "$ renpy.call", "$ sprite_choice(", "$ portrait_choice(")):
                return
            elif re.match(r'".*"\s*:', line):
                # Falling out of a chosen option skips all sibling options.
                nxt = menu_exit.get(key)
            key = nxt

    windows = defaultdict(list)
    for start, (line, _, nxt) in code.items():
        if m := re.match(r'voice "([^"]+)"', line):
            prev = voices.get(m[1])
            if prev:
                for cur, path, cues in trace(nxt, [start], [], set()):
                    if cur:
                        windows[prev, cur].append((" ".join(path), cues, prior[start]))
    return windows


def main():
    images = {r[0]: r[2] for r in rows("image_id_map.csv") if len(r) >= 3}
    voices = {r[0]: r[1] for r in rows("voice_id_map.csv") if len(r) >= 2}
    windows = port_windows(voices)
    scenes = source_graph(images)
    paths = list(source_paths(scenes))
    counts = Counter((a, b) for *_, a, b in paths)
    for _, events, _ in scenes.values():
        ids = [value for kind, value, _ in events if kind == "voice"]
        counts.update(zip(ids, ids[1:]))
    totals = Counter()
    with OUT.open("w", newline="", encoding="utf8") as out:
        writer = csv.writer(out)
        writer.writerow("chapter scenes edges prev next source_lines source_order port_path port_prior port_order result".split())
        for ch, path, steps, cues, prev, cur in paths:
            matches = windows.get((prev, cur), [])
            names = [name for _, _, name in cues]
            where = actual = prior = ""
            if not prev or not cur:
                result = "unbounded"
            elif not matches:
                result = "unmatched"
            elif counts[prev, cur] != 1 or len(matches) != 1:
                result = "ambiguous"
            else:
                where, order, prior = matches[0]
                actual = " ".join(order)
                result = "review" if names != order or any(n.startswith("?") for n in names) else "equal"
                if prior and names == [prior] + order and result == "review":
                    result = "possible_carry"
            writer.writerow([ch, " ".join(map(str, path)), " ".join(steps), prev, cur,
                             " ".join(f"{n}:{i}" for n, i, _ in cues), " ".join(names),
                             where, prior, actual, result])
            totals[ch, result] += 1
    print(Counter({r: sum(v for (c, k), v in totals.items() if k == r)
                   for r in sorted({k for _, k in totals})}))
    print({k: v for k, v in totals.items() if k[0] in ("03", "12")})


if __name__ == "__main__":
    main()
