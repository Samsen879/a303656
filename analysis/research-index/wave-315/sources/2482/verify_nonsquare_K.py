from fractions import Fraction as F
from itertools import product
from math import gcd

w = 145136801226917022041956472894336429954
a,b,c = 11000*w*w+35600*w-15989,40000*w*w-492800,-640000
u,v = F(3*b-a*a,3),F(2*a**3-9*a*b+27*c,27)
D = -27*v*F(11*(391600*w+782401),3)

def mod(x,m):
    n,d = F(x).as_integer_ratio()
    return n*pow(d,-1,m)%m

p = 29
U = mod(u,p)
assert (U,mod(v,p*p),mod(D,p*p)) == (22,8*p,24*p)
assert pow(32*U%p,14,p) == pow(-2%p,14,p) == p-1

# Exact elimination identities. Each cleared identity has degree at most four.
for x in range(1,6):
    r = -(x*x+u)/(2*x)
    P = -x**3-3*r*x*x-3*u*x-u*r-4*v
    assert 2*x*P == (x*x-u)**2-8*v*x
    B = x
    s = -u-4*v/B
    C = u-(F(B*B,4)+2*s)/3
    assert 12*B*B*(s*s+u*C-2*B*v) == (
        -u*B**4-24*v*B**3+32*u*u*B*B+128*u*v*B+192*v*v)

partitions = ((1,1,1,1),(2,1,1),(2,2),(3,1),(4,))
def cost(rows):
    return sum(4-len(row) for row in rows)
def ram(rows,e):
    return sum(e-gcd(e,m) for row in rows for m in row)
def profiles(pole,finite_budget,max_triples):
    out = set()
    for n in range(max_triples+1):
        for triples in product(partitions,repeat=n):
            for doubles in product(partitions,repeat=finite_budget-2*n):
                if cost((pole,)+triples+doubles)<=6 and (
                    ram(triples,3)+ram(doubles,2)==4
                ):
                    out.add((tuple(sorted(triples)),tuple(sorted(doubles))))
    return out

assert profiles((4,),3,1)=={(((3,1),),((2,1,1),))}
assert profiles((2,2),4,2)=={(((3,1),(3,1)),())}
print("PASS")
