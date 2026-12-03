"""Bounded replay of the last branch of #693 parent (4,10,1)."""

from ast import literal_eval
from hashlib import sha1, sha256
from pathlib import Path
from types import ModuleType
import json, sys


assert 2 <= len(sys.argv) <= 3, "usage: replay.py STAGED_ROOT [ALPHA_10_RECEIPT]"
root = Path(sys.argv[1]).resolve()
receipt_path = (Path(sys.argv[2]) if len(sys.argv)==3 else
                Path(__file__).with_name("A303656_Wave484_alpha10.json"))
receipt = receipt_path.read_bytes()

def blob(raw):
    return sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

paths = {
    "ten": (".r12_plane_certificate/sources/q4_tenth.py", "d364deb3af34236164eca773568058f852dbd481"),
    "eleven": (".r12_plane_certificate/sources/q4_eleventh.py", "d4ac96fef5bae21f6859baa7f8d4d4130c8af485"),
    "ledger": ("a303656-codex-audit/evidence/693/input-345", "52fcfbed273e6c644e9a56e38ca04c03d4725c99"),
    "base/replay": ("a303656-codex-audit/evidence/693/base/replay.py", "4c57415427658f58be4efb616a771a3ba3ca55af"),
    "base/sixth": ("a303656-codex-audit/evidence/693/base/sixth121.py", "d688269f0d8f7d6806c74eb3afaa5960020d36df"),
    "frozen/original": ("a303656-codex-audit/evidence/693/base/frozen/ramified.py", "02c01b7acf71a29916fcf21407b3e48e46b1e25f"),
    "frozen/catalog": ("a303656-codex-audit/evidence/693/base/frozen/final_cpp_canonical.json", "bdabf88c71afebf15d5d1afe687163e7bb321a13"),
}
for name,(path,expect) in paths.items():
    b = (root/path).read_bytes()
    assert blob(b)==expect, name
assert blob(receipt) == "11cc473e5afc8623f9fe50263f0cd787b34f72b7"
proof = json.loads(receipt)["payload"]
alpha,p = proof["alpha"],11
parent = tuple(proof["parent"])
ledger = [literal_eval(s[7:]) for s in (root/paths["ledger"][0]).read_text().splitlines()]
match = [(a,b,depth,count) for q,a,b,X,depth,count in ledger if q==4 and X==parent]
assert match == [(10,1,11,12*p**35)]
chart,t,pp,roots,cs = proof["record"][-1]
assert chart==10 and roots[-1]==[10,10,0,0] and cs[-1]==1

frozen = (root/paths["frozen/original"][0]).parent
sys.path[:0] = [str(frozen.parent), str(frozen)]
sys.argv = ["q4_tenth.py",str(frozen)]
scope = ModuleType("q4_tenth")
sys.modules[scope.__name__] = scope
for which, env in (("ten",scope.__dict__),("eleven",{})):
    src = (root/paths[which][0]).read_text()
    defs,sep,tail = src.partition("\nlines=")
    assert sep and tail.startswith("(")
    exec(compile(defs, paths[which][0], "exec"),env)
r,s,F = (env[k] for k in ("r","s","F"))
X = env["red"](r.shift(env["x1"],env["T"].right,
              r.shift(env["A"],[env["B"],env["C"]],(alpha,1)),p),p*p)
assert X == parent
raw = env["compiler"](F,X,11)
G = env["packet5"](lambda t:r.divide(raw(t)[0],p**4),7,p**7)
print("graph done",flush=True)
H, rows, restore = env["stage11"](G,tuple(t))
CP, MP, carry, control, Y, e = env["gate"](H,rows)
i14,i15 = rows.index(14),rows.index(15)
row = {b:(v[i15],) for b,v in CP.items() if v[i15]}
m = len(rows)
pair = {b:(CP.get(b,(0,)*m)[i15],MP.get(b,(0,)*m)[i14]) for b in CP.keys() | MP.keys()}
U = r.constant_translation(pair,4,2)
rr = list(r.axis_roots(row,1,4,U.pivots))
assert list(U.pivots)==pp and [list(a) for a in rr]==roots
b = tuple(roots[-1]); n1,n2 = U.right
assert len(U.right)==2
print("stage done",flush=True)

