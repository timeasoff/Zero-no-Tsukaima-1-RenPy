"""Compare PS2 scene transfers and menu destinations against Ren'Py labels."""
from pathlib import Path
import re
import csv
from collections import Counter, defaultdict
from qa_likes import game, root, rows

src = {}
for p in sorted((root/'SOURCE/converted_resourses/text/events_full').glob('chapter_*.txt')):
    ch = int(p.name.split('_')[1])
    if not ch:
        continue
    for k,b in re.findall(r'^## SCENE (\d+)(.*?)(?=^## SCENE |\Z)',p.read_text('utf-8-sig'),re.M|re.S):
        src[int(k)] = ch,b
labels = {}
aliases = {}
scene_suffix = re.compile(r'(?:_scene_|_s|_)(\d{3,4})$')
scenes = defaultdict(list)
for p in sorted((game/'chapters').rglob('*.rpy')):
    for name,b in re.findall(r'^ *label (\w+):(.*?)(?=^ *label |\Z)',p.read_text('utf-8-sig'),re.M|re.S):
        labels[name] = b
        if m:=scene_suffix.search(name):
            scenes[int(m[1])].append(name)
    for a,d in re.findall(r'^label (\w+):[ \t]*\n(?:[ \t]*(?:#.*|\$ show_sprites\(None\))?\n)*label (\w+_scene_\d+):',p.read_text('utf-8-sig'),re.M):
        if not scene_suffix.search(a):
            aliases[a] = d

def resolve(name, seen=()):
    name = aliases.get(name,name)
    if name == 'ch8_3':
        return '424'
    if name in seen:
        return 'cycle'
    if m:=scene_suffix.search(name):
        return m[1]
    b = re.sub(r'(?m)#.*','',labels.get(name,'')).strip()
    if m:=re.fullmatch(r'jump (\w+)',b):
        return resolve(m[1],seen+(name,))
    return name

def live(body):
    lines = []
    indent = min((len(l)-len(l.lstrip()) for l in body.splitlines()
                  if l.strip() and not l.lstrip().startswith('#')),default=4)
    for line in body.splitlines():
        lines.append(line)
        if re.match(r'^ {'+str(indent)+r'}(?:jump |return\b)',line):
            break
    return '\n'.join(lines)

report = []
for k,(ch,b) in sorted(src.items()):
    edges = re.findall(r'^(CHOICE|GOTO)\s+.*?0x01000000 \+(\d+)',b,re.M)
    if not edges:
        continue
    for name in scenes[k] or ['']:
        body = live(labels.get(name,''))
        jumps = re.findall(r'^\s*jump (\w+)',body,re.M)
        actual = [resolve(j) for j in jumps]
        expected = [n for typ,n in edges]
        status = 'inline' if not name else 'match' if actual==expected else 'review'
        report.append([ch,k,name,edges[0][0],' '.join(expected),' '.join(actual),status])
out = root/'WORKFLOW/reports/qa/release_routes/branches.csv'
with out.open('w',encoding='utf-8',newline='') as f:
    w = csv.writer(f,lineterminator='\n')
    w.writerow(['source_chapter','scene','label','kind','ps2','renpy','result'])
    w.writerows(report)
print(len(src),Counter((r[3],r[-1]) for r in report))
print(Counter(r[0] for r in report if r[-1]=='review'))

voice = {r['voice_name']:r['voice_id'] for r in rows('voice_id_map.csv')}
with (root/'WORKFLOW/reports/qa/agent_voice/ch1.csv').open(encoding='utf-8-sig') as f:
    legacy = {r['voice_name']:r['source_voice_id'] for r in csv.DictReader(f) if r['voice_name']}
ja = {}
for p in (game/'tl/japanese').rglob('*.rpy'):
    ja.update(re.findall(r'old "(.*)"\s+new "(.*)"',p.read_text('utf-8-sig')))

def norm(t):
    return re.sub(r'\W','',re.sub(r'\{.*?\}','',t))

