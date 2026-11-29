from functools import cache
from hashlib import sha256
from json import dumps
from pathlib import Path
import ramified as native

assert sha256(Path(native.__file__).read_bytes()).hexdigest() == (
    "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40")
p, q = 11, 11**10
X = (1,18,56,28,42,26,33,110,70,85,5,60,13,95,88,11,
     51,39,68,104,46,95,88,11,47,43,119,105,101,84,88,11)
P = (179,397,6,389,28,18,2)
PU = (55,136,1,135,10,6,1)
PV = (127,150,10,125,9,7,0)
H = ((-11,-33,0,-33,0,0,0),(-11,-22,0,-11,0,0,0),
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
inv([tuple(v//p for v in h) for h in H[:6]]
    + [tuple(v//(p*p) for v in H[6])])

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

def nodes(weights,B):
    if not weights:
        yield ()
    else:
        w,*rest = weights
        for a in range(B//w+1):
            for b in nodes(rest,B-a*w):
                yield (a,*b)

for U,V,*y in nodes((2,2,3,3,3,3,3,3,4),7):
    h = y[0]+2*y[1]-30+15*U+19*V
    assert raw(U,V,tuple(y))[0][27]%p**8 == p**7*(10*h*h%p)

for U,V,z,y,*tail in nodes((2,2,4,3,3,3,3,3,4),7):
    eta = (30-15*U-19*V-2*y+p*z,y,*tail)
    h = (y-10+5*U+6*V)*(y-10+6*U+6*V)
    assert raw(U,V,eta)[0][15]%p**8 == p**7*(h%p)

def head(U,V,b,z):
    return (10+(-5+2*b)*U-7*V+p*z[0],
            10+(-5-b)*U-6*V+p*z[1],*z[2:])

for b in (0,1):
    for U,V,*z in nodes((2,2,4,4,3,3,3,3,4),9):
        f,_ = raw(U,V,head(U,V,b,z))
        assert (f[29]-55*f[27])%q == p**9*((1+b)*U**3%p)

for V,*z in nodes((2,4,4,3,3,3,3,4),8):
    ell = 10+5*V+dot((3,2,4,8,1),z[2:])
    f,_ = raw(0,V,head(0,V,0,z))
    assert f[27]%p**9 == p**8*((7+6*ell**2)%p)
assert all((7+6*a*a)%p for a in range(p))

eta = (1,3,0,0,2,10,10)
def value(d):
    f,x = raw(3,0,tuple(a+p*b for a,b in zip(eta,d)))
    assert all(f[i]%p**8==0 for i in O)
    return tuple(f[i]//p**8%p for i in O),x

base = value((0,)*7)[0]
C = [tuple(a-b for a,b in zip(value(e(7,j))[0],base)) for j in range(7)]
M = list(zip(*C))
for d in nodes((1,)*7,2):
    assert value(d)[0] == tuple((a+dot(row,d))%p for a,row in zip(base,M))
inv([row[:3] for row in M[:3]])
assert all(not any(v%p for v in row) for row in M[3:])
K = ((0,0,2,1,0,0,0),(0,0,0,0,1,0,0),
     (0,0,3,0,0,1,0),(0,0,3,0,0,0,1))
assert all(dot(row,d)%p == 0 for row in M for d in K)

f,x = value((9,3,7,0,0,0,0))
x9 = tuple(v%p**9 for v in x)
assert not any(f) and not any(F(x9,p**9)) and F(x9,q)[29] == 10*p**9
digest = sha256((dumps(x9,separators=(",",":"))+"\n").encode()).hexdigest()
assert digest == "9568fed7c5e3a4ec81ca11bb7f0fb2c260c4eaaaab2965ce45754bbac8ac2b87"
print(digest, p**31, 0, raw.cache_info().misses)


# Independent literal representatives across every U,V and both head classes.
from itertools import product
for b,U,V in product(range(2),range(p),range(p)):
    z = tuple((j*j+(U+1)**2*j+3*V+b)%p for j in range(7))
    f,_ = raw(U,V,head(U,V,b,z))
    assert (f[29]-55*f[27])%q == p**9*((1+b)*U**3%p)
    if U==0:
        assert f[27]%p**9
assert p**4 * p**(6*(9-5)+(9-6)) == p**31
print('All 242 native (head, U, V) representative checks PASS.')
