from fractions import Fraction
from hashlib import sha256
from math import isqrt
from runpy import run_path
from sys import argv

p = run_path(argv[1])
E,S,BASE,pell,W,jac = (p[k] for k in ("E","S","BASE","pell","W","jac"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
x,y = BASE
assert x*x-250*y*y == 1 and x*x > 10**15 and y > 0
assert 0 < E < S and E%128 == S%128 == 64
C = 356*550**2
assert C == 107690000
assert 17602 < 356*10**15
assert (1796+96400)*550**2+C < 10**15

def gap_interval(n, ell):
    x,z = pell(n)
    y,w = pell(n+ell)
    A,B = x*x+44,y*y+44
    assert 625*W(z) == A*A+1100 and 625*W(w) == B*B+1100
    V2 = 1100**2*250*pell(2*ell)[1]**2
    scale = 1 << (B.bit_length()+V2.bit_length()+24)
    low_a = isqrt((A*A+1100)*scale**2)
    low_b = isqrt((B*B+1100)*scale**2)
    lower = B*low_a-A*(low_b+1)
    upper = B*(low_a+1)-A*low_b
    assert 0 < lower <= upper
    return (Fraction(V2*scale**2-upper**2,scale**2),
            Fraction(V2*scale**2-lower**2,scale**2))

for n,ell,I in ((3,2,2*C*pell(2)[0]),(4,2,C),(5,2,1)):
    lo,hi = gap_interval(n,ell)
    assert I-1 < lo <= hi < I
    print("literal strip",n,ell,I)
lo,hi = gap_interval(2,2)
assert hi < 2*C*pell(4)[0]-1
print("outside-strip control",2,2)

a,b = 2*94829,4*94829
assert b == 2*a
assert all((S//q)*(b-a)%q == 0 for q in (7,19,23,31))
assert (E+S*a)%128 == (E+S*b)%128 == 64
assert S*(b-a) < E+S*a < 2*S*(b-a)
assert all(313%d for d in range(2,isqrt(313)+1))
values = [W(pell(E+S*t,313)[1])%313 for t in (a,b)]
assert values == [69,144] and [jac(v,313) for v in values] == [-1,1]
print("frozen",a,b,"mod 313",values)
