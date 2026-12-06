from fractions import Fraction as F
from itertools import product

def norm(z):
    return sum(x*x for x in z)

B, a = 18981, 348075
M = 4*84**2*2**(2*B)
assert 2*M < 2**(a-7)
assert F(19,10)**2 + F(1,100) < 4

small = list(product(range(-2,3), repeat=2))
ns = {norm(z) for z in small}
assert [j for j in range(4) if j in ns and j+3 in ns] == [1,2]
assert {z for z in small if norm(z)==4} == {
    (2,0),(-2,0),(0,2),(0,-2)
}

def sqdiff(a,b):
    diag = tuple((x*x-y*y)%4 for x,y in zip(a,b))
    cross = tuple(2*(a[i]*a[j]-b[i]*b[j])%4
                  for i,j in ((0,1),(0,2),(1,2)))
    return diag+cross

bits = list(product(range(2),repeat=3))
shapes = {sqdiff(a,b) for a,b in product(bits,repeat=2)}
assert (1,3,1,0,0,0) not in shapes
assert (3,1,3,0,0,0) not in shapes

# Exact four-high-variable identity with z omitted.
for Y,X0,X1,X2 in product(range(5),repeat=4):
    A=2*(X0*X0-X1*X1-X2*X2-X1*X2)
    G=((A+Y*Y,Y*X0),
       (A+2*Y*Y,Y*(2*X2+X1)),
       (A+2*Y*Y,Y*(X2+2*X1)))
    assert [norm(f)-norm(G[0]) for f in G[1:]] == [
        3*Y*Y*(Y*Y+X0*X0-x*x) for x in (X1,X2)
    ]

d=(1,2,2)
e=(-5,-3,-3)
rho=((14,30),(7,38),(7,58))
for i in (1,2):
    assert (d[i]**2-d[0]**2,
            2*(d[i]*e[i]-d[0]*e[0]),
            e[i]**2-e[0]**2)==(3,-2,-16)
assert 3*25-2*5-16==7**2

def nums(Y,z,X):
    return [(Y*Y*(d[i]*z+e[i])+z*rho[i][0],
             4*Y*X[i]+z*rho[i][1]) for i in range(3)]

for X2,h2,target in ((3,10,F(44)),(1,2,F(1500,49))):
    coords=[tuple(F(t,70) for t in f) for f in nums(5,5,(3,1,X2))]
    assert [h+norm(w) for h,w in zip((34,26,h2),coords)] == [44,44,target]

r=nums(-1,1,(0,0,0))
assert [norm(w)-norm(r[0]) for w in r[1:]] == [480,2400]
print("PASS s3 platforms [1, 2], mod4 veto [1, 3, 1], "
      "high-only 625, literal 44, failed 1500/49, T=0 [480, 2400]")
