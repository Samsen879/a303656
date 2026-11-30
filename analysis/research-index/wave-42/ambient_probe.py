"""Run the pinned coefficient path at one named chart and expose its ambient point."""
import sys
from hashlib import sha1
from pathlib import Path

source = Path(__file__).resolve().parent / "sources/1134/verify.py"
frozen = source.read_bytes()
assert sha1(b"blob "+str(len(frozen)).encode()+b"\0"+frozen).hexdigest() == (
    "18264ecec27ace1659c3a3a04992220420ddcaca")
s = frozen.decode()


def patch(a,b):
    global s
    assert s.count(a)==1
    s=s.replace(a,b)


patch("fast=r'''    m=p**11\n", """fast=r'''    if (anc[2][0],anc[-1][0]) != (40,14) or q0 != (10,1,0,0,0,0,0,0,0):
        return
    m=p**11
""")
patch("    R=row(S)\n", """    R=row(S)
    assert len(R)==8 and R.get(0,0)==5*p**10
    v0=r.add(X,evalvec(S,(0,)*(d+8)),p)
    _,x0=raw(a,v0,15)
    fv=original(tuple(x0),p**15)
    assert fv[29]==5*p**14 and any(t%p**14 for t in fv)
    print("AMBIENT",repr((anc,q0,len(R),R[0]//p**10,v0,r.digest(x0))),flush=True)
""")
patch("    assert len(H)==1 and len(R)>1\n", """    assert H==((8,11),)
    print("TANGENT",repr((csl,rsl,ratio,rec)),flush=True)
    assert len(H)==1 and len(R)>1
""")
s=s[:s.index('\nr,meta,scans=')]
s+='\nassert len(ns["scans"])==1\n'
exec(compile(s,str(source),"exec"),{})
