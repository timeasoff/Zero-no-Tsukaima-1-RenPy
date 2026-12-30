"""Run from the ZnT1 root. Recheck PS2 events, map destinations and SE1 spans."""

import re, csv, collections
from pathlib import Path as P

S = P("SOURCE/converted_resourses/text/scripts")
O = P("WORKFLOW/reports/qa/release_audio")
read = lambda n: list(csv.DictReader((O / (n + ".csv")).open(encoding="utf-8-sig")))
target = [r for r in read("indirect") if r["source_state"] == "unknown"]
raw = {
    int(f.stem.split("_")[1]): f.read_text("cp932", errors="replace")
    for f in S.glob("SCENE_*.txt")
}
chap = P("RENPY_GAME/game/chapters")


edges2 = collections.defaultdict(list)
for i, src in raw.items():
    for l in src.splitlines():
        for k in re.findall(r"0x01000000 \+(\d+)", l):
            edges2[int(k)].append((i, l))


def seprior(i, until="", seen=()):
    if i in seen:
        return {"cycle" + str(i)}
    text = raw[i].split(until)[0] if until else raw[i]
    text = re.sub(r"if\s*\(isJump\(\)\)\s*\{.*?\n\}", "", text, flags=re.S)
    r = [l for l in text.splitlines() if l.startswith(("reset(", 'set("se1"'))]
    if r:
        l = r[-1]
        return {
            str(i)
            + ("reset" if l.startswith("reset") else "stop" if "stop" in l else "PLAY")
        }
    return (
        set.union(*(seprior(a, b, seen + (i,)) for a, b in edges2[i]))
        if edges2[i]
        else {"root" + str(i)}
    )


files = {f.name: f.read_text("utf-8-sig").splitlines() for f in chap.rglob("*.rpy")}
ports = collections.defaultdict(list)
talk = read("talk")
for r in talk:
    if r["name"]:
        ports[int(r["scene"])].append((P(r["file"]).name, r["name"]))


def anchor(i):
    seq = [i] + [a for a, b in edges2[i]]
    for j in seq:
        if ports[j]:
            f, name = ports[j][-1]
            li = next(
                k for k, l in enumerate(files[f], 1) if ('voice "' + name + '"') in l
            )
            return f, li
    return "", 0


labels = {
    m[1]: (f, k + 1)
    for f, a in files.items()
    for k, l in enumerate(a)
    if (m := re.match(r"label (\w+)", l))
}
starts = [
    (f, k)
    for f, a in files.items()
    for k, l in enumerate(a)
    if l.strip().startswith(("$ ps2_ambience", "play se1"))
]


def walk(f, k, path=()):
    for j in range(k, len(files[f])):
        c = files[f][j].strip()
        if c.startswith("stop se1"):
            yield f, j + 1, "STOP"
            return
        if (f, j) in path:
            yield f, j + 1, "cycle"
            return
        if c.startswith(
            (
                "jump ",
                "return",
                "call ",
                "$ renpy.jump",
                "$ portrait_",
                "$ sprite_choice",
            )
        ):
            if c.startswith("jump ") and c.split()[1] in labels:
                yield from walk(*labels[c.split()[1]], path + ((f, j),))
            else:
                yield f, j + 1, c
            if files[f][j].startswith("    ") and not files[f][j].startswith("     "):
                return
    yield f, j, "eof"


def goto(i):
    return int(re.search(r"next\(\(0x01000000 \+(\d+)", raw[i])[1])


def locate(i):
    dest = goto(i)
    a = [(k, l) for k, l in edges2[dest] if l.startswith("moveItem")]
    return (dest, a[0][0] if a else "-")


def destmusic(j):
    t = "t" + str(int(re.search(r'set\("bgm".*?0x03000000 \+(\d+)', raw[j])[1]) - 1)
    f, li = anchor(j) if j != 1413 else ("script-ch5_6.rpy", 365)
    p = [
        (n + 1, s.strip())
        for n, s in enumerate(files[f][:li])
        if re.search(r"new_music\s*=|play music |play_bgm\(", s)
        and not s.strip().startswith("#")
    ]
    return (t, f, p[-1] if p else (0, ""))


OUT = O.parent / "audio99"
OUT.mkdir(exist_ok=True)
go = {
    49: "1_8:115",
    100: "2_4:142",
    157: "3_2:549",
    178: "3_5:516",
    225: "4_2:316",
    251: "4_4:364",
    314: "5_4:23",
    335: "5_6:94",
    355: "6_1:639",
}
fix = {
    1250: ("script-ch1_8.rpy", 505),
    1327: ("script-ch3_5.rpy", 720),
    1388: ("script-ch5_4.rpy", 279),
    1429: ("script-ch6_1.rpy", 649),
}
rows = []
active = set()
loops = []
for f, k in starts:
    answers = set(walk(f, k + 1))
    assert len(answers) == 1
    d, l, t = answers.pop()
    assert t == "STOP" and files[d][l - 1].startswith("    stop se1")
    if f == d:
        active.update((f, n) for n in range(k + 1, l))
    else:
        assert f == "script-ch2_7.rpy" and d == "script-ch2_8.rpy"
        active.update((f, n) for n in range(k + 1, len(files[f]) + 1))
        active.update((d, n) for n in range(1, l))
    loops.append([f, k + 1, files[f][k].strip(), d, l])
