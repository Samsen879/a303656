from functools import cache
from hashlib import sha256
from json import dumps
from pathlib import Path
import ramified as native

assert sha256(Path(native.__file__).read_bytes()).hexdigest() == (
    "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40")
p, q = 11, 11**10
X = (1,62,67,39,9,70,0,110,70,19,104,115,46,51,0,11,
     51,105,112,5,79,51,0,11,47,54,31,83,68,40,0,11)
T = (140,631,22,948,17,39,102)
H = ((-44,-11,0,-11,0,0,0),(-44,0,0,11,0,0,0),(77,22,11,0,0,0,0),
     (22,99,0,110,11,0,0),(44,77,0,55,0,11,0),(44,22,0,55,0,0,11),
     (121,0,0,0,0,0,0))
R = (*range(14),*range(16,26),32)
O = (14,15,26,27,28,29,30,31)
E = lambda n,i: tuple(int(j==i) for j in range(n))
dot = lambda a,b: sum(x*y for x,y in zip(a,b))
add = lambda a,b,s=1: tuple(x+s*y for x,y in zip(a,b))

def F(x,m):
    y = [[native.k[i],*x[8*i:8*i+8]] for i in range(4)]
    return tuple(native.residual(y,m,twist=1))+((x[0]-1)%m,)

def inverse(A):
    n = len(A)
    W = [list(row)+list(E(n,i)) for i,row in enumerate(A)]
    for i in range(n):
        j = next(j for j in range(i,n) if W[j][i]%p)
        W[i],W[j] = W[j],W[i]
        W[i] = [x*pow(W[i][i]%p,-1,p)%p for x in W[i]]
        for j in range(n):
            if j != i:
                W[j] = [x-W[j][i]*y for x,y in zip(W[j],W[i])]
    return [row[n:] for row in W]

Fx = F(X,p*p)
J = [[(y-x)%(p*p)//p for x,y in zip(Fx,F(add(X,E(32,j),p),p*p))]
     for j in range(25)]
L = inverse([[J[j][i] for j in range(25)] for i in R])

@cache
def graph(d):
    x = list(X)
    for j,h in enumerate(zip(*H)):
        x[25+j] = (X[25+j]+p*p*(T[j]+p*dot(h,d)))%q
    for k in range(2,10):
        m, f = p**k, F(x,p**(k+1))
        assert all(f[i]%m==0 for i in R)
        rhs = [f[i]//m for i in R]
        for j,row in enumerate(L):
            x[j] = (x[j]-m*dot(row,rhs))%q
    f = F(x,q)
    assert all(f[i]==0 for i in R)
    return tuple(x),f

def nodes(n):
    es = [E(n,j) for j in range(n)]
    return [(0,)*n]+es+[add(a,b) for i,a in enumerate(es) for b in es[:i+1]]

def D(d):
    f = graph(d)[1]
    assert all(f[i]%p**8==0 for i in O)
    return tuple(f[i]//p**8%p for i in O)

base = D((0,)*7)
M = list(zip(*(add(D(E(7,j)),base,-1) for j in range(7))))
assert all(D(d)==tuple((b+dot(row,d))%p for b,row in zip(base,M))
           for d in nodes(7))
inverse([row[:3] for row in M[:3]])
assert all(not any(x%p for x in row) for row in M[3:])
d0 = (3,1,8,0,0,0,0)
K = ((0,0,3,1,0,0,0),(0,0,10,0,1,0,0),
     (0,0,7,0,0,1,0),(0,0,1,0,0,0,1))
assert not any(D(d0)) and all(dot(a,b)%p==0 for a in M for b in K)

def lift(u):
    return tuple((a+dot(row,u))%p for a,row in zip(d0,zip(*K)))

def carry(u):
    x,f = graph(lift(u))
    assert not any(F(x,p**9))
    return x,f[27],f[29]

for u in nodes(4):
    _,g,h = carry(u)
    assert (g,h)==(p**9*((6+dot((1,3,7,3),u))%p),p**9)
assert [v for v in nodes(5)[:6] if lift(v[1:])[2:]==v]==[(0,1,0,0,0)]
out = [carry(((t-6)%p,0,0,0)) for t in range(p)]
assert [t for x,t,c in out]==[p**9*t for t in range(p)]
assert all(c==p**9 for x,t,c in out)
assert all(sum(t**j*out[t][1] for t in range(1,p))%q==0 for j in range(9))

packed = dumps([x for x,t,c in out[1:]],separators=(",",":"))+"\n"
print(sha256(packed.encode()).hexdigest(),
      (out[7][1]-out[6][1])%q, sum(c for x,t,c in out[1:])%q)



if __name__ == "__main__":
    import sys
    from itertools import product
    if "--full" in sys.argv:
        n = 0
        for u in product(range(p), repeat=4):
            x,g,h = carry(u)
            assert (g,h) == (p**9*((6+dot((1,3,7,3),u))%p),p**9)
            n += bool(g)
        assert n == 13310
        print("Full literal native replay across all 14641 physical digit vectors PASS.")
