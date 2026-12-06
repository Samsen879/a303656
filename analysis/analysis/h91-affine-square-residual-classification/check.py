from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parent
orbit = base / "verify.py"
nine = base / "verify_nine.py"
assert sha256(orbit.read_bytes()).hexdigest() == "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(nine.read_bytes()).hexdigest() == "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
d = run_path(str(orbit))
R, M, K, T, pell = (d[k] for k in ("R", "M", "K", "T", "powring"))
q = 4259**2
z = pell(2*(R+M*K), q)[1]
assert pell(2*M*T, q) == (1,0)
assert (2*(500*z**4+180*z*z)+73) % q == 4259*4017
run_path(str(nine))

def v11(x):
    if x == 0:
        return float("inf")
    def order(n):
        e = 0
        while n % 11 == 0:
            e += 1
            n //= 11
        return e
    f = F(x)
    return order(f.numerator)-order(f.denominator)

def check(B, z, A, C, X, Y, L):
    # The literal chart is Z=BV+z, x=AV+X, w=CV+Y.
    alpha, d = F(A*A+C*C,B*B), F(L,B*B)
    M = 100+11*alpha
    x, y = F(A,B), F(C,B)
    Xz, Yz = X-x*z, Y-y*z
    tau = (x*Xz+y*Yz)/alpha
    kappa = (x*Yz-y*Xz)/alpha
    s = kappa*kappa
    assert d*d == alpha*M
    b = -100*alpha*tau/d
    c = (alpha*((M+11*alpha)*s+100*tau*tau+18)-b*b)/(2*d)
    r1 = 2*b*(d*s-c)
    r0 = alpha*s*(11*alpha*s+100*tau*tau+18)-4-c*c
    assert v11(c-d*s) == v11(alpha/d)+min(
        0, 2*v11(kappa), 1+2*v11(alpha*tau/d))

    n0,n1,n2 = A*A+C*C,2*(A*X+C*Y),X*X+Y*Y
    e0,e1,e2 = 100*B*B+11*n0,200*B*z+11*n1,100*z*z+18+11*n2
    u = F(n0*e1+n1*e0,2*L)
    v = (n0*e2+n1*e1+n2*e0-u*u)/(2*L)
    assert (B*r1,(z+tau)*r1+r0) == (
        n1*e2+n2*e1-2*u*v,n2*e2-4-v*v)
    if tau == 0:
        assert r1 == 0 and r0 == F(-27796,225)
    else:
        root = (-r0/r1-z-tau)/B
        assert v11(r1) == 0 and root < 0 and root.denominator != 1
    print(B, "verified")

check(119,0,600,320,642651922246840,95232996819,1734000)
check(901,782,5130,2736,1509241678565230807268500577701466910,
      1448714210346302573535916870300023073,123745176)
check(7,0,40,0,0,F(40,7),6000)
