from array import array
from collections import defaultdict
from fractions import Fraction as F
from math import isqrt

def group_gate(b):
    B, Y, M = 2**b, 35801, 10**24
    spf = array("I", range(B+1))
    for p in range(2,isqrt(B)+1):
        if spf[p] == p:
            for q in range(p*p,B+1,p):
                if spf[q] == q:
                    spf[q] = p

    def factors(n):
        while n > 1:
            p = spf[n]
            yield p
            while n % p == 0:
                n //= p

    D = defaultdict(lambda: F(1))
    used = 0
    for q in range(Y+1,B+1):
        if q % 4 != 3 or spf[q] != q:
            continue
        k = (q-1)//2
        for r in factors(k):
            while k % r == 0 and pow(9,k//r,q) == 1:
                k //= r
        if k == 1:
            continue
        r = max(factors(k))
        assert pow(9,k,q) == 1 and pow(9,k//r,q) != 1
        D[r] *= F(q-2,q-1)
        used += 1

    total, dp = 0, [0]*50
    for r,d in D.items():
        w = (1-F(1,r))*(1-d)*M
        total += w.numerator//w.denominator
        top = -(-w.numerator//w.denominator)
        cost = r.bit_length()-1
        for j in range(49,cost-1,-1):
            dp[j] = max(dp[j],dp[j-cost]+top)

    v = F(total-dp[49],M)
    assert v > 0
    g = 10**9/(1+v+v*v/2)
    return used,len(D),total,dp[49],-(-g.numerator//g.denominator)

assert group_gate(20) == (
    39158,10932,138922128257252082756581,8300910733819975015548,877845847)
assert group_gate(24) == (
    537193,122724,229928505322716410492264,9583367422676032597847,803457356)

print("PASS two exact shared-order group knapsacks")
