# join52.py
import base64, hashlib, json, sys, zlib
from collections import Counter, defaultdict
from pathlib import Path

def digest(x):
    return hashlib.sha256(
        (json.dumps(x,separators=(",",":"))+"\n").encode()).hexdigest()

def decode(line):
    return json.loads(zlib.decompress(base64.b64decode(line.split()[1])))

rows,screens=[],[]
for name in sys.argv[1:]:
    for line in Path(name).read_text().splitlines():
        if line.startswith("LEDGER64 "): rows.extend(decode(line))
        if line.startswith("SCREENS64 "): screens.extend(decode(line))
rows.sort()
assert len(rows)==len({digest(r[:2]) for r in rows})==211
assert digest([r[:3] for r in rows])==(
    "30848cf8f59dda76cf390bae6b114fef6356c2cbf286aeb39f7fbd8e72de1785")
assert digest(rows)==(
    "696946f4ce8f4597866c404a5c108b596f98db12d237a38c343cadeea4889124")
assert sum(r[-2] for r in rows)*11**23==31*11**36
assert Counter((r[3][-1],r[-2]//11**11) for r in rows)=={
    (121,11):165,(121,121):11,(11,11):33,(1331,121):2}

D=defaultdict(list)
for anc,q,W,L,cov,c0 in screens:
    D[tuple(map(tuple,anc))].append((tuple(q),tuple(map(tuple,W)),
                                   tuple(L),tuple(cov),c0))
expected={digest(r[:2]) for r in rows if r[3][-1]==121}
assert len(screens)==176==len(expected)
assert {digest(t[:2]) for t in screens}==expected
table=[]
for anc,R in sorted(D.items()):
    assert len(R)==len({t[0] for t in R})==11
    ((W,L,cov),)={(w,l,v) for _,w,l,v,_ in R}
    fits=[]
    for j in range(len(R[0][0])):
        z={q[j]%11:c for q,*_,c in R}
        if len(z)!=11:
            continue
        a,b,d=z[0],(z[1]-z[10])*6%11,(z[1]+z[10]-2*z[0])*6%11
        if all(c==(a+b*s+d*s*s)%11 for s,c in z.items()):
            fits.append((j,(a,b,d)))
    ((j,f),)=fits
    table.append((anc,W,L,cov,j,f))
assert len(table)==16 and sum(not any(t[2]) for t in table)==1
assert all(any(t[2]) or t[-1]==(0,0,0) for t in table)
assert digest(table)==(
    "fcf3e0155de574c708f5b6a47552dbb8525496c3c399a48e382a25663fa0fc40")
print("K52",len(rows),31*11**36,digest(rows),digest(table))
