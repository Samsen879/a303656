from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod
import menus50 as M
import weighted as W

S = M.S | {659, 827, 1231, 1291}

def profile(p, a, b, c, d):
    H = defaultdict(Counter)
    X = [pow(3, c+2*x, p) for x in range(a)]
    Y = [pow(5, d+18*y, p) for y in range(b)]
    for x, u in enumerate(X):
        for y, v in enumerate(Y):
            H[(u+v) % p][x % 7, y % 7] += 1
    return H

def cap(c, d):
    L = profile(547, 7, 91, c, d)
    R = profile(967, 161, 161, c, d)
    A = sorted(((529*sum(h.values()), t) for t,h in L.items()), reverse=True)
    B = sorted(((13*sum(h.values()), t) for t,h in R.items()), reverse=True)
    def overlap(i, j):
        return sum(n*R[j][z] for z,n in L[i].items())
    u = 0
    for a,i in A:
        if a+B[0][0] <= u:
            break
        for b,j in B:
            if a+b <= u:
                break
            u = max(u, a+b-overlap(i,j))
    s = A[0][0]+B[0][0]
    if (c,d) == (1,0):
        assert (u,s,overlap(0,0)) == (5773,5796,23)
    if (c,d) == (0,0):
        assert (u,s,overlap(206,5)) == (2532,2532,0)
    return F(u,336973), F(s,336973)

def pair_caps(R):
    assert (R[547],R[967])==((7,91),(161,161))
    for p in (547,967):
        assert pow(5,18*698,p)==pow(5,6,p)
    key={(c,d):cap(c,d) for c in range(2) for d in range(6)}
    return {(c,d):key[c,d%6] for c in range(2) for d in range(18)}
