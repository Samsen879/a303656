from hashlib import sha256
from pathlib import Path
import sys

path=Path("sources/pr-1488/phase379.py")
sys.argv=[str(path),"sources/pr-367/replay.py"]
raw=path.read_text()
mark="capacity = [caps(phi) for phi in PH]"
assert raw.count(mark)==1
env={}
exec(compile(raw.split(mark)[0],str(path),"exec"),env)
np,values,eligible,inv=(env[k] for k in ("np","values","eligible","inv"))
sig=sha256()
sig.update(inv.astype("<i8").tobytes())
for J in dict.fromkeys(tuple(eligible(r)) for r in range(216)):
    who=np.full(values[0].shape,J[0],dtype=np.int16)
    best=values[J[0]].copy()
    for i in J[1:]:
        sw=values[i]>best
        best[sw]=values[i][sw]
        who[sw]=i
    sig.update(who.astype("u1").tobytes())
print("WINNERS",sig.hexdigest())
