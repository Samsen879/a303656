from fractions import Fraction as F
from math import isqrt

L, n0 = 2940465204810, 1339546211
p, q, r, T = 431, 43, 947, 473
s0 = 3**10 + 5**8
assert n0 - s0 == 1036**2 + 36579**2
assert s0 % 23 == 1 and 23**2 * 22 == 11638
for p0 in (23, p, q, r):
    assert p0 % 4 == 3 and all(p0 % d for d in range(2, isqrt(p0)+1))
for b in (3, 5):
    z = pow(b, L, r)
    assert pow(z, T, r) == 1 and pow(z, 11, r) != 1 and pow(z, 43, r) != 1

def axis(b, e, m):
    step, x = pow(b, L, m), pow(b, e, m)
    result = []
    for _ in range(T):
        result.append(x)
        x = x * step % m
    return result

reads = [(axis(3, 10, m), axis(5, 8, m)) for m in (p, q*q, r)]
C = [[0]*r for _ in range(q)]
for x in range(T):
    for y in range(T):
        z, w, t = (a[x] + b[y] for a, b in reads)
        if (z-n0) % p:
            digit = (w-s0) % (q*q)
            assert digit % q == 0
            C[digit//q][t % r] += 1

A = list(map(sum, C))
B = [sum(col) for col in zip(*C)]
K, U, V = sum(A), sum(a*a for a in A), sum(b*b for b in B)
W = sum(c*c for row in C for c in row)
assert (K, U, V, W) == (223245, 1159084047, 52683895, 1418373)
assert B[0] == 0
assert F(K*K*W-U*V, q*q*r*K**4) == F(
    3983946884, 1800359225818127481375)
D = (F(q-1,q) * (1+F(1,q))**2 * (F(V,K*K)-F(1,r))/r
     + F(W*r-U, q*q*r*r*K*K))
assert D == F(43872263408, 35894971411069723425)
P = 1+F(4323174453243645796742668742119343,90295787251603282549463042762501640)
assert F(4796795906,10**11)<P*(1+F(1,11638))-1<F(4796795907,10**11)
for q in (23,43,59,127,947):
    a,b=1+F(1,q),1-F(1,q*(q-1))
    assert a/q+b*F(q-1,q)==1
    assert a*a/q+b*b*F(q-1,q)==1+F(1,q*q*(q-1))
print("exact coupled physical histogram and universal omitted increment verified")
