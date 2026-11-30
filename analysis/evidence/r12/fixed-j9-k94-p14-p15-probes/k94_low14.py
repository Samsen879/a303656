# k94_low14.py
import sys
from hashlib import sha256
from pathlib import Path

P, S = map(Path, sys.argv[1:])
for path, h in {
    P/"k96_low14.py": "bd7237fcdb594fab05de5bdccda58d7b8b1fc11137410cb8a7dcb536a9403464",
    P/"k92_14.py": "4d0b34592eeea25d51acd8d6551216696975e44ef4368af1b2965ee18bdba789",
    P/"read2829.py": "ba2405059d1a869adbf78a7d830a66d52da686fa7cea3d0d3755bb65aaf195a1",
    P/"read15.py": "cf0cf3808a5a28b730760b4abc0167e277b624729bd2d69019c682ec0b1b9168",
    S/"thirteenth.py": "f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916",
    S/"fourteenth.py": "37a7a6eb0d6f22ca90677c4a603331df4236eda91382b90b7d312406211cf697",
}.items():
    assert sha256(path.read_bytes()).hexdigest() == h, path

src = (P/"k96_low14.py").read_text()
def change(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)

for old, new in [
    ("(259,153,24,4,9)", "(565,309,54,10,9)"),
    ("(0,0,4)", "(1,0,0)"),
    ("(7,21,0,0,4)", "(15,6,1,0,0)"),
    ("(7,7,0,0,0,0)", "(3,3,0,0,0,0)"),
    ("(6,3,0,0)", "(4,5,0,0)"),
    ("(3,10,0,0,0,0,0)", "(10,5,0,0,0,0,0)"),
    ("(1+4*idx)%p", "(8+6*idx)%p"),
    ("L=(1,7,5,2,2)", "L=(1,4,1,5,4)"),
    ("2*(s-1)**2", "10*(s-1)**2"),
    ("assert i==6", "assert i==4"),
    ("    assert q[2]==0 and not any(q[4:])\n    u,v,w=q[0],q[1],q[3]",
     "    assert not any(q[3:])\n    u,v,w=q[:3]"),
    ("(10+4*u+9*v+6*w)%p", "(10+6*u+4*v+9*w)%p"),
    ("(6+7*u+3*v+5*w)%p", "(1+6*u+3*v+2*w)%p"),
    ("a2336aa7594c870d57fef09b75e8396cee0ef8a8c487669ff8ea64086c8d74bf",
     "da5a68f531e9188c9d228f702ec052e52bc8495c321b9796799b05bf58fffc9a"),
    ("411a20909abc5bc8f0dc3eaed24fe33ddd7c2fec205950b90017fc42e968a60b",
     "49263556c5975eee21757790cd6bdb7fe063640101f6648a00df3bed51e93d11"),
    ("b58c93f9f6c704126850ae18b114111db5700df611b7ba31a1367071bac5edb7",
     "b06c0b54b2b3ac467223f8141c9571b264d506622ba51507d3eeace2c7140a6b"),
]:
    change(old, new)

change("tailblocks=[]", r'''
rep("get(1,0)*8%p","get(1,0)*2%p")
rep("R[1]=={a:9*c%p","R[1]=={a:3*c%p")
rep("    b=(u+6*v)%p","    b=(u+6*v+3*w)%p")
rep("idx==6 and not raw6","idx==1 and not raw6")
rep("if idx==6:","if idx==1:")
rep("len(raw6)==1","len(raw6)==2")
rep("    if not a:\n        assert not rr",
    """    if not a:
        assert not rr
        new=({**t0,1:1},)+T[1:]
        W={e-1:c%p for e,c in substitute((R[0],),new)[0].items()
           if c%p and (e&63)==1}
        assert {e:c for e,c in W.items() if e}=={64:7,4096:9,262144:4,16777216:8}
        singular.append(q)""")
singular=[]
tailblocks=[]
''')
sys.argv = [str(P/"k96_low14.py"), str(P/"k92_14.py"),
            str(P/"read2829.py"), str(P/"read15.py"), str(S)]
e = {}
exec(compile(src, "<K9(4) low-cache replay>", "exec"), e)
assert len(e["singular"]) == len(set(e["singular"])) == 11
print("CONORMAL", 11, (7,9,4,8))

raw, F, r = (e["ns"][name] for name in ("raw", "F", "r"))
p = 11
q, m = p**14, p**15
for V, bad, h in (
    ((284773845,101285746,30873908,4957809,861529),
     [(14,10),(15,2)], "54b32b6027b2238214fbfae09de6878b0cff083d63eac53961be6c750db9614c"),
    ((345274087,122998712,37265491,6099565,956030),
     [], "92c0b6ef208acfab7993584151364d7e5dffdaaac2434299a2b2633552b42281"),
):
    _, x = raw((1,47,9,0), V, 15)
    f = F(x, m)
    assert len(f) == 33 and all(z % q == 0 for z in f)
    assert r.digest(x) == h
    assert [(j,z//q) for j,z in enumerate(f) if z] == bad
    cols = [tuple((z-u)%m//q for z,u in
                  zip(F(r.add(x,r.unit(32,j),q),m),f))
            for j in range(32)]
    J = list(zip(*cols))
    R = r.Frame(J,32).rank
    A = r.Frame([row+(z//q,) for row,z in zip(J,f)],33).rank
    assert (R,A) == (27,28 if bad else 27)
    print("PROBE15",h,bad,R,A,0 if bad else p**(32-R))
