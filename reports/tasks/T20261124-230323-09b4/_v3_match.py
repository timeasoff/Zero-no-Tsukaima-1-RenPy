# -*- coding: utf-8 -*-
"""V3 step 2: for each of the 79 residual JA lines find the JA-TL entry that
actually carries its meaning, using shared CJK n-gram content overlap (robust to
reformulation / merging) rather than whole-string fuzzy ratio alone."""
import os, re, glob, json, io, unicodedata, difflib, collections

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TASK = os.path.dirname(os.path.abspath(__file__))

def read(p):
    with open(p, 'r', encoding='utf-8') as f: return f.read()
def unescape(s): return s.replace('\\"', '"').replace('\\\\', '\\')

def strip_prefix(s):
    for colon in ('：', ':'):
        if colon in s:
            pre = s.split(colon, 1)[0]
            if 0 < len(pre) <= 15 and not any(c in pre for c in '（(「'):
                return s.split(colon, 1)[1]
    return s
def norm_common(s):
    s = strip_prefix(s).replace('\\n','').replace('\\','')
    s = re.sub(r'\s*/\s*','',s)
    s = unicodedata.normalize('NFKC', s)
    return re.sub(r'\s+','',s)
def norm_strict(s):
    s = strip_prefix(s)
    s = unicodedata.normalize('NFKC', s)
    return re.sub(r'\s+','',s)
def norm_loose(s):
    s = norm_common(s)
    if s.startswith('(') and s.endswith(')'): s = s[1:-1]
    s = re.sub(r'\.{2,}','.',s)
    return s.rstrip('.。!?！？~～ー…')

def cjk_ngrams(s, n=3):
    # only CJK characters, ignore punctuation/spaces
    s = ''.join(ch for ch in s if ('\u4e00' <= ch <= '\u9fff') or ('\u3040' <= ch <= '\u30ff'))
    return set(s[i:i+n] for i in range(len(s)-n+1))

data = json.load(open(os.path.join(BASE, '.tmp_s8_data.json'), encoding='utf-8'))
src_records = data['src_records']; new_entries = data['new_entries']

# JA-TL old/new pairs
pairs = []
for path in sorted(glob.glob(os.path.join(BASE,'game','tl','japanese','*.rpy'))):
    lines = read(path).splitlines(); old=None; ol=0
    for i,line in enumerate(lines,1):
        m=re.match(r'^\s*old\s+"(.*)"\s*$',line)
        if m: old=unescape(m.group(1)); ol=i; continue
        m=re.match(r'^\s*new\s+"(.*)"\s*$',line)
        if m and old is not None:
            pairs.append(dict(file=os.path.basename(path),ol=ol,nl=i,old=old,new=unescape(m.group(1))))
            old=None

# index ngrams -> pairs
ng_index = collections.defaultdict(list)
for p in pairs:
    for g in cjk_ngrams(p['new']): ng_index[g].append(p)

new_keys=set(e['norm'] for e in new_entries)
loose_index=set(norm_loose(e['raw']) for e in new_entries)
unique_src=collections.OrderedDict()
for r in src_records:
    k=norm_common(r['raw'])
    if k: unique_src.setdefault(k,[]).append(r)
candidates=[(k,recs) for k,recs in unique_src.items() if k not in new_keys]
candidates=[(k,recs) for k,recs in candidates if norm_loose(recs[0]['raw']) not in loose_index]

out=[]
for idx,(k,recs) in enumerate(candidates,1):
    raw=recs[0]['raw']; lk=norm_loose(raw); gs=cjk_ngrams(raw)
    scores=collections.defaultdict(lambda:[0,0.0])
    for g in gs:
        for p in ng_index.get(g,[]):
            e=scores[id(p)]; e[0]+=1
    ranked=[]
    for pid,(cnt,_) in scores.items():
        p=next(pp for pp in pairs if id(pp)==pid) if False else None
    # build id->pair map once outside (small enough: recompute per candidate avoided)
    out.append(('IDX',idx,raw,lk,gs))
# second pass with id map
id2pair={id(p):p for p in pairs}
out=[]
summary=collections.Counter()
for idx,(k,recs) in enumerate(candidates,1):
    r=recs[0]; raw=r['raw']; lk=norm_loose(raw); gs=cjk_ngrams(raw)
    scores=collections.Counter()
    for g in gs:
        for p in ng_index.get(g,[]): scores[id(p)]+=1
    ranked=[]
    for pid,cnt in scores.most_common(12):
        p=id2pair[pid]
        ratio=difflib.SequenceMatcher(None,lk,norm_loose(p['new'])).ratio()
        shared=cnt/max(1,len(gs))
        score=cnt+ ratio*3
        ranked.append((score,cnt,ratio,p))
    ranked.sort(key=lambda x:-x[0])
    best=ranked[0] if ranked else None
    conf='NONE'
    if best:
        if best[2]>=0.85: conf='EXACT-ish'
        elif best[2]>=0.60: conf='HIGH'
        elif best[1]>=2: conf='CONTENT'
        else: conf='LOW'
    summary[conf]+=1
    out.append('=== M%04d ch=%s scene=%s | conf=%s ==='%(idx,r['chapter'],r['scene'],conf))
    out.append('SRC: '+raw)
    for score,cnt,ratio,p in ranked[:3]:
        out.append('  [g=%d/%d r=%.2f %s:%d] %s'%(cnt,len(gs),ratio,p['file'],p['nl'],p['new']))
        out.append('      OLD: '+p['old'])
out.append('SUMMARY: '+str(dict(summary)))
with io.open(os.path.join(TASK,'_v3_match.out'),'w',encoding='utf-8') as f: f.write('\n'.join(out))
print('candidates',len(candidates),dict(summary))