for r in target:
    i = int(r["scene"])
    op = r["command"].split(None, 1)[-1].rstrip(";")
    assert op in raw[i], (op, i)
    if r["jump_reset"] == "True":
        block = re.search(r"if\s*\(isJump\(\)\)\s*\{(.*?)\n\}", raw[i], re.S)
        assert block and op in block[1]
    j = int(r["line"])
    sf = next(
        P("SOURCE/converted_resourses/text/events_full").glob(
            "chapter_" + r["chapter"] + "_*.txt"
        )
    )
    assert op in sf.read_text("utf-8-sig").splitlines()[j - 1], (sf, j)
    if i == 1063:
        assert not edges2[i] and all(goto(a) == 219 for a in range(1060, 1064))
        f = "script-ch3_8.rpy"
        a = [642, 684, 720] if r["channel"] == "se1" else [645, 687, 723]
        assert all(
            files[f][x - 1]
            .strip()
            .startswith("stop " + ("music" if r["channel"] == "bgm" else "se1"))
            for x in a
        )
        reason = "No incoming PS2 reference. 1059 plays t11. 1060/61/62 already stop SE1 and BGM before 219."
        port = f + ":564," + ",".join(map(str, a))
    elif r["channel"] == "se1":
        pre = seprior(i, 'set("se1"')
        assert len(pre) == 1 and next(iter(pre)).endswith("reset")
        f, n = anchor(i)
        assert f and (f, n) not in active, (i, f, n)
        reason = (
            "Unconditional reset at "
            + next(iter(pre))[:-5]
            + ". No intervening SE1 play. Port voice anchor outside all active loops."
        )
        port = f + ":" + str(n)
    elif i == 309:
        assert not edges2[i] and all(goto(a) == 310 for a in range(306, 310))
        reason = "isJump t29. All three direct branches bypass 309 to 310. Standalone 309 also plays t29 and stops it."
        port = "script-ch5_3.rpy:640,670,703,1000,1009"
    elif i >= 1700:
        f = "sp91.rpy"
        n = next(
            n
            for n, v in enumerate(files[f], 1)
            if v.startswith("label sp91_scene_" + str(i) + ":")
        )
        c = files[f][n + 4]
        assert 'new_music="t3"' in c and "restart_music=True" in c
        reason = "1000 ms stop and t3 play. restart_music=True forces _prepare_bgm stop even if t3 already plays."
        port = f + ":" + str(n + 5)
    else:
        dest, k = locate(i)
        assert not edges2[i] and "0x03000000 +4)" in next(
            s for s in raw[k].splitlines() if s.startswith("moveInit")
        )
        t, f, (n, l) = destmusic(dest)
        f, n = fix.get(dest, (f, n))
        assert '"' + t + '"' in files[f][n - 1], (i, dest, f, n)
        base, ln = go[k].split(":")
        assert re.search(
            r'sprite_choice|new_music="t3"',
            files["script-ch" + base + ".rpy"][int(ln) - 1],
        )
        reason = (
            (
                "Map exit stop."
                if i == 52
                else "isJump-only track, no incoming direct edge."
            )
            + " moveInit "
            + str(k)
            + " (t3), moveItem directly to "
            + str(dest)
            + " ("
            + t
            + "). _prepare_bgm stops t3."
        )
        port = "script-ch" + go[k].replace(":", ".rpy:") + "; " + f + ":" + str(n)
    rows.append(
        [
            r["chapter"],
            i,
            j,
            r["channel"],
            r["target"],
            r["jump_reset"],
            port,
            reason,
            "PASS",
            "PRESERVED - FUNCTIONAL",
        ]
    )
assert len(rows) == 99 and len(loops) == 83
for name, head, seq in [
    (
        "events",
        "chapter scene line channel target isJump renpy investigation classification disposition",
        rows,
    ),
    ("loops", "start_file start_line command stop_file stop_line", loops),
]:
    with (OUT / (name + ".csv")).open("w", encoding="utf-8-sig", newline="") as h:
        w = csv.writer(h)
        w.writerow(head.split())
        w.writerows(seq)
print(len(rows), len(loops), len(set((a[-2], a[-1]) for a in loops)))
