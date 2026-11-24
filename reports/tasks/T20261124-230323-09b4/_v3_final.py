# -*- coding: utf-8 -*-
"""V3 final: for each of the 79 residual JA lines, take the JA-TL entry that
carries its meaning (content n-gram overlap) and prove the 3 layers via `old`:
  JA new (that entry), EN script string (old present verbatim / by {#tag}), RU new (same old).
"""
import os, re, glob, json, io, unicodedata, difflib, collections
BASE=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
TASK=os.path.dirname(os.path.abspath(__file__))
def read(p):
    with open(p,'r',encoding='utf-8') as f: return f.read()
def unescape(s): return s.replace('\\"','"').replace('\\\\','\\')
def strip_prefix(s):
    for c in ('：',':'):
        if c in s:
            p=s.split(c,1)[0]
            if 0<len(p)<=15 and not any(x in p for x in '（(「'): return s.split(c,1)[1]
    return s
def norm_common(s):
    s=strip_prefix(s).replace('\\n','').replace('\\','');s=re.sub(r'\s*/\s*','',s)
    return re.sub(r'\s+','',unicodedata.normalize('NFKC',s))
def norm_strict(s): return re.sub(r'\s+','',unicodedata.normalize('NFKC',strip_prefix(s)))
def norm_loose(s):
    s=norm_common(s)
    if s.startswith('(') and s.endswith(')'): s=s[1:-1]
    s=re.sub(r'\.{2,}','.',s); return s.rstrip('.。!?！？~～ー…')
def cjk(s,n=3):
    s=''.join(ch for ch in s if '\u4e00'<=ch<='\u9fff' or '\u3040'<=ch<='\u30ff')
    return set(s[i:i+n] for i in range(len(s)-n+1))

data=json.load(open(os.path.join(BASE,'.tmp_s8_data.json'),encoding='utf-8'))
src_records=data['src_records']; new_entries=data['new_entries']

def parse(folder):
    out=[]
    for path in sorted(glob.glob(os.path.join(BASE,'game','tl',folder,'*.rpy'))):
        old=None
        for i,line in enumerate(read(path).splitlines(),1):
            m=re.match(r'^\s*old\s+"(.*)"\s*$',line)
            if m: old=unescape(m.group(1)); continue
            m=re.match(r'^\s*new\s+"(.*)"\s*$',line)
            if m and old is not None:
                out.append(dict(file=os.path.basename(path),nl=i,old=old,new=unescape(m.group(1)))); old=None
    return out
ja=parse('japanese'); ru=parse('russian')
ru_olds=collections.defaultdict(list)
for p in ru: ru_olds[p['old']].append(p)
ng=collections.defaultdict(list)
for p in ja:
    for g in cjk(p['new']): ng[g].append(p)
en_paths=sorted(glob.glob(os.path.join(BASE,'game','chapters','**','*.rpy'),recursive=True))
en_full={p:read(p) for p in en_paths}
en_text='\n'.join(en_full.values())

new_keys=set(e['norm'] for e in new_entries)
loose=set(norm_loose(e['raw']) for e in new_entries)
uniq=collections.OrderedDict()
for r in src_records:
    k=norm_common(r['raw'])
    if k: uniq.setdefault(k,[]).append(r)
cands=[(k,v) for k,v in uniq.items() if k not in new_keys and norm_loose(v[0]['raw']) not in loose]

summary=collections.Counter(); out=[]
for idx,(k,v) in enumerate(cands,1):
    r=v[0]; raw=r['raw']; lk=norm_loose(raw); gs=cjk(raw)
    sc=collections.Counter()
    for g in gs:
        for p in ng.get(g,[]): sc[id(p)]+=1
    best=None;bs=-1
    idp={id(p):p for p in ja}
    for pid,cnt in sc.most_common(20):
        p=idp[pid]; ratio=difflib.SequenceMatcher(None,lk,norm_loose(p['new'])).ratio()
        s=cnt+ratio*3
        if s>bs: bs,best=s,(p,cnt,ratio)
    p,cnt,ratio=best
    old=p['old']
    # EN layer
    tm=re.search(r'\{#([\w.]+)\}',old)
    tag=tm.group(1) if tm else ''
    en_ok=False;en_loc='-'
    if tag and '{#%s}'%tag in en_text:
        en_ok=True
        for path,txt in en_full.items():
            if '{#%s}'%tag in txt:
                en_loc='%s:%d'%(os.path.relpath(path,BASE),txt[:txt.index('{#%s}'%tag)].count('\n')+1);break
    if not en_ok and old.split('{')[0] in en_text: en_ok=True
    # RU layer
    ruh=ru_olds.get(old,[]); ru_ok=bool(ruh)
    ru_loc='%s:%d'%(ruh[0]['file'],ruh[0]['nl']) if ru_ok else '-'
    three=en_ok and ru_ok
    conf='EXACT' if ratio>=0.85 else ('HIGH' if ratio>=0.60 else ('CONTENT' if cnt>=3 else 'WEAK'))
    summary[conf]+=1
    summary['THREE_OK' if three else 'THREE_FAIL']+=1
    out.append('M%04d|ch%s|sc%s|%s|%s|JA=%s:%d|EN=%s|RU=%s|3L=%s|r=%.2f|g=%d'%(
        idx,r['chapter'],r['scene'],conf,'OK' if three else 'FAIL',p['file'],p['nl'],en_loc,ru_loc,
        'Y' if three else 'N',ratio,cnt))
    out.append('  SRC: '+raw)
    out.append('  JAnew: '+p['new'])
    out.append('  OLD: '+old)
out.append('SUMMARY: '+str(dict(summary)))
with io.open(os.path.join(TASK,'_v3_final.out'),'w',encoding='utf-8') as f: f.write('\n'.join(out))
print('cands',len(cands),dict(summary))
