from functools import cache
from hashlib import sha256
from json import dumps
from pathlib import Path
import ramified as native

assert sha256(Path(native.__file__).read_bytes()).hexdigest() == (
    "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40")
p, q = 11, 11**10
X = (1,95,45,17,75,103,66,110,70,30,27,5,101,18,55,11,
     51,94,24,82,13,18,55,11,47,32,86,6,13,7,55,11)
P = (963,981,89,779,46,53,9)
PU = (95,91,9,70,4,5,1)
PV = (127,150,10,125,9,7,0)
H = ((0,11,0,-99,0,0,0),(11,0,0,-33,0,0,0),
     (77,22,11,0,0,0,0),(22,99,0,110,11,0,0),(44,77,0,55,0,11,0),
     (44,22,0,55,0,0,11),(121,0,0,0,0,0,0))
R = (*range(14),*range(16,26),32)
O = (14,15,26,27,28,29,30,31)
e = lambda n,j: tuple(int(i==j) for i in range(n))
dot = lambda a,b: sum(x*y for x,y in zip(a,b))

def F(x,m):
    y = [[native.k[i],*x[8*i:8*i+8]] for i in range(4)]
    return tuple(native.residual(y,m,twist=1))+((x[0]-1)%m,)

def inv(A):
    n = len(A)
    W = [list(row)+list(e(n,i)) for i,row in enumerate(A)]
    for i in range(n):
        j = next(j for j in range(i,n) if W[j][i]%p)
        W[j],W[i] = W[i],W[j]
        s = pow(W[i][i]%p,-1,p)
        W[i] = [s*x%p for x in W[i]]
        for j in range(n):
            if j != i:
                W[j] = [x-W[j][i]*y for x,y in zip(W[j],W[i])]
    return [row[n:] for row in W]

f0 = F(X,p*p)
J = []
for j in range(25):
    x = tuple(a+p*b for a,b in zip(X,e(32,j)))
    J.append([(y-x0)%(p*p)//p for x0,y in zip(f0,F(x,p*p))])
L = inv([[J[j][i] for j in range(25)] for i in R])
B = [tuple(v//p for v in h) for h in H[:6]]
B.append(tuple(v//(p*p) for v in H[6]))
period = inv(list(zip(*B)))[-1]
assert dot(period,PU)%p == dot(period,PV)%p == 0

@cache
def raw(U,V,y):
    x = list(X)
    for j,col in enumerate(zip(*H)):
        x[25+j] = (x[25+j]+p*p*(P[j]+U*PU[j]+V*PV[j]+dot(col,y)))%q
    for a in range(2,10):
        m = p**a
        f = F(x,p*m)
        assert all(f[i]%m==0 for i in R)
        rhs = [f[i]//m for i in R]
        for j,row in enumerate(L):
            x[j] = (x[j]-m*dot(row,rhs))%q
    f = F(x,q)
    assert all(f[i]==0 for i in R)
    return f,tuple(x)

def nodes(weights,budget):
    if not weights:
        yield ()
    else:
        w,*rest = weights
        for a in range(budget//w+1):
            for b in nodes(rest,budget-a*w):
                yield (a,*b)

n8 = list(nodes((2,2,3,3,3,3,3,3,4),7))
for U,V,*y in n8:
    h = y[0]-4*y[1]+24-8*U-5*V
    assert raw(U,V,tuple(y))[0][27]%p**8 == p**7*(10*h*h%p)

def head(U,V,A,z,t):
    return (4+4*A+5*V+p*z,7-2*U+A,*t)

n10 = list(nodes((2,2,3,4,3,3,3,3,4),9))
for U,V,A,z,*t in n10:
    f,_ = raw(U,V,head(U,V,A,z,t))
    assert f[15]%p**8 == p**7*(A*(A-U)%p)
    assert (f[29]-55*f[27])%q == p**9*(U*U*(2*U-A)%p)

n9 = list(nodes((2,4,4,3,3,3,3,4),8))
for V,a,z,*t in n9:
    ell = 6+10*V+dot((4,9,3,1,1),t)
    f,_ = raw(0,V,head(0,V,p*a,z,t))
    assert f[27]%p**9 == p**8*((7+6*ell**2)%p)
assert all((7+6*a*a)%p for a in range(p))

eta = (4,1,0,0,0,8,8)
def value(d):
    f,x = raw(3,0,tuple(a+p*b for a,b in zip(eta,d)))
    assert all(f[i]%p**8==0 for i in O)
    return tuple(f[i]//p**8%p for i in O),x

base = value((0,)*7)[0]
C = [tuple(a-b for a,b in zip(value(e(7,j))[0],base)) for j in range(7)]
M = list(zip(*C))
for d in nodes((1,)*7,2):
    assert value(d)[0] == tuple((a+dot(row,d))%p for a,row in zip(base,M))
W = inv([row[:3] for row in M[:3]])
assert all(not any(v%p for v in row) for row in M[3:])
K = [tuple(-dot(row,[m[j] for m in M[:3]])%p for row in W)+e(4,j-3)
     for j in range(3,7)]
assert [col[2] for col in K] == [5,7,9,4]

f,x = value((0,0,2,0,0,0,0))
x9 = tuple(v%p**9 for v in x)
assert not any(f) and not any(F(x9,p**9)) and F(x9,q)[29]==10*p**9
digest = sha256((dumps(x9,separators=(",",":"))+"\n").encode()).hexdigest()
assert digest == "0e349fcbd5b18d43371fcb13e92aa34f7eec49d5b63403c9b86176c36590d96a"
print(len(n8),len(n10),len(n9),raw.cache_info().misses)
print(digest,p**31,0)


# Independent representatives in both genuine branches and all coarse pairs.
from itertools import product
for U,V,b in product(range(p),range(p),range(2)):
    A=b*U+p*((3*U+V+b)%p)
    z=(U*U+V)%p
    t=tuple((j*j+U*j+V+b)%p for j in range(5))
    f,_ = raw(U,V,head(U,V,A,z,t))
    assert f[15]%p**8==0
    assert (f[29]-55*f[27])%q==p**9*(U*U*(2*U-A)%p)
    if U==0:
        assert f[27]%p**9!=0
assert p**4*p**(6*(9-5)+(9-6))==p**31
print('All 242 native coarse/branch controls PASS.')
