from math import gcd, isqrt
from runpy import run_path

s = run_path("verify_nine.py")
R, M, power = s["R"], s["M"], s["power"]
W, V = R+20487*M, 27532*M
assert gcd(W,V) == 27532*gcd(R,M)

def tau(n, S, p):
    a, b = 2, S
    for bit in bin(n)[2:]:
        c, d, e = (a*a-2)%p, (a*b-S)%p, (b*b-2)%p
        a, b = (d,e) if bit == "1" else (c,d)
    return a

for p, L, fs, roots in (
    (499,25,(5,),(219,423)),
    (4603,767,(13,59),(1795,2452)),
):
    assert all(p%d for d in range(2,isqrt(p)+1)) and p%4 == 3
    assert pow(31,(p-1)//2,p) == 1
    assert p not in {row[2] for row in s["ROWS"]}
    assert power(4*L,p) == (1,0)
    assert all(power(4*(L//d),p) != (1,0) for d in fs)
    g = gcd(L,V)
    assert W%g
    h = L//g
    tag = 2*power(4*W*h,p)[0]%p
    assert tag not in (2,p-2)
    assert roots[0] != roots[1]
    assert all((z*z+356*z+19284)%p == 0 for z in roots)
    B = p+1 if pow(10,(p-1)//2,p) == p-1 else p-1
    values = lambda n: tuple(tau(n,z,p) for z in roots)
    assert values(B) == (2,2)
    if p == 499:
        assert values(B//5) == (224,274)
    else:
        assert values(B//gcd(B,20*gcd(W,V))) == (2,1)
        assert tag == 453 and values(h) == (2675,913)
    assert tag not in values(h)
    print(p, L, h, tag, values(h))

p = 4259
assert power(V,p*p) == (1,0)
y,w = power(W,p*p)
z = 2*y*w % (p*p)
assert (2*(500*z**4+180*z*z)+73)%(p*p) == p*4017
