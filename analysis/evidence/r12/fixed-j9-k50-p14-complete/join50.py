# join50.py
from ast import literal_eval
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import json
import sys

def digest(x):
    return sha256((json.dumps(x,separators=(",",":"))+"\n").encode()).hexdigest()

a979=((143,84,13,2,5),(0,0),(70,44,7,0,0),
      (36,4,0,0,0,0),(9,0,0,0),(38,0,7,0,0,0,0))
rows,banks=[],defaultdict(dict)
for path in sys.argv[1:]:
    for line in Path(path).read_text().splitlines():
        if line.startswith("C14 "):
            row=literal_eval(line[4:].split(" Counter(",1)[0])
            rows.append((a979,*row) if len(row)==6 else row)
        if line.startswith("BANKDATA "):
            j,h,b,c=literal_eval(line[9:])
            assert j not in banks[h] and len(b)==121
            banks[h][j]=(b,c)

for h,pieces in banks.items():
    assert set(pieces)==set(range(11))
    b,hist=[],Counter()
    for j in range(11):
        blocks,counts=pieces[j]
        b.extend(blocks)
        hist.update(dict(counts))
    assert len({q for q,_,_ in b})==len(b)==1331
    assert hist=={j:121 for j in range(11)}
    bins=tuple(sorted(Counter(t[-1] for t in b).items()))
    rows.append((*h,bins,sum(t[-1] for t in b),digest(sorted(b))))

assert len(rows)==len({(a,q) for a,q,*_ in rows})==211
assert Counter(r[3][-1] for r in rows)=={11:33,121:176,1331:2}
assert all(r[3][:3]==(0,1,0) and sum(n for _,n in r[4])==r[3][-1]
           for r in rows)
assert digest(sorted((a,q,h) for a,q,h,*_ in rows))==(
    "311ce20585802246662d972585b44b7341093fc3ce03a867909dbf7e83d5a315")
N=sum(r[-2] for r in rows)*11**23
H=digest(sorted(rows))
assert N==31*11**36
assert H=="2f2ed557c37256ac15cfa0fb7ecbd8ff63bbcf778c47b0fdd8698b36192ff74a"
print("K50",len(rows),N,H)
