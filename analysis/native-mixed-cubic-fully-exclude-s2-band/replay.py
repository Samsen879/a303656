from fractions import Fraction as F
from itertools import product

def norm(z):
    return sum(x*x for x in z)

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def chi(z):
    return sum(z)%2

def mul(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u

# Mod-4 square differences, in the order X1, X2, z.
def sqdiff(a,b):
    diag=tuple((x*x-y*y)%4 for x,y in zip(a,b))
    cross=tuple(2*(a[i]*a[j]-b[i]*b[j])%4
                for i,j in ((0,1),(0,2),(1,2)))
    return diag+cross

r3=list(product(range(2),repeat=3))
assert (3,1,3,0,0,0) not in {
    sqdiff(a,b) for a,b in product(r3,repeat=2)
}
r2=list(product(range(2),repeat=2))
assert all(dot(a,mul((1,1),b))%2==chi(a)*chi(b)
           for a,b in product(r2,repeat=2))

# One row even on both X columns, the other odd on both.
for a,b in product(r2,repeat=2):
    if tuple(x^y for x,y in zip(a,b))!=(1,1):
        continue
    if a!=(0,0) and b!=(0,0):
        continue
    for q in (0,2):
        assert (2*(a[0]*a[1]-b[0]*b[1])+2*q)%4==2
assert all((p+q)%2==0 for p,q in product((1,-1),repeat=2))

# High-only formal control. Separate degrees <=4 give exact interpolation.
for Y,X0,X1,X2 in product(range(5),repeat=4):
    A=(X0+X1)*(X0+X2)
    W=[mul((1,1),w) for w in (
        (A,Y*(X0+X1+X2)),(A+Y*Y,Y*X2),(A+Y*Y,Y*X1))]
    assert [norm(w)-norm(W[0]) for w in W[1:]]==[
        2*Y*Y*(Y*Y+X0*X0-x*x) for x in (X1,X2)]

d=((0,0),(1,1),(1,1))
e=((5,0),(0,3),(0,3))
j=((-25,4),(-29,8),(11,24))
assert 2*5**2+6*5-16==8**2

def nums(Y,z,X):
    h=((0,4*X[0]),(4*X[1],0),(4*X[2],0))
    return [tuple(Y*Y*(z*a+b)+Y*c+z*q
                  for a,b,c,q in zip(dd,ee,hh,jj))
            for dd,ee,hh,jj in zip(d,e,h,j)]

for X2,label,target in ((3,10,F(35)),(1,2,F(97,4))):
    z=[tuple(F(x,80) for x in f) for f in nums(5,5,(3,1,X2))]
    assert [h+norm(w) for h,w in zip((34,26,label),z)]==[35,35,target]
p=nums(-1,1,(0,0,0))
assert [norm(w)-norm(p[0]) for w in p[1:]]==[512,512]
print("PASS lower parity, 625 high-only points, literal 35, failed 97/4")
