from fractions import Fraction as F
from hashlib import sha256
from math import prod
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace

p = Path("gap24-cross-midpoint-incidence/replay.py")
assert sha256(p.read_bytes()).hexdigest() == (
    "85582b56ab49497d7dbdf8c3815297a79485e7f4c92b89d12cc0552e47eb3234"
)
g = run_path(str(p))
f,n = g["f"],g["n"]
X,H,V,h,R,dot,det,Z = (g[k] for k in ("X","H","V","h","R","dot","det","Z"))
P = prod(n["PRIMES"])
d1 = 1080*V**50+1
d2,Z2 = d1-1080*P,Z+2*V**550
limits = [F(1080,h*D) for d in (d1,d2) for D in (d+1080,d)]
omega = min(x-x//1 for x in limits)/2
assert 0 < omega < 1
cells = [(x-omega)//1 for x in limits]
a,b = cells[1]-cells[0],cells[3]-cells[2]
assert a < b and (a+b)%2 == 0
B0,r = (a+b)//2,(b-a)//2
assert r < B0 and r**16 > X and r**72 < X**11

def shifted(d,v,phase,residue,q,other,sign,offset,ref):
    a = 7*d+1080
    base = tuple(n["crt"](u,1080,-j*pow(d,-1,a),a) for u,j in zip(R,v))
    k,rem = divmod(3*a-det(base,v),1080*a)
    assert rem == 0
    x = k*pow(v[1],-1,abs(v[0]))%abs(v[0])
    y,rem = divmod(v[1]*x-k,v[0])
    assert rem == 0
    rho = tuple(u+1080*a*j for u,j in zip(base,(x,y)))
    s = tuple((d*u+j)//a for u,j in zip(rho,v))
    assert tuple(a*u for u in s) == tuple(d*u+j for u,j in zip(rho,v))

    def values(t):
        top = tuple(u+1080*a*t*j for u,j in zip(rho,v))
        org = tuple(u+1080*d*t*j for u,j in zip(s,v))
        return top,org,tuple(216*u+2*j for u,j in zip(top,org))

    def norm(t):
        top,_,bottom = values(t)
        return dot(top,top)+dot(bottom,bottom)-12

    root,period = 0,1
    for p in n["PRIMES"]:
        r = next(t for t in range(p) if all((u-w)%p == 0
                 for u,w in zip(values(sign*t)[0],ref[0])))
        root,period = n["crt"](root,period,r,p),period*p
    k = n["previous_index"](lambda i:norm(sign*(root+period*i)),Z2+offset)
    pen = SimpleNamespace(q=q,phase=phase,residue=residue,values=values,norm=norm)
    row = f["roster"](pen,sign*(root+period*k),Z2)
    assert (row[2]+12)%other and row[4] == ref[4]
    assert all((u-w)%P == 0 for u,w in zip(row[0],ref[0]))
    return row

for phase,u,v,sign in (
    (73,(227093,52271),(2129,215),1),
    (181,(1508,431),(-1002126712756,-823980553345),-1),
):
    l = g["pencil"](d1+1080,u,phase,0,41,1,H//3)(73,False)
    r1 = g["pencil"](d1,v,phase,3,73,sign,H//2)(41,False)
    L = shifted(d2+1080,u,phase,0,41,73,1,H//3,l)
    r2 = shifted(d2,v,phase,3,73,41,sign,2*H//3,r1)
    assert [((z[3]-7)/h-omega)//1 for z in (l,r1,L,r2)] == cells
    for pair in ((l,r1),(L,r2)):
        f["pair_geometry"](*pair)
    g1,g2 = r1[2]-l[2],r2[2]-L[2]
    assert F(H,8) < g1 < g2 < F(H,2) and g2-g1 > F(H,8)
    U = l[2]-F(H,2)
    for s in (F(H,4),F(H,2)):
        J = U,r2[2]-H+s
        assert X//3 < J[0] < J[1] < X and J[1]-J[0] > V**550
        for pair,want in (((l,r1),(F(H,2),F(H,2)+g1)),((L,r2),(s+g2,s))):
            cuts = [(max(J[0],z[2]-H,z[5]+H),min(J[1],z[2])) for z in pair]
            assert tuple(b-a for a,b in cuts) == want
        assert r1[2] < L[2]-H
        assert f["physical_overlap"](l,r1,J) == F(H,2)
        assert f["physical_overlap"](L,r2,J) == s
    assert -3*l[4]*r1[4] == -3*L[4]*r2[4] < 0
    print("PASS phase",phase)
