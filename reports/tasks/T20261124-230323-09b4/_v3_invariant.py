# -*- coding: utf-8 -*-
"""Check global 3-layer invariant: every JA-TL old has RU same-old and EN script string."""
import os, re, glob, io, collections
BASE=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
def read(p):
    with open(p,'r',encoding='utf-8') as f: return f.read()
def unescape(s): return s.replace('\\"','"').replace('\\\\','\\')
def parse(folder):
    out=[]
    for path in sorted(glob.glob(os.path.join(BASE,'game','tl',folder,'*.rpy'))):
        old=None
        for i,line in enumerate(read(path).splitlines(),1):
            m=re.match(r'^\s*old\s+"(.*)"\s*$',line)
            if m: old=unescape(m.group(1)); continue
            m=re.match(r'^\s*new\s+"(.*)"\s*$',line)
            if m and old is not None:
                out.append((os.path.basename(path),i,old,unescape(m.group(1)))); old=None
    return out
ja=parse('japanese'); ru=parse('russian')
ru_olds=set(x[2] for x in ru)
en_text='\n'.join(read(p) for p in sorted(glob.glob(os.path.join(BASE,'game','chapters','**','*.rpy'),recursive=True)))
no_ru=[x for x in ja if x[2] not in ru_olds]
no_en=[x for x in ja if x[2].split('{')[0] not in en_text]
# exceptions: read-only common.rpy entries
no_ru_ex=[x for x in no_ru if x[0]!='common.rpy']
no_en_ex=[x for x in no_en if x[0]!='common.rpy']
out=[]
out.append('JA_PAIRS=%d RU_PAIRS=%d'%(len(ja),len(ru)))
out.append('JA_WITHOUT_RU=%d (excl common=%d)'%(len(no_ru),len(no_ru_ex)))
out.append('JA_WITHOUT_EN=%d (excl common=%d)'%(len(no_en),len(no_en_ex)))
for x in no_ru_ex[:40]: out.append('NORU %s:%d %s'%(x[0],x[1],x[2][:120]))
for x in no_en_ex[:40]: out.append('NOEN %s:%d %s'%(x[0],x[1],x[2][:120]))
with io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'_v3_invariant.out'),'w',encoding='utf-8') as f: f.write('\n'.join(out))
print('JA',len(ja),'RU',len(ru),'noRU',len(no_ru_ex),'noEN',len(no_en_ex))
