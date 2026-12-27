"""Audit PS2 edge candidates against a graph exported by qa_visual_edges."""
import csv, json, re, sys
from pathlib import Path
from collections import Counter, defaultdict
from qa_stage_windows import background, game, root, rows

qa = root / "WORKFLOW/reports/qa"
out = qa / "visual_edges"
def load(file):
    with file.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def save(name, data):
    out.mkdir(exist_ok=True)
    with (out / name).open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(data[0]))
        writer.writeheader()
        writer.writerows(data)
    print(name, Counter(r["status"] for r in data))

def main(dump):
    graph = json.loads(dump.read_text(encoding="utf8"))
    code = defaultdict(str)
    for p in game.rglob("*.rpy"):
        for i, line in enumerate(p.read_text(encoding="utf-8-sig").splitlines(),1):
            code[f"{p.stem}:{i}"] = line.strip()
    def loc(k):
        return k.rsplit(":",1)[0]
    points = {}
    for k,(kind, links, guards) in graph.items():
        if kind == "UserStatement" and code[loc(k)].startswith("voice "):
            points[loc(k)] = k
    voice_points = defaultdict(list)
    labels = {}
    incoming = defaultdict(list)
    for k,(kind, links, guards) in graph.items():
        line = code[loc(k)]
        if points.get(loc(k)) == k:
            voice_points[line.split('"')[1]].append(loc(k))
        if kind == "Label" and line.startswith("label "):
            labels[line.split()[1].split(":")[0]] = k
        for nxt in links:
            incoming[nxt].append(k)
    by_id = defaultdict(set)
    for r in rows("voice_id_map.csv"):
        if len(r)>1:
            by_id[r[1]].update(voice_points.get(r[0],[]))
    for r in load(qa/"agent_voice/suspicious.csv"):
        if r["status"] in ("MISSING_MAPPING","ORPHAN_VOICE"):
            by_id[r["source_voice_id"]].update(voice_points.get(r["voice_name"],[]))
    def anchor(r,side):
        opts = by_id[r[side]]
        old = r[side+"_locations"].split("@")[0]
        if len(opts)==1:
            return next(iter(opts))
        return old if old in opts else ""
    # Bind each portrait call's return to its own continuation only.
    resumes = defaultdict(set)
    for k,(kind, links, guards) in graph.items():
        date = kind == "Call" and re.match(r"call (date_\w+)", code[loc(k)])
        if not date and (kind!="Python" or not code[loc(k)].startswith("$ portrait_choice([")):
            continue
        file, n = loc(k).split(":")
        for i in ([int(n)] if date else range(int(n)+1,int(n)+16)):
            s = code.get(f"{file}:{i}","")
            if s.startswith("]"):
                break
            target=date or re.search(r'"target":\s*"(\w+)"',s)
            if not target or target[1] not in labels:
                continue
            queue=[labels[target[1]]]
            visited=set()
            while queue:
                t=queue.pop()
                if t in visited or t not in graph:
                    continue
                visited.add(t)
                op, dest, _ = graph[t]
                if op=="Return":
                    resumes[t].update(links)
                elif not code[loc(t)].startswith("$ portrait_choice"):
                    queue.extend(dest)
    def previous(k,seen):
        if k in seen or len(seen)>350:
            return {"?"}
        line=code[loc(k)]
        bg=background(line)
        if bg:
            return {bg}
        if line.startswith(("call ","scene ","$ sprite_choice","$ portrait_choice")):
            return {"?"}
        return {s for j in incoming[k] for s in previous(j,seen|{k})} or {"?"}
    def trace(start, end):
        stack = [(start, [], [], [], set())]
        while stack:
            k, cues, steps, guards, visited = stack.pop()
            if k is None or k in visited or k not in graph:
                continue
            place = loc(k)
            kind, links, tests = graph[k]
            line = code[place]
            if kind=="Return" and k in resumes:
                links=sorted(resumes[k])
                steps=steps+[place+"@date_return"]
            if k == end:
                yield cues, steps+[place], guards
                continue
            if k != start and points.get(place)==k:
                continue
            if kind in ("Label","Jump","Call","If","Menu"):
                steps = steps+[place]
            if kind == "Python":
                bg = background(line)
                if bg:
                    cues = cues+[bg]
                if re.match(r'\$ (sprite_choice|portrait_choice|renpy\.(call|jump))\(',line):
                    continue
            if kind=="Call":
                if line.startswith("call open_door"):
                    cues = cues + [background(line) or "?door"]
                elif line.startswith("call overlay_screen"):
                    cues = cues + ["@overlay"]
                else:
                    continue
            for i,nxt in enumerate(links):
                branch = []
                if kind in ("If","Menu"):
                    branch = [place+"="+(tests[i] if i<len(tests) else str(i+1))]
                stack.append((nxt,cues,steps,guards+branch,visited|{k}))
    data=[]
    for r in load(qa/"p0_second_pass/edges.csv"):
        if r["result"] not in ("unmatched","ambiguous"):
            continue
        a,b = [anchor(r,k) for k in ("prev","next")]
        paths=list(trace(points[a],points[b])) if a in points and b in points else []
        status="NO_ANCHOR" if not a or not b else "BARRIER" if not paths else "MULTIPLE" if len(paths)>1 else "ORDER_SAME" if paths[0][0]==r["source_order"].split() else "REVIEW"
        prior=previous(points[a],set()) if a in points else set()
        if paths and status not in ("ORDER_SAME",):
            orders={tuple(c) for c,s,t in paths}
            ps2=r["source_order"].split()
            if len(orders)==1 and ps2 and prior=={ps2[0]} and ps2[1:]==list(next(iter(orders))):
                status="CARRY"
            elif len(orders)==1 and ps2==list(next(iter(orders))):
                status="SAME_ALL"
        data.append(dict(scenes=r["scenes"],old=r["review"],ps2=r["source_order"],start=a,end=b,status=status,prior=" ".join(sorted(prior)),
            order=" | ".join(" ".join(c) for c,s,t in paths),
            path=" | ".join(" ".join(s) for c,s,t in paths),
            branches=" | ".join(" ".join(t) for c,s,t in paths)))
    save("paths.csv",data)

if __name__=="__main__":
    main(Path(sys.argv[1]))
