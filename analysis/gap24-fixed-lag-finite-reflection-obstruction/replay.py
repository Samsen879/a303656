from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

p = Path("gap24-cross-midpoint-incidence/replay.py")
assert sha256(p.read_bytes()).hexdigest() == (
    "85582b56ab49497d7dbdf8c3815297a79485e7f4c92b89d12cc0552e47eb3234"
)
g = run_path(str(p))
X,H,V,h,Z,dot = (g[k] for k in ("X","H","V","h","Z","dot"))
P,d0 = 41*73,1080*V**50+1
f = F(1080**2,d0*(d0+1080))/h
B0 = -(-f//1)
assert f <= B0 < F(1080**2,(d0-1080*P)*(d0-1080*P+1080))/h
lo,hi = ((V**25+16*P-1)//(16*P))*P,(V**25//(8*P))*P
G,L0 = 7**2+1514**2,7*1080+1514*233280

def invariant(row,d,v):
    a = 7*d+1080
    c = 216*a+2*d
    C,D = a*a+c*c,dot(v,v)
    Y,K = C*dot(row[0],v)+2*c*D,a*a*D*C
    s = F(9*C,D)+F(4*D,C)
    assert gcd(a*C*D,P) == 1 and C > 4*D*D
    assert tuple(a*b-d*u for b,u in zip(row[1],row[0])) == v
    assert F(Y*Y,K)+s == row[2]+12
    assert G*C == (G*d+L0)**2+2160**2
    return Y,K,s,F(C,D)

def count_labels(row,d,v,sign,p,q,u,w):
    a = 7*d+1080
    top,origin = row[:2]
    vec = top+tuple(216*x+2*y for x,y in zip(top,origin))
    vel = (tuple(sign*1080*a*x for x in v)
           +tuple(sign*1080*(216*a+2*d)*x for x in v))
    A,B,C = dot(vel,vel),2*dot(vec,vel),row[2]

    def end(x):
        return (isqrt(B*B+4*A*(x//1-C))-B)//(2*A)

    l,r = end(u),end(w)
    residues = []
    for j in range(p*q):
        m = (A*j*j+B*j+C)%(p*q)
        if m*(m+24)%p == 0 and (m+12)%q:
            residues.append(j)
    count = sum((r-j)//(p*q)-(l-j)//(p*q) for j in residues)
    assert r > l and F(r-l,2*p) < count < 5*F(r-l,p)

for phase,u,v,sign in (
    (73,(227093,52271),(2129,215),1),
    (181,(1508,431),(-1002126712756,-823980553345),-1),
):
    rows = []
    for j in (lo,hi):
        d = d0-1080*j
        pen = g["pencil"]
        l = pen(d+1080,u,phase,0,41,1,H//3)(73,False)
        r = pen(d,v,phase,3,73,sign,2*H//3)(41,False)
        assert (l[2]+12)%73 and (r[2]+12)%41
        assert l[2]%216 == r[2]%216 == phase and -3*l[4]*r[4] < 0
        assert B0 < (r[3]-7)//h-(l[3]-7)//h
        count_labels(l,d+1080,u,1,41,73,Z+F(H,3),Z+F(H,3)+F(H,120))
        count_labels(r,d,v,sign,73,41,Z+F(2*H,3),Z+F(2*H,3)+F(H,120))
        U,W = Z-F(H,4)+F(1,3),Z+F(H,4)-F(1,7)
        for J in ((U,U+2*V**550),(W-2*V**550,W)):
            (a,b),(c,e) = [(max(J[0],w[2]-H,w[5]+H),min(J[1],w[2]))
                           for w in (l,r)]
            assert min(b,e)-max(a,c) > F(H,4)
            assert max(abs(b-c),abs(e-a)) < F(3*H,2)
        rows += [(l,invariant(l,d+1080,u)),(r,invariant(r,d,v))]
    for (l,a),(r,b) in combinations(rows,2):
        Y,K,s,R = a
        Yp,Kp,sp,Rp = b
        k = r[2]-l[2]
        assert R != Rp and (sp-s).denominator != 1 and abs(k) <= 2*X
        assert (Kp*Y)**2-K*Kp*Yp**2 == K*Kp**2*(sp-s-k) != 0
    print("PASS phase",phase)

v = ((1145447779244,609221869055),(-1002126712756,-823980553345))
rows = [g["pencil"](d0,u,181,3,73,sgn,2*H//3)(41,False)
        for u,sgn in zip(v,(1,-1))]
assert invariant(rows[0],d0,v[0])[-1] == invariant(rows[1],d0,v[1])[-1]
assert abs((rows[0][3]-7)//h-(rows[1][3]-7)//h) <= 1
print("PASS equal ratio, same denominator")
