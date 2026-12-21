"""Reconcile PS2 LIKE statements with local dialogue anchors in the port."""
import csv
import re
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parents[1]
game = root / 'RENPY_GAME/game'
refs = root / 'WORKFLOW/references'


def rows(name):
    with (refs / name).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(line for line in f if not line.startswith('#')))


def norm(s):
    return re.sub(r'\W|[a-zA-Z0-9_]', '', re.sub(r'\{.*?\}', '', s))


def anchors(tokens, n):
    left = [t for t in tokens[:n] if t][-5:]
    right = [t for t in tokens[n+1:] if t][:5]
    return left[::-1], right


def score(a, b):
    return sum(10 - 2*i - j for x,y in zip(a,b) for i,t in enumerate(x)
               for j,u in enumerate(y) if t & u and i+j < 5)


def audit():
    voice = {r['voice_name']:r['voice_id'] for r in rows('voice_id_map.csv')}
    ja = {}
    for p in (game/'tl/japanese').rglob('*.rpy'):
        ja.update(re.findall(r'old "(.*)"\s+new "(.*)"',p.read_text('utf-8-sig')))
    canon = rows('sympathy_canon.csv')
    for chapter in range(1,6):
        events = [r for r in canon if r['project_chapter']==str(chapter)]
        p = root/'SOURCE/converted_resourses/text/events_full'/(events[0]['chapter_source']+'.txt')
        lines = p.read_text('utf-8-sig').splitlines()
        src = []
        for l in lines:
            t = set()
            if l.startswith('DIALOGUE'):
                if m:=re.search(r'0x04000000 \+(\d+)',l):
                    t.add(m[1])
                parts = re.findall(r'"([^"]*)"',l)
                if parts and norm(parts[-1]):
                    t.add(norm(parts[-1]))
            src.append(t)
        port = {}
        for f in sorted((game/'chapters'/str(chapter)).glob('*.rpy')):
            body = f.read_text('utf-8-sig').splitlines()
            here = []
            symbol = ''
            for l in body:
                t = set()
                if m:=re.match(r'\s*voice "([^"]+)"',l):
                    symbol = voice.get(m[1],'')
                elif m:=re.match(r'\s*(?:\w+ )?"(.*)"\s*(?:#.*)?$',l):
                    if symbol:
                        t.add(symbol)
                        symbol = ''
                    if val:=norm(ja.get(m[1],'')):
                        t.add(val)
                here.append(t)
            for i,l in enumerate(body):
                if m:=re.match(r'\s*\$\s*update_sympathy\(([+-]?\d+)(?:,\s*(?:char_key=)?"(\w+)")?',l):
                    key = f'{f.stem[9:]}:{i+1}'
                    port[key]=(m[2] or 'louise',int(m[1]),anchors(here,i))
        assert len(port) == len(events), (chapter, len(port), len(events))
        assert len(events) == sum(line.startswith("LIKE ") for line in lines)
        for r in events:
            n = int(r['events_full_line'])-1
            want=(r['char_key'],int(r['value']))
            assert re.search(fr'like\("{r["char_ja"]}", {want[1]}\)',lines[n]),(chapter,n,ascii(lines[n]))
            a = anchors(src,n)
            best = sorted(((score(a,v[2]),k) for k,v in port.items() if v[:2]==want),reverse=True)
            prev,next_=port[best[0][1]][2]
            close=[bool(x and y and x[0]&y[0]) for x,y in zip(a,(prev,next_))]
            yield (chapter,r['scene'],*want,best[0][1],best[0][0],
                   best[1][0] if len(best)>1 else 0,any(close),r['branch_kind'],r['events_full_line'])


if __name__=='__main__':
    result = list(audit())
    counts=Counter(r[4] for r in result)
    print(len(result),'events,',len(counts),'distinct updates')
    review=[]
    for r in result:
        if counts[r[4]]>1 or r[5]<=r[6] or r[5]<10 or not r[7]:
            review.append(r)
            print('REVIEW',*r)
    if review:
        raise SystemExit(1)
