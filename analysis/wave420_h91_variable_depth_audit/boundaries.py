#!/usr/bin/env python3
"""Literal signed endpoint and genuine two-shell intersection controls."""
from pathlib import Path
from runpy import run_path

DIR=Path(__file__).resolve().parent
m=run_path(str(DIR/"independent.py"))
R,M,aux=m["sources"]()
orbit=m["SignedOrbit"](R,M,aux)
L,U=m["LO"],m["HI"]
answer=1761211993416
reported={}
for k in (L-1,L,-1,0,U,U+1):
    values=orbit.direct(k)
    passes=all(e%2==0 for e,digit in values.values())
    reported[k]=int(passes)
    print("Boundary",k,int(passes),values)
assert [reported[k] for k in (L-1,L,-1,0,U,U+1)]==[1,0,0,1,0,0]
print("Adjacent windows",answer+reported[L-1]-reported[U],
      answer+reported[U+1]-reported[L])
k=-24216941466781337
assert orbit.direct(k)=={823:(3,239),839:(3,411)} and orbit.permits(k)
odd,singles,_,_=m["walk"](orbit,k-300000000,k+300000000)
assert set(odd[k])=={(823,3),(839,3)} and k not in singles
print("Two established odd shells, one physical position",k,sorted(odd[k]))
odd,singles,_,_=m["walk"](orbit,k,k)
assert not odd and {p for p,d in singles[k]}=={823,839} and len(singles)==1
print("Singleton interval: depth two 1, unresolved reports 2, unique unresolved 1, literal 0")
k=-999890588886
assert orbit.direct(k)=={823:(3,722),49603:(1,14543)} and not orbit.permits(k)
print("In-window odd shell already fails depth two",k,orbit.direct(k))
