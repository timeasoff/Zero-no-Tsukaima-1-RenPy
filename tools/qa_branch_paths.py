"""Run python tools/qa_branch_paths.py <ZNT_SHOTS>/graph.json after qa_visual_edges.

The export uses process-specific node IDs. Only file/line paths go in the report.
"""
import csv,json,re,sys
from collections import defaultdict,Counter,deque
from pathlib import Path
from qa_branch_parity import src,game,voice,legacy,out,labels

graph=json.loads(Path(sys.argv[1]).read_text('utf8'))
code={}
for p in (game/'chapters').rglob('*.rpy'):
    for i,line in enumerate(p.read_text('utf-8-sig').splitlines(),1):
        code[f'{p.stem}:{i}']=line.strip()

def loc(k):
    return k.rsplit(':',1)[0]

names={}
byid=defaultdict(list)
at={}
for k,(op,links,guards) in graph.items():
    line=code.get(loc(k),'')
    if op=='Label' and (m:=re.match(r'label (\w+)',line)):
        names[m[1]]=k
    if op=='UserStatement' and (m:=re.match(r'voice "([^"]+)"',line)):
        v=voice.get(m[1],legacy.get(m[1],m[1]))
        byid[v].append(k)
        at[k]=v

def anchors(n,last):
    ids=re.findall(r'^DIALOGUE.*?0x04000000 \+(\d+)',src[n][1],re.M)
    if ids:
        return byid[ids[-1 if last else 0]]
    return []

dynamic={}
for label,body in labels.items():
    for dest in re.findall(r'"target":\s*"(\w+)"',body):
        if dest in names:
            dynamic[dest]=label
for k,(op,links,guards) in graph.items():
    if op!='Python' or not code[loc(k)].startswith('$ portrait_choice('):continue
    file,num=loc(k).split(':')
    for i in range(int(num),int(num)+16):
        line=code.get(f'{file}:{i}','')
        if line.startswith(']'): break
        if not (m:=re.search(r'"target":\s*"(\w+)"',line)): continue
        todo=[(names[m[1]],tuple(links))]
        seen=set()
        while todo:
            node,stack=todo.pop()
            if node in seen or node not in graph:continue
            seen.add(node)
            kind,targets,_=graph[node]
            if kind=='Return':
                assert not targets or targets==list(stack)
                graph[node][1]=list(stack)
            elif kind=='Call' and (call:=re.match(r'call (date_\w+)',code[loc(node)])):
                todo.append((names[call[1]],tuple(targets)))
                todo.extend((t,stack) for t in targets)
            else:
                todo.extend((t,stack) for t in targets)

for k,(op,links,guards) in graph.items():
    m=re.match(r'call (date_\w+|ch5_4_[a-e])\b',code.get(loc(k),''))
    if op=='Call' and m:
        graph[k][1]=[names[m[1]]]

def points(file,line):
    found=[k for k in graph if loc(k)==f'script-ch{file}:{line}']
    assert found,(file,line)
    return found

def path(starts,ends,route=None):
    q=deque((s,[s]) for s in starts)
    seen=set()
    while q:
        k,p=q.popleft()
        if k not in graph or k in seen:continue
        if k in ends:return p
        seen.add(k)
        if k in at and len(p)>1:continue
        kind,links,conditions=graph[k]
        if route and kind=='If' and 'zero_route' in code[loc(k)]:
            i=next((i for i,c in enumerate(conditions) if c=='zero_route == '+str(route)),len(links)-1)
            links=[links[i]]
        for nxt in links:
            q.append((nxt,p+[nxt]))
    return []

fixed={62:'ch1_10',129:'ch2_6_night',131:'ch2_6_morning',309:'ch5_3_sc309',
       335:'ch5_6',343:'ch5_11_scene_343',418:'ch8_2_scene_418',
       1138:'ch5_7_r1_rejoin',1143:'ch5_7_r4_rejoin',1148:'ch5_8_r2_end',
       1153:'ch5_8_r3_end',1158:'ch5_9_r6_haruna_1158',1163:'ch5_9_r5_henrietta_1163'}
silent={n:[names[l]] for n,l in fixed.items()}
silent.update({264:points('4_6',635),1023:points('1_10',580),
               276:points('5_1',508),277:points('5_1',524),278:points('5_1',540),
               313:points('5_3',931),1388:[names['ch5_4_b']],1413:points('5_6',346)})