# Expand H on the full transported hyperplane, including the normal digit.
def times(A,B,mod):
    out = {}
    for a,u in A.items():
        for b,v in B.items():
            c = tuple(x+y for x,y in zip(a,b))
            out[c] = (out.get(c,0)+u*v)%mod
    return {a:v for a,v in out.items() if v}

def substitute(poly,base,columns,mod):
    d = len(columns)
    zero = (0,)*d
    basis = [zero] + [r.unit(d,j) for j in range(d)]
    factors = [dict(zip(basis,entry)) for entry in zip(base,*columns)]
    out = {}
    for a,c in poly.items():
        prod = {zero:c}
        for f,j in zip(factors,a):
            for _ in range(j):
                prod = times(prod,f,mod)
        for key,v in prod.items():
            out[key] = (out.get(key,0)+v)%mod
    return {a:v for a,v in out.items() if v}

origin = Y((0,)*4)
basis = [tuple(x-y for x,y in zip(Y(r.unit(4,j)),origin)) for j in range(4)]
term = {}
for idx in (28,29,30,31):
    i = rows.index(idx)
    values = {a:v[i] for a,v in H.items() if v[i]}
    full = substitute(values,origin,[*basis,tuple(p*v for v in e)],p**4)
    assert all(v%p**3 == 0 and not a[4] and sum(a)<=3 for a,v in full.items())
    term[idx] = {a[:4]:v//p**3 for a,v in full.items()}
assert not any(term[i] for i in (29,30,31))
assert substitute(term[28],b,[n1,n2],p)=={(0,0):1}
# At the preceding chart's last reduced coordinate, unchanged addressing fails.
prevb = tuple(proof["record"][-2][3][-1])
prev_gate = env["evalp"](CP,prevb,m)[i15]
assert prevb==(10,1,0,0) and prev_gate==10
print("coefficient proof",len(term[28]),"terms, degree",max(map(sum,term[28])),
      "no normal digit; branch constant 1",flush=True)
print("reuse previous final reduced address",prevb,"gives row15 gate",prev_gate,flush=True)
direct = env["literal_graph"](raw,tuple(t))
controls = []
for u,v in r.indices(2,3):
    w = r.shift(b,U.right,(u,v))
    cv = env["evalp"](CP,w,m)
    mv = env["evalp"](MP,w,m)
    assert cv[i15]==0 and mv[i14]
    eta = -cv[i14]*pow(mv[i14],-1,p)%p
    y = control(w,eta)
    f,x = direct(y)
    assert F(x,p**10)==(0,)*33 and x[0]==1
    assert tuple(a%(p*p) for a in x)==parent
    assert F(x,p**11)==tuple(p**10 if i==28 else 0 for i in range(33))
    controls.append(((u,v),r.digest(x)))
    print("native",u,v,"carry",F(x,p**11)[28]//p**10,"sha256",r.digest(x),flush=True)
    if (u,v)==(1,1):
        witness = x
assert len(controls)==10
assert len({sha for _,sha in controls})==10
assert all(1-u*v == 1 for (u,v),_ in controls if not (u and v))
assert (1-1*1)==0 and F(witness,p**11)[28]==p**10
f = F(witness,p*p)
derivative = tuple(((F(r.add(witness,r.unit(32,j),p),p*p)[28]-f[28])%(p*p))//p
                   for j in range(32))
assert derivative == (0,)*32
print("endpoint original coordinates",witness)
print("PASS",alpha,chart,b,"original row28=1; mixed mutation (1,1) rejected")
