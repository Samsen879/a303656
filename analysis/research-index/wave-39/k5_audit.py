"""Disjoint fingerprint join and independent original-equation checks."""
from ast import literal_eval
from collections import Counter
from hashlib import sha256
from pathlib import Path
import base64
import json
import re
import runpy
import zlib

ROOT=Path(__file__).resolve().parent
BASE=ROOT/'sources/928'
NEW=ROOT/'sources/1106'
P=11
CENTER=(41,32,3,0,5)
FIRST=(8,10,3,0,5)
OLD_COUNT='629ada0e4adb0008d2b6da119f82c0a6ab521ba253ea8aaf76a34d29c6e6b6a1'
OLD_COEFF='76f81d496c84d4a476902ec9d0adf1063196340f18fe3d81f520257592bf8d5a'
KNOWN='40aef4fccfaa7ed5cf1f8b08b802b7a78d28c86fa57da1b7d838f2a18f8a5ae1'
OLD_PROJ='2cf2daf1deac7311b6e12c5338153189d2bc80c9d8e02e751fba2de8bd0293c7'
OLD_FULL='5aea3a5f3ed6fd9dff6db3424f32b02a44a64708ef214c25089ed74f0632689d'
NEW_FULL='dcde5589f69efa91e2fc7b9ef95626dafe637cea40efc9a496b255a465be5a27'
DIFF='0f0a973692bab205a5203967f6030b775f3627b3002ee434b765bccb6c37b731'
ATLAS='effc0b55a7177cbe22b063da352a967eee99f74625dd45c541583994101d82a2'
LOGSHA='eaa74b52900500b63de8a0439023e0a0e6795008d597caa5c7fa099d5d701513'
ANCESTOR=(CENTER,(0,0),(0,2,0,0,0),(29,3,0,0,0,0),(3,0,0,0),(44,0,4,0,0,0,0))

def emit(t,x):
    print(t,json.dumps(x,sort_keys=True))

def sha(v):
    return sha256((json.dumps(v,separators=(',',':'))+'\n').encode()).hexdigest()

def c14(lines):
    return [literal_eval(s[4:]) for s in lines if s.startswith('C14 ')]