silent[5]=[k for k in points('0',73) if graph[k][0]=='Call']
silent[6]=[names['ch1']]
silent[1063]=points('3_8',647)+points('3_8',689)+points('3_8',725)
silent[316]=[names['ch5_4_visit_b']]
silent[337]=[names['ch5_6_visit_1413']]
for n in range(214,219):
    silent[n]=[names[f'ch3_8_{n}']]

dates={int(r['scene']):r['menu_label'] for r in csv.DictReader(out.with_name('dates.csv').open(encoding='utf8'))}
for n in range(1870,1876):
    silent[n]=[names[dates[n]]]
data=[]
dispatch=defaultdict(list)
for hub,(_,body) in src.items():
    for dest in re.findall(r'^(?:MAPDEST|DATE)\s+(?:move|date)Item\(.*?0x01000000 \+(\d+)',body,re.M):
        dispatch[hub].append(int(dest))
registrations=defaultdict(dict)
for r in csv.DictReader(out.open(encoding='utf8')):
    if r['kind']!='GOTO' or r['result']=='match':continue
    n=int(r['scene'])
    for d in map(int,r['ps2'].split()):
        a,b=anchors(n,True),anchors(d,False)
        a=a or silent.get(n,[])
        b=b or silent.get(d,[])
        p=path(a,b)
        status='path' if p else 'neither' if not a and not b else 'start' if not a else 'end' if not b else 'gap'
        if p and n==309:status='fixed'
        if p and n==1063:
            assert all(path([k],b) for k in a)
            status='folded-return'
        if (not a or n in (316,337,214,215,216,217,218)) and b and 1009<=d<1800:
            targets=[x for x in dynamic if path([names[x]],b)]
            if len(targets)==1:
                a=[names[targets[0]]]
                p=path(a,b)
                status='dynamic:'+targets[0]
                registrations[dynamic[targets[0]]][d]=targets[0]
        if n in (341,342,343):
            route=int(re.search(r'\+'+str(d)+r'\), zero_route\s*==\s*(\d)',src[n][1])[1])
            branches=[k for k in p if graph[k][0]=='If' and 'zero_route' in code[loc(k)]]
            p=path(a,b,route)
            assert p and branches,(n,d)
            node=branches[0]
            assert graph[node][2][:5]==['zero_route == '+str(i) for i in range(1,6)],graph[node]
            assert graph[node][1][route-1]==p[p.index(node)+1],(n,d,route)
        assert p,(n,d,status)
        data.append([n,d,status,' '.join(map(loc,a)),' '.join(map(loc,b)),' '.join(loc(k) for k in p)])
for status in Counter(r[2].split(':')[0] for r in data):
    group=[r[0] for r in data if r[2].split(':')[0]==status]
    print(status,len(group),group[:90] if status!='path' else '')
with out.with_name('branch_paths.csv').open('w',encoding='utf8',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['scene','target','status','from','to','path'])
    w.writerows(data)
for label,targets in registrations.items():
    actual=re.findall(r'"target":\s*"(\w+)"',labels[label])
    expected=[v for v in dispatch.values() if set(v)==set(targets)]
    if label in ('ch2_4_map','ch2_5_map','ch3_2_map','ch4_2_map','ch4_4_map'):
        assert actual.pop()==label[:-3]+'leave'
    assert len(expected)==1 and [targets[d] for d in expected[0]]==actual,label
print('registrations',len(registrations),sum(map(len,registrations.values())))
assert len(registrations)==16 and sum(map(len,registrations.values()))==71
assert len(data)==478 and len({r[0] for r in data})==462
kiss=set()
for _,body in src.values():
    pair=re.findall(r'^GOTO.*?\+(\d+)\), (!?zero_kiss)\)',body,re.M)
    if pair:
        assert [x[1] for x in pair]==['zero_kiss','!zero_kiss']
        kiss.add(tuple(x[0] for x in pair))
port=set()
for k,(op,links,guards) in graph.items():
    if op=='If' and guards==['zero_kiss']:
        file,line=loc(k).split(':')
        assert code[f'{file}:{int(line)-1}']=='$ check_kiss()'
        port.add(tuple(re.search(r'_scene_(\d+)',code[loc(t)])[1] for t in links))
assert kiss==port and len(kiss)==9,(kiss,port)
