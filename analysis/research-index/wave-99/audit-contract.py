from ast import dump, parse, FunctionDef
from contextlib import redirect_stdout
from fractions import Fraction
from hashlib import sha256
from io import StringIO
from math import ceil
from pathlib import Path
from runpy import run_path
import builtins
import sys

old_path, replay, refine, screen = [str(Path(s)) for s in (
    "sources/pr-1185/two_buckets.py", "sources/pr-367/replay.py",
    "sources/pr-1174/refine.py", "sources/pr-1447/screen.py")]
pins = ["ed24fce486e16634b514d7aae09830b81285b24501cab1c828f1a62e987948e1",
        "ee1f6e20b215b1cf5517673d28381069f7451e8655054b8bbedcdee00e856e86",
        "c6328652db2cd7f86bbc11f20cb23aee653dd162c2cb83107cd6d787c576d147"]
assert [sha256(Path(p).read_bytes()).hexdigest() for p in (replay,refine,old_path)]==pins

class Captured(Exception):
    pass

new = None
def capture(src,name,mode,*args,**kwargs):
    global new
    if name == "screen1440":
        new = src
        raise Captured
    return builtins.compile(src,name,mode,*args,**kwargs)

with redirect_stdout(StringIO()):
    sys.argv = [old_path,replay,refine,"--check"]
    old = run_path(old_path)["src"]
    sys.argv = [screen,replay,refine,old_path]
    try:
        run_path(screen,init_globals={"compile":capture})
    except Captured:
        pass
assert new is not None

def funcs(src):
    return {p.name:dump(p) for p in parse(src).body if isinstance(p,FunctionDef)}
a,b = funcs(old),funcs(new)
assert set(a)-{"bucket_column","run"} <= set(b)
assert all(a[m]==b[m] for m in a if m not in ("bucket_column","run"))
def block(text,start,end):
    return text[text.index(start):text.index(end,text.index(start))]
assert block(old,"    for ix,j in enumerate(uniq):","        vals=[") == (
       block(new,"    for ix,j in enumerate(uniq):","        vals=["))
assert block(old,"        for i in j:\n            u,v=np.nonzero(winner==i)",
                "            seen+=int(wt.sum())") == (
       block(new,"        for i in j:\n            u,v=np.nonzero(winner==i)",
                "            d=deltas[i]"))
assert "assert seen==M and vals[9]<=vals[8]" in old and "assert seen==M and vals[9]<=vals[8]" in new
assert all(t in new for t in (
    "assert M*max(int(np.abs(a).max()) for a in Hi+Lo)<2**63",
    "assert M*max(int(np.abs(a).max()) for a in Bh+Bl)<2**63",
    "assert M*int(d.max())<2**63"))
assert "max(0,int(out[r])-up_score(envelope(m,J)))" in new
M = 3220063
x0,x = 15641422393918328298680785,15641421636029034686665985
y0,y,z0 = 73280996071006191054645,73280989903780501662171,73280993619009639742620
assert x0-x==757889293612014800 and y0-y==6167225689392474
old_caps = ceil(Fraction(x0,216*100*M)),ceil(Fraction(y0,100*M))
new_caps = ceil(Fraction(x,216*100*M)),ceil(Fraction(y,100*M))
assert old_caps==(224883775765992,227576280560369)
assert new_caps==(224883764869477,227576261407869)
assert z0>new_caps[1]*100*M
print("Selector, strict first-wins tie order, address weights and overflow guards verified")
print("Old and new exact ceilings",old_caps,new_caps)
