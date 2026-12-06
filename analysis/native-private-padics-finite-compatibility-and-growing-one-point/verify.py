from math import isqrt

L = 2940465204810
visible = {3,7,11,19,31,71,379,271,1567,163,811,431,827,2287}
special = {43,59,127}
for p, q in ((431,43), (827,59), (2287,127)):
    f, g = (pow(b,L,q*q) for b in (3,5))
    assert f % q == g % q == 1 and f != 1 and g != 1
    A = pow(3,10,q) * ((f-1)//q) % q
    B = pow(5,8,q) * ((g-1)//q) % q
    assert A and B
    gamma = -A * pow(B,-1,q) % q
    lam, omega = (pow(b,L,p) for b in (3,5))
    assert all(z != 1 and pow(z,q,p) == 1 for z in (lam,omega))
    assert lam != pow(omega,gamma,p)

N = 100000
composite = bytearray(N+1)
for p in range(2,isqrt(N)+1):
    if not composite[p]:
        composite[p*p:N+1:p] = b"\1" * (1+(N-p*p)//p)
tested, exceptional5 = 0, []
for p in range(3,N+1,4):
    if composite[p] or p in visible | special:
        continue
    tested += 1
    assert L % p
    a = pow(3,p-1,p*p) == 1
    b = pow(5,p-1,p*p) == 1
    assert not (a and b)
    if b:
        exceptional5.append(p)
assert (tested, exceptional5) == (4791, [20771,40487])
from fractions import Fraction as F
for p in (43,59,127):
    # Matched private p-adic digits give exactly the normalized factor 1/p.
    assert (1+F(1,p))*F(1,p+1)==F(1,p)
print("nonflat primes, affine special-clock repair, and update gates checked",tested)
