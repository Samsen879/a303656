from ast import literal_eval
from collections import Counter
from hashlib import sha256
from itertools import product
import json,re,sys
from pathlib import Path

P=11

def key(i,j,e):
    return (i,j,(3*j-i+2*e+4)%P,(7-5*i-2*j+4*e)%P,e)
def packed(rows):
    return (json.dumps(rows,separators=(',',':'))+'\n').encode()
def all_totals(b):
    for s in b.splitlines():
        if s.startswith('TOTAL '):
            a,c,l,lives,n12,n13,h=re.fullmatch(r'TOTAL (\([^)]*\)) (\([^)]*\)) ([0-9]+) ([0-9]+) ([0-9]+) ([0-9]+) ([0-9a-f]{64})',s).groups()
            yield literal_eval(a),int(l),int(lives),int(n12),int(n13)

paths=[Path(s) for s in sys.argv[1:]]
assert len(paths)==5
s5,s9,thick,thin,thin88=[x.read_text() for x in paths]
assert 'PARTITION 10 4d9260c1d0a5d1779c9a2f68313668022c69a6de776c0235cb1e108f0d7e45ab' in s5
assert 'PARTITION 10 2e503640917bfac687171c10518f261447249abcdd1dacbc00b6ce04e0920cd0' in s9
assert 'LEDGER 12210 ' in s5 and 'LEDGER 12210 cc23839eae0249c47a84d8ce2c3e438de02e5b884071df330e8888dcb905682f' in s9
assert 'LEDGER 11 943353d068a686b591b97edb8e38e7bf289f762389eb915645848ac04fbbfb19' in thin
assert 'LEDGER 88 e97f30b940061047fd352c4a35d77c3ac8328d1b85fef431b96bb57a40dfdebb' in thin88
old=[]
for i,j,e in product(range(P),repeat=3):
    ij=(i+j)%P
    n={(5,7):P**33,(9,5):21*P**33}.get((e,ij))
    if n is None: n=P**30 if e==5 and ij!=4 else 0
    old.append((key(i,j,e),n))
assert sha256(packed(sorted(old))).hexdigest()=='d3ae1b9b31104c8c0352d89cfc3ebb03333825e4914f8187ad9533fd9cd92cc2'
N12=dict(old)
rows={}
for a,m,s,n12,n13 in (*all_totals(s5),*all_totals(s9),*all_totals(thick),*all_totals(thin)):
    assert a not in rows and N12[a]==n12>0
    assert (m,s,n13)=={P**33:(1221,211,231*P**33),21*P**33:(1221,11,21*P**36),P**30:(1,0,0)}[n12]
    rows[a]=n13
for line in thin88.splitlines():
    if not line.startswith('ROW29 '): continue
    a=literal_eval(line.split(')')[0][6:]+')')
    assert a not in rows and N12[a]==P**30
    rows[a]=0
original_k5=key(8,(7-8)%P,5)
assert original_k5 not in rows
assert N12[original_k5]==P**33
rows[original_k5]=231*P**33 # #893 targeted CENSUS13 at its named K5(8) key
assert {a for a,n in old if n}==set(rows)
assert Counter(rows.values())=={0:99,231*P**33:11,21*P**36:11}
assert sum(rows.values())==2541*P**33+231*P**36
print('j9 keys: 121 active at p12; 99 extinct, 22 live at p13')
print('TOTAL13',sum(rows.values()))
print('COVER13',sha256(packed(sorted(rows.items()))).hexdigest())