def old_input():
    path=BASE/'partition14_all.out'
    assert sha256(path.read_bytes()).hexdigest()=='4d976e0f33c9cc1efaac111dcfed0c749913f4d48c6405d6755b8c330e30975d'
    a=c14(path.read_text().splitlines())
    A={x[0]:x for x in a}
    assert len(A)==len(a)==200
    assert sha(sorted(a))==OLD_COEFF and sha(sorted(x[:4] for x in a))==OLD_COUNT
    hist=Counter()
    for h,s,counts,n,k in a:
        assert sum(n0 for shape,n0 in counts)==s[-1]
        assert sum(shape[-1]*n0 for shape,n0 in counts)==n
        hist[s[-1],n//P**11]+=1
    assert hist=={(121,11):165,(11,11):33,(1331,121):2}
    assert sum(x[1][-1] for x in a)==22990
    assert sum(x[-2]//P**11 for x in a)==2420
    assert sum(x[-2] for x in a)*P**23==20*P**36
    matches=re.search(r'known = set\("""(.*?)"""\.split\(\)\)',(BASE/'partition14.py').read_text(),re.S)[1]
    expected=set(matches.split())
    assert len(expected)==11 and sha(sorted(expected))==KNOWN and not set(A)&expected
    assert all(x in (ROOT/'sources/911/README.md').read_text() for x in
               ('(8,10,3,0,5)','(41,32,3,0,5)','(1,47,9,0)','(1740,1722,1688,1362)'))
    parent=(ROOT/'sources/893/README.md').read_text()
    assert '(8,10,3,0,5)' in parent and '211 张非空源图' in parent
    emit('928 frozen',dict(charts=200,excluded=11,old_blocks=22990,passing_blocks=2420,
                           old_count_sha=OLD_COUNT,old_dense_sha=OLD_COEFF,root_count=20*P**36,
                           same_center=CENTER,same_first_key=FIRST,excluded_digest=KNOWN))
    return A,expected

def controls():
    api=runpy.run_path(str(ROOT/'inputs/raw-stack/cross.py'))
    raw,F,closure,env=api['chart'](14)
    alpha=(1,47,9,0)
    anchor=api['head'](alpha,closure,env,14)
    collected=[]
    for line in (NEW/'receipts.txt').read_text().splitlines():
        if not line.startswith('RAW '):
            continue
        hi,rest=re.search(r' ([0-9a-f]{64}) (\[.*\])$',line).groups()
        v=literal_eval(line[:line.index(hi)].strip()[line[:line.index(hi)].strip().rindex('('):])
        expected=tuple(literal_eval(rest))
        x,report=api['probe'](raw,F,alpha,v,14,(0,1),expected,hi)
        key=tuple(t%P for t in v)
        assert api['key_from_physical'](x,anchor,closure['fc'])==key and x[0]==1
        collected.append(report)
    assert len(collected)==10 and Counter(row['V_mod_11'][0] for row in collected)=={5:2,7:2,8:2,9:2,10:2}
    emit('physical controls',collected)

def join(A,special):
    receipt=ROOT/'receipts/key8.stdout'
    lines=receipt.read_text().splitlines()
    published=[s for s in (NEW/'receipts.txt').read_text().splitlines() if s.startswith('CACHE14 126 d6e')]
    assert published and lines[0]==published[0]
    compressed=[s.split()[1] for s in lines if s.startswith('LEDGER64 ')]
    selected=c14((ROOT/'receipts/928-selected.stdout').read_text().splitlines())
    for row in selected:
        assert A[row[0]]==row
    if not compressed:
        emit('new generation',dict(key8_completed=False,old_full_chart_certificate_rows=len(selected),
                                   stage_lines_matching_published=sum(s in (NEW/'receipts.txt').read_text().splitlines() for s in lines)))
        return
    assert len(compressed)==1
    rows=json.loads(zlib.decompress(base64.b64decode(compressed[0],validate=True)))
    N={r[2]:r for r in rows}
    assert len(N)==len(rows)==211 and sha(rows)==NEW_FULL
    assert len({sha(r[:2]) for r in rows})==211
    assert set(N)-set(A)==special and set(A)<=set(N)
    assert sha(sorted(set(N)-set(A)))==KNOWN
    remainder=[r for r in rows if r[2] in special]
    assert sha(remainder)==DIFF
    assert all(tuple(map(tuple,r[0]))==ANCESTOR for r in remainder)
    assert {tuple(r[1]) for r in remainder}=={((9*s*s+4*s+2)%P,s)+(0,)*7 for s in range(P)}
    assert all(r[3]==121 and r[-2]==P**13 for r in remainder)
    assert all(N[k][3]==A[k][1][-1] and N[k][-2]==A[k][-2] for k in A)
    sig=(0,1,0,11,2,121)
    previous=[(a,u,h,A[h][1] if h in A else sig,P**(11 if n==1331 else 10),P**23)
              for a,u,h,n,count,d in rows]
    assert sum(r[-2]*r[-1] for r in previous)==231*P**33
    assert sha(sorted(previous))==OLD_FULL
    assert sha(sorted(r[1:] for r in previous))==OLD_PROJ
    assert sum(r[-2] for r in rows)*P**23==31*P**36
    assert f'JOIN928 200 11 {DIFF}' in lines and f'TOTAL 8 {31*P**36} {NEW_FULL} {ATLAS}' in lines
    replay_sha=sha256(receipt.read_bytes()).hexdigest()
    assert replay_sha==LOGSHA
    emit('new generation',dict(key8_completed=True,rows=211,old_overlap=200,added=11,repeated=0,
                              previous_projection=OLD_PROJ,previous_full=OLD_FULL,
                              old_roots=20*P**36,new_roots=11*P**36,total=31*P**36,
                              diff=DIFF,atlas=ATLAS,ledger=NEW_FULL,stdout_sha=replay_sha,
                              old_full_chart_certificate_rows=len(selected)))

def main():
    old,expected=old_input()
    controls()
    join(old,expected)

if __name__=='__main__':
    main()
