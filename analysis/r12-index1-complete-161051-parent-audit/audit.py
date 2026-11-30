from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha1, sha256
from io import StringIO
from itertools import product
from pathlib import Path
import sys

pins = dict(line.split() for line in """
598 ed782d4febecf5eece1fdfe3e004309814c95348
602 09b5487bc308e70064ee2210fc422c9afc07dc7c
605 21a2f7d829b32c11d7844197705c1384404cfeb7
608 cc3080eb051bd5b9f584f5574940a3ead9a2255f
615 3568eba8a0ced5e16adf276f7b4dc0325d2aa506
617 0aee0b774078c11029c6f70c5a4d6ed08576c8bb
623 c375066c1afbdb1ea7508d8af15b3289f548fa40
632 11148b7b3a893275e48faf74f47134124be6b165
636 2a1f3621cc7e149fc1124f8348b3b84f26799f9f
638 fbcf9ea5268ab32fd0c5de37dd19e3126fd37dca
593 7cf2ac06bbfac2410966d1f5b74dd1cc075c7ed8
577 0bb5eb928efe6563e4416794a626864ad5d47948
584 ab0ab616c6996bf485c2121c1064622040972a09
590 12618a4baf29b00e8416dcf2a272f734efc51212
644 73c76aa15ad5a9bb1475eec9f58da85d7bf8f799
648 17c8caf8d1c5f2cbda34d76cbfbce7afa9f2cbd4
652 df737d317e0542735cda94943b48b1f0bade1bf8
656 ff14083456cbb4987b87af7a46d429d619c4a5ab
""".strip().splitlines())

frozen, last = sys.argv[1:]
paths = {int(n): n+".py" for n in pins}
last_bytes = Path(last).read_bytes()
assert sha1(b"blob "+str(len(last_bytes)).encode()+b"\0"+last_bytes).hexdigest()=="fe41e004693cff6e397bad1ed70160322608c0ed"
for n, expected in pins.items():
    data = Path(paths[int(n)]).read_bytes()
    assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==expected

def run(n, *deps):
    path = last if n==11 else paths[n]
    g = {"__name__":"__main__", "__file__":path}
    saved = sys.argv
    try:
        sys.argv = [path, *[paths[i] for i in deps], frozen]
        with redirect_stdout(StringIO()):
            exec(compile(Path(path).read_bytes(),path,"exec"),g)
    finally:
        sys.argv = saved
    return g

p = 11
R = run(598)
base = (608,605,602,598)
A = run(623,615,*base)
B = run(632,617,*base)
C = run(638,636,617,*base)
D = run(593)
E = run(577)
G = run(590,584)
Z = run(11,656,652,648,644,598)

W9 = C["W9"]
ninth = {(s,r,y) for s,r,y in product(range(p),repeat=3)
         if (y*y-W9["discr"](s,r))%p==0 and W9["g"](s,r,y)==0}
veto = set(B["veto"])
tenth = set(C["P"]["simple"]) | set(C["P"]["zero"])
assert veto.isdisjoint(tenth) and ninth==veto|tenth and len(ninth)==11
assert set(C["expected"])==tenth and all(C["expected"].values())

h2, add, bind = (R[k] for k in ("h2","add","bind"))
O = (0,)*5

def mod(v,m):
    return tuple(z%m for z in v)

def inner(a,b):
    return add(add(D["origin"],R["D"],a),R["E"],b)

assert G["h"]==add(h2,inner(5,0),p*p)
assert tuple(D["seed"])==tuple(E["seed"])==tuple(R["seed"])
assert D["raw"](O,2)[1]==R["raw"](O,2)[1]
for a,b in product(range(p),repeat=2):
    f,x = D["raw"](inner(a,b),3)
    assert (f,x)==E["graph"](add(h2,inner(a,b),p*p),3)
    if a==5:
        assert G["raw"](b,O,3)[1]==x

rank1, rank0 = {}, {}
for X,s in product(range(1,p),range(p)):
    _,x = A["raw"](X,s,O,2)
    assert x==R["raw"](bind(X,2*X,10*X+28,s,7),2)[1]
    rank1[x[-5:]] = (X,s)

for a,b in product(range(p),repeat=2):
    _,x = R["raw"](R["rankzero"](a,b,O),2)
    assert x==Z["original"](a,b,O,2)[1]
    rank0[x[-5:]] = (a,b)

assert len(rank1)==110 and len(rank0)==121 and rank0[h2]==(0,0)
assert rank0.keys().isdisjoint(rank1)
s9 = {s for s,r,y in ninth}
s10 = {s for s,r,y in tenth}

def rank1_depth(X,s):
    if X in (1,2,6,7,9):
        return 6
    if X in (4,5):
        return 7
    if X==10:
        return 8
    if X==8:
        return 10 if s==9 else 9
    assert X==3
    return 11 if s in s10 else 10 if s in s9 else 9

ledger = {}
for X,Y,r,s,t in product(range(p),repeat=5):
    h = mod(add(h2,bind(X,Y,r,s,t),p),p*p)
    assert h not in ledger
    if Y!=2*X%p:
        L = 3
    elif X and (r+7*t+X)%p==0 and t==7:
        assert rank1[h]==(X,s)
        L = rank1_depth(X,s)
    elif X==0 and (r+7*t)%p==0:
        a,b = rank0[h]
        assert (a,b)==(r,s)
        L = {0:11,6:6}.get(a,5)
    else:
        L = 4
    ledger[h] = L

hist = Counter(ledger.values())
assert hist=={3:146410,4:14410,5:99,6:66,7:22,8:11,9:15,10:2,11:16}

def digest(keys):
    rows = (",".join(map(str,(*h,ledger[h])))+"\n" for h in sorted(keys))
    return sha256("".join(rows).encode("ascii")).hexdigest()

print(sorted(hist.items()))
print("all",digest(ledger))
print("rank0",digest(rank0))
print("fourth-capable",digest(rank0.keys()|rank1.keys()))

assert digest(ledger)=="863cfce2edb02ffc5f4052c31bc3505cde9beff5db7f1835ec08ac6e0860cfdd"
assert digest(rank0)=="4fe8eb15d51f0c5f41f405d87853e8b511b23ac91a93736e0469f603385fc475"
assert digest(rank0.keys()|rank1.keys())=="0b5b5824bf0d8322a7e0a881438fa2b2f38c806805d3334bf566178f572026d7"