options = []
owners = []
for label,body in labels.items():
    lines = body.splitlines()
    for i,line in enumerate(lines):
        if re.match(r'^\s*menu(?: +\w+)?:',line):
            owner = label,i
        m = re.fullmatch(r'(\s*)"(.+)"\s*:\s*(?:#.*)?',line)
        if not m:
            continue
        indent,en = m.groups()
        owners.append(owner)
        block = []
        for line2 in lines[i+1:]:
            if line2.strip() and len(line2)-len(line2.lstrip()) <= len(indent):
                break
            block.append(line2.strip())
        text = '\n'.join(block)
        if m:=re.search(r'choise_result = "(\w+)"',text):
            rest = '\n'.join(lines[i+1:])
            if branch:=re.search(r'^    (?:if|elif) choise_result == "'+m[1]+r'":.*?\n(.*?)(?=^    \S|\Z)',rest,re.M|re.S):
                text = '\n'.join(l.strip() for l in branch[1].splitlines())
        dest = re.search(r'^jump (\w+)',text,re.M)
        if dest and dest[1] in labels:
            text += '\n'+labels[dest[1]]
        ids = [voice.get(v,legacy.get(v,'?')) for v in re.findall(r'^\s*voice "(.+?)"',text,re.M)]
        # Inline branches without a distinct voiced prefix.
        manual = {
            'ch1': {"I didn't do anything!":17, "I don't recall.":18},
            'ch1_5': {"Louise is just half-asleep!":30,
                      "I'll wake up Louise and let her explain it herself.":31,
                      "We need a witness's testimony here!":32},
        }.get(label,{}).get(en)
        if label in ('ch5','ch5_3_sc310') and not ids and (mark:=re.search(r'==== SCENE (276|277|278|313) ',text)):
            manual = int(mark[1])
        if manual:
            assert not dest
            options.append((label,norm(ja.get(en,'')),str(manual),ids))
            continue
        options.append((label,norm(ja.get(en,'')),resolve(dest[1]) if dest else '',ids))

checks = []
for k,(ch,b) in sorted(src.items()):
    for title,d in re.findall(r'^CHOICE\s+selectItem\("(.*?)", \(0x01000000 \+(\d+)\)',b,re.M):
        ids = re.findall(r'^DIALOGUE.*?0x04000000 \+(\d+)',src[int(d)][1],re.M)
        matches = [(l,t,j,v) for l,t,j,v in options if j==d or (ids and v[:len(ids)]==ids)]
        exact = [x for x in matches if x[1]==norm(title)]
        result = 'caption+target' if exact else 'target' if matches else 'pending'
        if int(d) in (17,18,30,31,32,276,277,278,313) and matches:
            result = 'manual'
        checks.append([ch,k,d,result,' '.join(x[0] for x in exact or matches),len(ids)])
print(len(options),len(checks),Counter(r[3] for r in checks))
print(Counter(r[0] for r in checks if r[3]=='pending'))

menus = defaultdict(list)
for label,body in labels.items():
    for menu in re.split(r'(?m)^ *menu(?: +\w+)?:\s*$',body)[1:]:
        captions = re.findall(r'(?m)^ *"(.*)"\s*:\s*(?:#.*)?$',menu)
        menus[tuple(norm(ja.get(c,'')) for c in captions)].append(label)
for k,(ch,b) in sorted(src.items()):
    titles = re.findall(r'^CHOICE\s+selectItem\("(.*?)",',b,re.M)
    if not titles:
        continue
    seq = tuple(map(norm,titles))
    for r in checks:
        if r[1]==k:
            r.append(' '.join(menus.get(seq,[])))
print('ordered caption candidates',sum(bool(r[-1]) for r in checks))
with out.with_name('options.csv').open('w',encoding='utf-8',newline='') as f:
    w = csv.writer(f,lineterminator='\n')
    w.writerow(['source_chapter','scene','target','result','candidates','voices','ordered_caption_candidates'])
    w.writerows(checks)
print('pending without captions',sum(r[3]=='pending' and not r[-1] for r in checks))
by_menu = defaultdict(list)
for ch,k,d,*_ in checks:
    ids = re.findall(r'^DIALOGUE.*?0x04000000 \+(\d+)',src[int(d)][1],re.M)
    by_menu[k].append({i for i,(l,t,j,v) in enumerate(options) if j==d or (ids and v[:len(ids)]==ids)})
unresolved = [k for k,sets in by_menu.items() if not any(
    all(i+n in group and owners[i+n]==owners[i] for n,group in enumerate(sets)) for i in sets[0])]
print('nonconsecutive',len(by_menu),unresolved)
assert sum(b.count('selectItem(') for _,b in src.values())==len(checks)
assert all(line.endswith(', null, true)') for _,b in src.values()
           for line in b.splitlines() if line.startswith('CHOICE'))

def graph_check():
    for kind,graph in (
        ('source', {k:[int(d) for d in re.findall(r'^(?:CHOICE|GOTO)\s+.*?0x01000000 \+(\d+)',b,re.M)]
                    for k,(_,b) in src.items()}),
        ('port', {l:re.findall(r'^\s*jump (\w+)',live(b),re.M) for l,b in labels.items()})):
        print(kind,'external',sorted({d for targets in graph.values() for d in targets if d not in graph})[:30])
        cyclic = set()
        for node,targets in graph.items():
            todo = list(targets)
            seen = set()
            while todo:
                v = todo.pop()
                if v == node:
                    cyclic.add(node)
                    break
                if v not in seen:
                    seen.add(v)
                    todo.extend(graph.get(v,[]))
        print(kind,'cycle members',sorted(cyclic))
        assert not cyclic - {'ch10_446_map','ch11_map471','ch11_map483','ch13_1_map563',
                             'ch2_4_map','ch2_5_map','ch3_2_map','ch4_2_map','ch4_4_map'}
        assert all(d in graph for targets in graph.values() for d in targets)

