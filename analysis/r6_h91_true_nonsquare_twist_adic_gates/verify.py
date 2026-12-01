from hashlib import sha256
from math import isqrt
from pathlib import Path
from sys import argv

raw = Path(argv[1]).read_bytes()
assert sha256(raw).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
)
ns = {}
exec(compile(raw, argv[1], "exec"), ns)
E, S, B, pell, W = (ns[k] for k in ("E", "S", "BASE", "pell", "W"))
assert tuple(x % 3 for x in B) == (1, 0)
assert E % 12 == S % 12 == 0 and pell(12, 11) == (1, 0)
assert pell(E//2, 125) == (1, 29) and pell(S//2, 125) == (1, 50)
assert all(isqrt(d)**2 != d for d in (5, 7, 15, 50, 70, 150))

Y, T = pell(6)
X, Z = pell(12)
C = Y + 5*T                         # a=b=1, D=7
H = 20*C*C - 10
assert H == 11*X + 100*Z - 1
for s, R in ((1, 2+7*H), (-1, 200*Z*Z//11+8+7*H)):
    assert R > 0 and R % 10 == 2*s % 10 and 9*R*R <= 50*W(Z)-16
    assert (11*R*R+s*(200*Z*Z+36)*R-16) % 3 == 2
for z, s, R, J in ((4, 1, 202, 105), (12, -1, 2788, 226)):
    assert 11*R*R+s*(200*z*z+36)*R-16 == (10*J)**2

def G(t, D, a, b, s, m):
    Y, T = pell((E+S*t)//2, m)
    Z, C = 2*Y*T, Y*b+5*T*a
    u = D*(2*C*C-b*b)
    k, l, c = (1,8,4) if s == 1 else (4,14,104*pow(11,-1,m))
    return (k+l*u+11*u*u+(c+20*u)*Z*Z) % m

assert [G(t,7,1,15,-1,125) for t in range(5)] == [75,100,0,25,50]
assert G(0,7,1,15,1,5) == 2
assert [G(0,7,a,3,1,25) for a in (1,2)] == [5,0]
for D in (5,15):
    assert G(0,D,1,1,1,5) == 2
    assert G(0,D,1,1,-1,25) == 19*D % 25
for D,a,b,s in ((7,1,15,-1),(7,2,3,1),(5,1,1,-1),(15,3,9,1)):
    for r in range(6):
        m = 5**(r+3)
        assert (G(7+3*5**r,D,a,b,s,m)-G(7,D,a,b,s,m)) % m == 3*5**(r+2)
