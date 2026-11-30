from math import gcd, isqrt
from runpy import run_path

s = run_path("verify_nine.py")
R, M, power = s["R"], s["M"], s["power"]
assert gcd(R,M) == 32*9*7*11*19*23*31
assert R%64 == M%64 == 32
assert all(0 < abs(10*c-d) < p for c,d,p,*_ in s["ROWS"])

def prime(p):
    return p > 1 and all(p%d for d in range(2,isqrt(p)+1))

def order(p,L,factors):
    assert prime(p) and p%4 == 3
    assert power(4*L,p) == (1,0)
    assert all(power(4*(L//r),p) != (1,0) for r in factors)

def tmod(k,q):
    y,w = power(R+M*k,q)
    z = 2*y*w % q
    return (500*z**4+180*z*z) % q

assert prime(6883)
order(302851,11*6883,(11,6883))
order(3583,128*7,(2,7))
order(4259,71,(71,))

assert (tmod(0,302851**2)+10)%302851**2 == 302851*169568
assert R%896 and (R+3*M)%896 == 0
assert M%71 == 0 and R%71 == 40

k = 20487
assert k%6883 == 6721 and k%4 == 3
assert all((R+M*k)%L == 0 for L in (75713,896))
assert [(tmod(k,p)+10)%p for p in (302851,3583,4259)] == [10,10,2103]
assert (2*tmod(k,4259**2)+73)%4259**2 == 4259*4017
print(k, 4*6883, [10,10,2103], 4259*4017)
