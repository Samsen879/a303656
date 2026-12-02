"""Check the three published #839 original-equation controls with a fixed #771 stack."""
import argparse
import ast
from hashlib import sha1
import json
from pathlib import Path
import re
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("stack", type=Path)
args = parser.parse_args()
stack = args.stack.resolve()
here = Path(__file__).resolve().parent
for item in json.loads((here/"source-map.json").read_text())["upstream"]:
    if "stack_file" in item:
        data = (stack/item["stack_file"]).read_bytes()
        assert sha1(f"blob {len(data)}\0".encode("ascii")+data).hexdigest()==item["git_blob"]
names = "twelfth.py rankzero_sixth.py rankzero_seventh.py eighth.py ninth.py tenth.py eleventh.py base205".split()
sys.argv = [str(stack/name) for name in names]
entry = stack/names[0]
source = entry.read_text().split("\nold={12:",1)
assert len(source)==2
ctx = {}
exec(compile(source[0],str(entry),"exec"),ctx)
raw,F = ctx["build"](14)
r = ctx["r"]
p = 11
a = (1,47,9,0)
q = p**16
lines = (Path(__file__).resolve().parent/"sources/839/replay-output.txt").read_text().splitlines()
assert len(lines)==4
for line in lines[:2]:
    m = re.fullmatch(r"negative (\([^()]+\)) (\([^()]+\)) ([a-f0-9]{64}) (\([^()]+\))",line)
    assert m
    block,v,digest,logged = m.groups()
    block,v,logged = map(ast.literal_eval,(block,v,logged))
    _,x = raw(a,v,17)
    f = F(x,p*q)
    assert len(f)==33 and all(z%q==0 for z in f)
    assert r.digest(x)==digest and tuple(z//q for z in f)==logged
    columns = []
    for i in range(32):
        g = F(r.add(x,r.unit(32,i),q),p*q)
        columns.append(r.divide(tuple((u-v)%(p*q) for u,v in zip(g,f)),q))
    J = list(zip(*columns))
    assert r.Frame(J,32).rank==27
    assert r.Frame([(*row,c) for row,c in zip(J,logged)],33).rank==28
    print("negative",block,digest,27,28)
v,digest = lines[2].removeprefix("positive ").rsplit(" ",1)
_,x = raw(a,ast.literal_eval(v),17)
f = F(x,p*q)
assert len(f)==33 and not any(f) and r.digest(x)==digest
print("positive",digest)
