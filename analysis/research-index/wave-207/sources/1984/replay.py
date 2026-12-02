from rank7_theta_trace_corestriction import t, G, J

def ev(cs,x):
    a=0
    for c in reversed(cs): a=a*x+c
    return a

def valuation_7(a):
    assert a
    n=0
    while a%7==0:
        a//=7
        n+=1
    return n

assert [valuation_7(j) for j in J] == [16,8,8,5,0,0,0]
assert valuation_7(ev(G,t)) >= 1

from math import isqrt
from sympy import Poly, Symbol

X = Symbol("X")
J73 = Poly.from_list(J[::-1], X, modulus=73)
assert J73.degree() == 6 and J73.is_irreducible
K0 = isqrt(J[6])
assert K0*K0 == J[6] and K0 % 7
assert t % 7 == 2 and ev(G,t) % 7 == 0
Gp = [i*G[i] for i in range(1,len(G))]
assert ev(Gp,t) % 7 == 5
assert [a % 7 for a in J] == [0,0,0,0,5,3,4]
assert pow(-25,3,7) == 6

def H(x):
    return (t-x)*ev(G,x)*ev(J,x-t)

assert [H(k)%7 for k in range(7)] == [5,4,0,0,1,3,6]
assert all(pow(H(k),3,7) == 6 for k in (0,5,6))

# Modulo 7 the norm is J(k-t)^7 = J(k-t).
sextic = [ev(J,k-t)%7 for k in (1,3,4)]
assert sextic == [6,5,5]
assert all(pow(r,3,7) == 6 for r in sextic)
assert H(1)%7 == 4 and sextic[0] == 6
print("Split-word square norm contradicts every 7-adic ordinate branch.")
