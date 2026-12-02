import sys
from hashlib import sha256
from pathlib import Path
root=Path(__file__).resolve().parent
path=root/"sources/2509/replay_low_order.py"
raw=path.read_bytes()
assert sha256(raw).hexdigest()=='23ee932606aa9c1144d1a8b4ed71d56239ed70fd37793d0ee1610c1a9296c5b7'
s=raw.decode()
a,b=16956310997251468,16949055410084600
head=224201585006408
old="116702716531544997"
assert s.count(old)==1
s=s.replace(old,"131118741875894122")
old="(15756421280965443,15749165693798574)"
assert s.count(old)==2
s=s.replace(old,f"({a-head-2},{b-head-2})")
sys.argv=[str(path),str(root/"sources"),"scalar"]
exec(compile(s,str(path),"exec"),{"__name__":"audit"})

