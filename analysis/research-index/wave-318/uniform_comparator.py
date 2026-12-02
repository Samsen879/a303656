"""Reprice only the #2494 Euler support classes at the uniform bound."""
from hashlib import sha256
from pathlib import Path
import sys

p=Path("sources/2494/replay_1_256.py")
b=p.read_bytes()
assert sha256(b).hexdigest()=="86cd1e44b41d1d82ecc75e637308ea12f6b0813d38946a0b1541eae6b2b7a8d3"
code=b.decode()
payments=(287799494599178-224201585006408-2,287471932703574-224201585006408-2)
prev="(62510382403165,62184222569029)"
assert code.count(prev)==2
code=code.replace(prev,f"({payments[0]},{payments[1]})")
for k in ("F","Q"):
    for pre in ("1-","1-2*"):
        old=pre+k+("(232,10000)" if pre=="1-" else "(257,10000)")
        new=pre+k+"(339,10000)"
        assert code.count(old)==1
        code=code.replace(old,new)
sys.argv=[str(p),"sources","scalar"]
exec(compile(code,str(p),"exec"),{"__name__":"audit"})
