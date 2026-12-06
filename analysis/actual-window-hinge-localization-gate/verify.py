from fractions import Fraction as F
from math import prod

E = F(291803558458345998, 10**24)
alpha = E / (1-E)
beta = F(271772074279126736580-759407019371064967, 10**24) / (1-E)
K7 = F(5599846886281208898725427468173385767431556053,
       5417061162504744415522843213079608981933593750)
a = K7 * (1+F(926977884, 10**12))
m = F(1095,1575) / F(2268000,3220063)
r, z, eta = F(1,140), F(23,4)*beta, F(721,10**6)
assert z < r*m
assert (a-1)*r/(1-r)**2 + (alpha+beta*a/m)/(1-z/(r*m))**2 < eta

C = F(2,3)*2**98
t = F(8,225)*z/F(123,10)
phi = F(193,100)*F(25,36)*94*(F(25,3)/C+F(1475,216)/C**2)
f, G = 1+F(1,10**18), F(225,10**6)
room = F(45320038,10**18)*t/(2*f)-3*F(1,2**220)
assert room > 0 and G*F(9,1000)*phi < room**2
assert eta**2 < F(9,1000)**3

q1 = 13*216*3220063
p, delta = F(1,2048), F(3,2**40)
err = 30*q1/C
assert F(12,13)*F(1095,27*1575) > t > 3*(err+delta)
assert p < eta and p*F(4,9) < F(224201493278458,10**18)
assert err**2 + delta**2*p*(1-p) < phi
assert 2*f*delta*F(2,3)*p*(1-p)*10**18/t > 394000000

def kernel(q):
    counts = [0]*q
    for x in range(q):
        for y in range(q):
            counts[(x*x+y*y) % q] += 1
    return F(max(counts),q), F(sum(c*c for c in counts),q**3)

mx, ms = map(prod, zip(*(kernel(q) for q in (8,27,7,19,31,11,71,13))))
assert mx < 10 and ms/(1-p) < F(369,50)
