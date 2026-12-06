from fractions import Fraction as F
from itertools import product

def norm(x):
    return sum(a*a for a in x)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def chi(x):
    return sum(x)%2

def mul(x,y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])

pi=(1,1)
res=list(product(range(2),repeat=2))
assert all(norm(z)%2==chi(z) for z in res)
assert all(dot(a,mul(pi,b))%2==chi(a)*chi(b)
           for a,b in product(res,repeat=2))
gauss=list(product(range(-2,3),repeat=2))
diags=[z for z in gauss if norm(z)==2]
assert all(z[0]%2==z[1]%2==1 for z in diags)
assert all(z[0]%2==z[1]%2==0 for z in gauss if norm(z)==4)
assert not any(dot(d1,b1)%2==dot(d2,b2)%2 and chi(b1)!=chi(b2)
               for d1,d2,b1,b2 in product(diags,diags,res,res))

# Exact lower endpoint in the homogeneous z-leading identity.
for Y,X0,X1,X2 in product(range(5),repeat=4):
    L=X0+X1+X2
    A=(X0+X1)*(X0+X2)
    W=[mul(pi,w) for w in ((A,Y*L),(A+Y*Y,Y*X2),(A+Y*Y,Y*X1))]
    assert [norm(w)-norm(W[0]) for w in W[1:]]==[
        2*Y*Y*(Y*Y+X0*X0-x*x) for x in (X1,X2)
    ]

# Literal small control with T=Y+Y1 and c=8.
D=((0,0),(1,1),(1,1))
E=((5,0),(0,3),(0,3))
J=((-25,4),(-29,8),(11,24))
assert 2*5**2+6*5-16==8**2
assert 6**2-4*2*(-16)==164

def nums(Y,z,X):
    linear=((0,4*X[0]),(4*X[1],0),(4*X[2],0))
    return [tuple(Y*Y*(z*d+e)+Y*l+z*j
                  for d,e,l,j in zip(dd,ee,ll,jj))
            for dd,ee,ll,jj in zip(D,E,linear,J)]

for X2,h2,expected in [(3,10,F(35)),(1,2,F(97,4))]:
    coords=[tuple(F(v,80) for v in f) for f in nums(5,5,(3,1,X2))]
    assert [h+norm(w) for h,w in zip((34,26,h2),coords)]==[35,35,expected]

q=nums(-1,1,(0,0,0))
assert [norm(f)-norm(q[0]) for f in q[1:]]==[512,512]
print("PASS parity, 625 lower-endpoint points, literal 35, failed 97/4, T=0 gap 512")
