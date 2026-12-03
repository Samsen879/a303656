from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path

p = Path("gap24-cross-midpoint-incidence/replay.py")
assert sha256(p.read_bytes()).hexdigest() == (
    "85582b56ab49497d7dbdf8c3815297a79485e7f4c92b89d12cc0552e47eb3234"
)
g = run_path(str(p))
H,V,h,Z = (g[k] for k in ("H","V","h","Z"))
D,N,P = V**50,V**75,41*73
d0 = 1080*D+1
B = (F(1080**2,d0*(d0+1080))/h)//1
lo,hi = ((V**25+16*P-1)//(16*P))*P, (V**25//(8*P))*P
assert gcd(7*d0+1080,P) == gcd(7*(d0+1080)+1080,P) == 1
assert (hi-lo)//P > V**24//300
k = 11
assert Counter(a-b for a in range(k) for b in range(k)) == {
    b:k-abs(b) for b in range(1-k,k)
}
span = 2*V**550
U,W = Z-F(H,4)+F(1,3), Z+F(H,4)-F(1,7)

for phase,u,v,sgn in ((73,(227093,52271),(2129,215),1),
                       (181,(1508,431),(-1002126712756,-823980553345),-1)):
    family = []
    for j in (lo,(lo+hi)//(2*P)*P,hi):
        d = d0-1080*j
        pen = g["pencil"]
        l = pen(d+1080,u,phase,0,41,1,H//3)(73,False)
        r = pen(d,v,phase,3,73,sgn,2*H//3)(41,False)
        m,n = l[2],r[2]
        assert m%216 == n%216 == phase and (m+12)%73 and (n+12)%41
        g["f"]["pair_geometry"](l,r)
        lag = (r[3]-7)//h-(l[3]-7)//h
        assert F(N,10) < lag-B < F(N,3)
        for J in ((U,U+span),(W-span,W)):
            (a,b),(c,e) = [(max(J[0],w[2]-H,w[5]+H),min(J[1],w[2]))
                           for w in (l,r)]
            assert b-a > F(H,2) and e-c > F(H,2)
            assert max(abs(b-c),abs(e-a)) < F(3*H,2)
        a = {lag:-3*l[4]*r[4],-lag:-3*l[4]*r[4]}
        q = lag-B
        assert a[lag] < 0 and B-q not in a
        for c in (1,2):
            def T(index):
                return sum((k-abs(b))*a.get(index+c*b,0)
                           for b in range(1-k,k))
            assert sum((k-abs(b))*(a.get(c*(B+b)+q,0)-a.get(c*(B+b)-q,0))
                       for b in range(1-k,k)) == T(c*B+q)-T(c*B-q)
        family.append((l,r))
    for i,(l,_) in enumerate(family):
        for j,(_,r) in enumerate(family):
            if i != j:
                assert abs((r[3]-7)//h-(l[3]-7)//h) > 3*B
    print("PASS phase",phase)
print("offset menu digits",len(str((hi-lo)//P+1)))
