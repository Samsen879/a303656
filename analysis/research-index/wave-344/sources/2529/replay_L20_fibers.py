import sys
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

PIN="2366018d1f8845207f621744b0b1fe6594af23bd45ce239f89c77bc6577e904f"

def pinned(path):
    data=Path(path).read_bytes()
    assert sha256(data).hexdigest()==PIN
    return data.decode()

def swap(s,old,new):
    assert s.count(old)==1,old
    return s.replace(old,new,1)

def replay(cycle, ranked, prefix, base, root, stage):
    s=pinned(cycle)
    for old,new in (
        ("r(F(1207107,10**6)*(M*","r(F(9,8)*(M*"),
        ("r(F(1207107,2*10**6)*Phi)","r(F(9,16)*Phi)"),
        ("146404330730609780,146372213007970750",
         "141833554394002967,141801436671363936"),
    ):
        s=swap(s,old,new)
    env={"__name__":"audit"}
    exec(compile(s,"<pinned L20 cycle driver>","exec"),env)
    env["replay"](*(Path(f).read_bytes() for f in (ranked,prefix,base)),
                  Path(root).resolve(),stage)

def controls(cycle):
    s=pinned(cycle)
    s=swap(s,"    best=F(0); fixture=(); hits=0",
           "    best=F(0); fixture=(); hits=0; above=0")
    s=swap(s,"for d in range(2,limit+1):",
           "for d in (*range(2,limit+1),349,3*349,7*349):")
    s=swap(s,"                assert D<=K*(x+y)",
           """                cap=F(1) if (L<a and M<b) or d%349==0 else F(9,8)
                assert D<=cap*(x+y)
                above+=D>x+y""")
    s=swap(s,'print("native cycle cases",hits,"maximum",best,fixture,flush=True)',
           'print("native cycle cases",hits,"maximum",best,fixture,"above 1",above,flush=True)')
    env={"__name__":"audit"}
    exec(compile(s,"<exact fiber controls>","exec"),env)
    cyc=env["cycle"]
    A=cyc(349,3)[1]
    B=cyc(349,5)[1]
    assert len(A)==len(B)==174
    f=Counter((x+y)%349 for x in A for y in B)
    assert f[0]==174 and max(f[z] for z in range(1,349))==87
    assert F(1,2)*(1-F(6,174))==F(14,29)>F(1,9)
    for d in (3*349,7*349):
        A1=cyc(d,3)[1]
        B1=cyc(d,5)[1]
        assert len(A1)==len(B1)==174
        assert {x%349 for x in A1}==set(A)
        assert {y%349 for y in B1}==set(B)
    env["control"](192)

if __name__=="__main__":
    if sys.argv[1]=="--controls":
        controls(sys.argv[2])
    else:
        stage=sys.argv[6] if len(sys.argv)>6 else "full"
        replay(*sys.argv[1:6],stage)
