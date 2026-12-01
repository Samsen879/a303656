import runpy
from itertools import product
from pathlib import Path

D=runpy.run_path(str(Path(__file__).with_name("verify_family.py")))
S,P,Q=D["S"],*D["F"][-2:]
keys={}
left=set()
right=set()
for entry in D["ledger"]:
    mask=entry[0]
    _,d=D["word"](mask)
    assert S%d==0
    R=169*d*d+(S//d)**2
    for sp,sq in product((-26,26),repeat=2):
        a,b=(sp-R)%P,(sq-R)%Q
        assert (a,b) not in keys
        keys[a,b]=mask
        left.add(a);right.add(b)
assert (len(D["ledger"]),len(keys),len(left),len(right))==(59,236,86,110)
print("PASS 236 unique combined targets and real collisions at each prime separately")
