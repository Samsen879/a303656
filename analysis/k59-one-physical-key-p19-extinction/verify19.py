from hashlib import sha256
from math import factorial, prod
from pathlib import Path
from runpy import run_path

p = 11
root = Path("a303656-k59-fixed-key")
base = root / "verify17.py"
for f, digest in (
    (base, "6cc52f02b9e795963294892e300f4a4c4db8b6a75ea7803d40e669d9c31a61b3"),
    (root / "verify18.py", "4d4e1b3d77302c5221f23a795623047faa9b883baa39661fd7fad5dbdf53423b"),
):
    assert sha256(f.read_bytes()).hexdigest() == digest, f

s = base.read_text().split("if __name__ ==")[0]
old_line = next(x for x in s.splitlines() if "pow(2,-1,m)" in x)
for old, new in (
    ("level in (17,18)", "level in (17,18,19)"),
    ("range(3),repeat=5) if sum(z)<=2", "range(4),repeat=5) if sum(z)<=3"),
    ("len(nodes)==21", "len(nodes)==56"),
    (old_line, """  g={O:1}
  for u in range(j):
   g=polymul(g,{E[i]:1,O:-u},m)
  h=polymul(h,polyadd((pow(factorial(j),-1,m),g),mod=m),m)"""),
):
    assert s.count(old) == 1, old
    s = s.replace(old, new)
n = {"__file__": str(base), "LEVEL": 19, "factorial": factorial}
exec(compile(s, str(base), "exec"), n)
m,O,E,R,heads,divide,add,comp,value,e,v = (
    n[a] for a in "m O E R heads divide polyadd comp value e v".split())
old = run_path(str(base), init_globals={"LEVEL":18})
assert [{r:c%p**18 for r,c in f.items() if c%p**18}
        for f in n["P"]] == old["P"]
X,Y,T = ({r:1} for r in E[:3])

def gate(t, row, weight, depth):
    f = comp(divide(R[row],weight),heads(t,depth),p**(19-weight))
    return divide(f,18-weight)

for y,C,A,B,D,carry,neg in ((4,9,8,6,5,6,10),(7,1,7,0,6,9,8)):
    inv = pow(D,-1,p)
    k = add((-inv*C,{O:1}),(-inv*A,X),(-inv*B,Y),(p,T),mod=p**10)
    h = add((6*y-18,{O:1}),(-6,X),(-48,Y),(p,k),mod=p**10)
    t = [X,add((-1,X),(-2,Y),(p,h),mod=p**10),Y]
    g = [gate(t,row,w,5) for row,w in enumerate((14,15,16,17),2)]
    assert g[1:] == [{O:carry},{},{}]
    assert gate(t,3,15,3) == {O:carry}
    assert g[0][O] == neg and g[0][E[2]] == D
    assert all(not r[2] or r == E[2] for r in g[0])
    correction = -neg*inv%p
    for d in (0,correction):
        z = [sum(c*prod(a**b for a,b in zip((0,0,d,0,0),r))
                 for r,c in f.items())%p**10 for f in heads(t,10)]
        _,x = value(z)
        ff = tuple(e["original"](x,m))
        assert ff == e["F"](x,m) and all(c%p**18==0 for c in ff)
        nz = [(i,c//p**18) for i,c in enumerate(ff) if c]
        assert nz == ([(28,neg)] if d==0 else [])+[(29,carry)]
        J = list(zip(*(tuple((a-b)%m//p**18 for a,b in zip(
            e["original"](x[:i]+(x[i]+p**18,)+x[i+1:],m),ff))
            for i in range(32))))
        F = e["N"]["r"].Frame
        assert J[29] == (0,)*32
        assert (F(J,32).rank,F([r+(c//p**18,) for r,c in zip(J,ff)],33).rank)==(27,28)
        vv = tuple(a+p**4*b for a,b in zip(v,z))
        assert tuple(a%p**4 for a in vv)==(7060,14474,13859,13109,1292)
        print(y,d,vv,nz,sha256(repr(x).encode()).hexdigest())
print("TOTAL19",0)
