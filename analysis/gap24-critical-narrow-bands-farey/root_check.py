"""Independent spacing, anchor divisibility, and dyadic exponent controls."""
from fractions import Fraction as F
from math import ceil, floor, gcd
from collections import Counter

T, q = 1000, 29
for low, high in [(F(1, 13), F(1, 13)), (F(2, 29), F(2, 29)+F(4,T)),
                  (F(242,T),F(249,T)), (F(1,701), F(2,701))]:
    by_reduction, by_residue = Counter(), Counter()
    for Q in range(T//2,T+1):
        if Q % q:
            for h in range(ceil(low*Q),floor(high*Q)+1):
                by_residue[(h % q == 0,gcd(h,Q))] += 1
                assert gcd(h,q*Q) == (q if h % q == 0 else 1)*gcd(h,Q)
    for c in range(1,T+1):
        for n in range(ceil(low*c),floor(high*c)+1):
            if gcd(n,c) != 1:
                continue
            for k in range(ceil(F(T,2*c)), T//c+1):
                if (k*c)%q:
                    by_reduction[((k*n)%q == 0,k)] += 1
    assert by_reduction == by_residue
    if low == high:
        assert sum(by_residue.values()) > 0
for b in [F(1,10_000), F(1,88), F(1,87)]:
    for s in [F(1,2_000), F(1,100)]:
        p, n = F(1,12)-b/2-s, F(1,12)-2*b-s
        assert F(7,12)+b/2+p == F(2,3)-s
        assert F(7,12)+2*b+n == F(2,3)-s
        assert F(1,2)+max(p,n) < F(2,3)-s
        assert F(7,12)+b/2+F(1,16) < F(2,3)
        l = F(1,6)-s
        assert max(-F(1,4)+b/2+l, -F(1,4)+3*l/2, F(1,2)+l-F(2,3)) < 0
print("PASS: independent weighted Farey grouping, q divisibility, and exponent margins")