graph_check()
dispatch = {l:b for l,b in labels.items() if 'tndl_call_extra(True' in b}
dates = []
for k,(ch,b) in sorted(src.items()):
    if 'date((' not in b:
        continue
    done,restrict = re.search(r'date\(\(.*?\+(\d+)\),(\w+),',b).groups()
    assert restrict=='false'
    for who,target in re.findall(r'dateItem\("(.*?)", .*?\+(\d+)',b):
        indexes = by_menu[int(target)]
        candidates = [owners[i][0] for i in indexes[0] if all(
            i+n in group and owners[i+n]==owners[i] for n,group in enumerate(indexes))]
        assert len(candidates)==1,(target,candidates)
        dates.append([ch-1,k,who,target,candidates[0],done])
for name,b in dispatch.items():
    assert 'zero_tundele < 40:' in b and 'zero_tundele >= 211:' in b,name
    assert 'tndl_call_extra(False, zero_dele_event)' in b and 'tndl_call_extra(True, zero_tun_event)' in b
    assert 'if tndl_shown:' in b,name
assert len(dates)==40 and len(dispatch)==17
with out.with_name('dates.csv').open('w',encoding='utf-8',newline='') as f:
    w = csv.writer(f,lineterminator='\n')
    w.writerow(['chapter','scene','dateItem','entry','menu_label','done'])
    w.writerows(dates)

def extra_test():
    from itertools import product
    from types import SimpleNamespace
    from textwrap import dedent
    code = (game/'scripts/features/sympathy.rpy').read_text('utf-8-sig')
    store = SimpleNamespace()
    calls = []
    api = SimpleNamespace(store=store,call=calls.append,random=SimpleNamespace(choice=lambda pool: pool))
    store.zero_extra_rng = api.random
    ns = dict(renpy=api,store=store)
    for fn in ('tndl','tndl_pick','tndl_scene_label','tndl_call_extra','check_kiss'):
        block = re.search(r'^    def '+fn+r'\(.*?\n(?:^        .*\n|^\s*\n)*',code,re.M)
        exec(dedent(block[0]),ns)
    for state in product(range(4),repeat=6):
        primary = [i for i,v in enumerate(state) if v==2]
        fallback = [i for i,v in enumerate(state) for _ in range((1,4,0,0)[v])]
        assert ns['tndl_pick'](state)==(primary or fallback or None),state
    api.random.choice = lambda pool:pool[0]
    for tun,base in [(True,1535),(False,1699)]:
        for slot,stage in product(range(6),range(3)):
            store.zero_tun_event,store.zero_dele_event = [3]*6,[3]*6
            active,other = (store.zero_tun_event,store.zero_dele_event)[::1 if tun else -1]
            active[slot] = stage
            store.zero_tundele_count = 3
            calls.clear()
            ns['tndl_call_extra'](tun,active)
            entry = base+slot*3+stage
            assert calls==(['sp_l1'] if entry==1699 else scenes[entry]),(entry,calls)
            assert active[slot]==stage+1 and other==[3]*6 and store.tndl_shown
            assert store.zero_tundele_count==4 and ns['check_kiss']()==0
            active[slot]=3
            assert not ns['tndl_call_extra'](tun,active) and not store.tndl_shown
            assert len(calls)==1 and store.zero_tundele_count==4
    ns['tndl']()
    assert store.zero_tundele==127
    for delta,value in [(500,255),(-500,0)]:
        ns['tndl'](delta)
        assert store.zero_tundele==value
    assert re.findall(r'(?m)^            voice "(sp_l1_s_.*?)"\n            s ',labels['sp_l1'])
    assert [re.search(r'voice "([^"]+)"',b)[1] for b in re.split(
        r'(?m)^        ".*":',labels['sp_l1'])[1:]] == [
        'sp_l1_s_003','sp_l1_s_003-2','sp_l1_s_003-3','sp_l1_s_032','sp_l1_s_021','sp_l1_s_031']
    for k,(ch,b) in src.items():
        if ch not in (90,91) or k in (1533,1534,1697,1698):
            continue
        body = labels[scenes[k][0]]
        targets = re.findall(r'^(?:CHOICE|GOTO)\s+.*?0x01000000 \+(\d+)',b,re.M)
        assert all(int(d)>k for d in targets)
        assert [resolve(j) for j in re.findall(r'^\s*jump (\w+)',body,re.M)]==targets,k
        if not targets:
            assert re.search(r'^    return\b',body,re.M),k
    print('Extra OK')

extra_test()
assert not unresolved,unresolved
