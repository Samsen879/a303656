from math import isqrt

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))

def valuation(n,p):
    k = 0
    while n%p == 0:
        n //= p
        k += 1
    return k

Y, X = 83, 3**64
q1,q2 = [p for p in range(Y+1,108) if p%4 == 3 and prime(p)]
H = 9*q1*q2-1
counts = []
for d in (23,41):
    s = X+5**d
    assert X < s+45 < s+H+1 <= 2*X
    assert (s+45)%216 == (s+H+1)%216 == 11
    assert all(valuation(R,p)%2 == 0 for R in (45,H+1)
               for p in range(3,Y+1,4) if prime(p))
    counts.append((s+H-11)//216-(s-11)//216)
assert 45 == 3**2+6**2
assert valuation(H+1,q1) == valuation(H+1,q2) == 1
assert (q1,q2,H,counts) == (103,107,99188,[459,459])
print(q1,q2,H,counts)
