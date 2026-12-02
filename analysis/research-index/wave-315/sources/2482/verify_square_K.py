from fractions import Fraction as F
from itertools import product
from math import gcd

w = 145136801226917022041956472894336429954
a,b,c = 11000*w*w+35600*w-15989,40000*w*w-492800,-640000
u,v = F(3*b-a*a,3),F(2*a**3-9*a*b+27*c,27)
D = -27*v*F(11*(391600*w+782401),3)

def mod(x,m):
    a,b = F(x).as_integer_ratio()
    return a*pow(b,-1,m)%m

p = 29
U,V = mod(u,p),mod(v,p)
assert (U,V,mod(D,p*p)) == (22,0,24*p)
assert pow(mod(-u/3,p),14,p) == 28
assert all((3*r**4+6*U*r*r+12*V*r-U*U)%p for r in range(p))
assert all(mod(x**3+u*x+v,19) for x in range(19))

P = ((1,1,1,1),(2,1,1),(2,2),(3,1),(4,))
def odd(row): return sum(e%2 for e in row)
def cost(row): return 4-len(row)

assert {tuple(sorted(rows)) for rows in product(P,repeat=4)
        if sum(map(odd,rows))==4 and sum(map(cost,rows))<=6} == {
    ((1,1,1,1),(2,2),(2,2),(2,2)),
    ((2,1,1),(2,1,1),(2,2),(2,2)),
}
assert {pole for pole in ((4,),(2,2)) for row in P
        if sum(3-gcd(3,e) for e in pole)+2*odd(row)==4
        and cost(pole)+2*cost(row)<=6} == {(2,2)}
print("PASS")
