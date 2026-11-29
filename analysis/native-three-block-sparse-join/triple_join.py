from itertools import product
from math import lcm, isqrt, prod
from fractions import Fraction as F
from collections import Counter

def order(b,p):
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
    n = (p-1)//2
    v, d = n, 2
    while d*d <= v:
        if v%d == 0:
            while v%d == 0:
                v //= d
            while n%d == 0 and pow(b,n//d,p)==1:
                n //= d
        d += 1
    if v>1:
        while n%v==0 and pow(b,n//v,p)==1:
            n //= v
    return n

def period(p,kx,ky,e):
    out = []
    for b,k in ((9,kx),(25,ky)):
        o = order(pow(b,k,p),p)
        if e==2 and pow(b,k*o,p*p)!=1:
            o *= p
        out.append(o)
    return tuple(out)

def label(kx,ky,i,j,m):
    return (pow(9,kx*i,m)+pow(25,ky*j,m))%m

def setup(kx):
    P = (23,67,5107,24151)
    ky = 19425
    lo = [period(p,kx,ky,1) for p in P]
    hi = [period(p,kx,ky,2) for p in P]
    T = tuple(map(lcm,*lo))
    pinned = [all(t%o==0 for t,o in zip(T,R)) for R in hi]
    omega = lcm(*(o for p in P for o in period(p,1,1,2)))
    m = 4*kx*ky*omega
    Z = 3 if kx==35 else 1
    assert lo==[(11,11),(11,11),(23*Z,1),(Z,23)]
    assert pinned==[True,False,False,False] and T==(253*Z,253)
    assert 9**5<25**4 and 5<9
    for p,a in [(23,114),*zip(P,(22,54,2,2))]:
        H = label(1,1,m,m,p*p)
        assert H==2 and ((a-H)%p or (a-H)%(p*p)==0)
    return ky,T,m

def profiles(kx,ky,target):
    p, q = 23,11
    W = Counter()
    dx = (pow(9,kx*q,p*p)-1)//p
    dy = (pow(25,ky*q,p*p)-1)//p
    assert dx and dy
    for i,j in product(range(q),repeat=2):
        w = 1 if label(kx,ky,i,j,67)==54 else 67
        X,Y = pow(9,kx*i,p*p),pow(25,ky*j,p*p)
        if (target-X-Y)%p:
            W[None] += w
        else:
            a = X*dx*pow(q,-1,p)%p
            b = Y*dy*pow(q,-1,p)%p
            c = ((target-X-Y)//p+a*i+b*j)%p
            inv = pow(a,-1,p)
            W[b*inv%p,c*inv%p] += w
    V = [[W[None] for y in range(p)] for x in range(p)]
    for key,w in W.items():
        if key is not None:
            b,c = key
            assert b
            for y in range(p):
                V[(c-b*y)%p][y] += w
    return W,V

def leaves(kx,ky,Z):
    p = 23
    def at(x,z):
        return x if Z==1 else x+p*((z-x)*pow(p,-1,Z)%Z)
    B = [[1 if label(kx,ky,at(x,z),0,5107)==2 else 5107
          for z in range(Z)] for x in range(p)]
    C = [[1 if label(kx,ky,z,y,24151)==2 else 24151
          for z in range(Z)] for y in range(p)]
    I = list(product(range(p),range(Z)))
    assert [(x,z) for x,z in I if B[x][z]==1]==[(0,0)]
    assert [(y,z) for y,z in I if C[y][z]==1]==[(0,0)]
    return B,C

def moments(V,B,C):
    p,Z = 23,len(B[0])
    d = [121*67,5107,24151]
    S = Counter()
    for x,y,z in product(range(p),range(p),range(Z)):
        w = (V[x][y],B[x][z],C[y][z])
        for k in range(1,8):
            S[k] += prod(w[i] for i in range(3) if k>>i&1)
    return tuple(F(S[k],p*p*Z*prod(d[i] for i in range(3) if k>>i&1))
                 for k in range(1,8))

def sparse(W,B,C):
    p,Z = 23,len(B[0])
    n = 0
    for z in range(Z):
        n += W[None]*sum(b[z] for b in B)*sum(c[z] for c in C)
        for key,w in W.items():
            if key is not None:
                b,c = key
                n += w*sum(B[(c-b*y)%p][z]*C[y][z] for y in range(p))
    return F(n,p*p*Z*121*67*5107*24151)

def literal(kx,ky,T,target):
    X,Y = T
    P = (529,67,5107,24151)
    U = [[pow(9,kx*i,p) for i in range(X)] for p in P]
    V = [[pow(25,ky*j,p) for j in range(Y)] for p in P]
    out = [0]*8
    d = [67,5107,24151]
    for i,j in product(range(X),range(Y)):
        z = (U[0][i]+V[0][j]-target)%529
        a,b,c = [1 if (U[k][i]+V[k][j])%P[k]==r else P[k]
                 for k,r in ((1,54),(2,2),(3,2))]
        if z and z%23==0:
            a = 0
        for k,w in enumerate((a,b,a*b,c,a*c,b*c,a*b*c),1):
            out[k] += w
    return tuple(F(out[k],X*Y*prod(d[i] for i in range(3) if k>>i&1))
                 for k in range(1,8))

for kx in (35,105):
    ky,T,m = setup(kx)
    Z = T[0]//253
    B,C = leaves(kx,ky,Z)
    results = []
    for target,origin in ((22,7441),(114,7575)):
        W,V = profiles(kx,ky,target)
        assert len(W)==7 and W[None]==7441
        assert all(w==67 for key,w in W.items() if key is not None)
        assert V[0][0]==origin
        assert {sum(row) for row in V}=={23*7441+402}
        assert {sum(col) for col in zip(*V)}=={23*7441+402}
        z = moments(V,B,C)
        assert sparse(W,B,C)==z[-1] and literal(kx,ky,T,target)==z
        results.append(z)
    a,b = results
    assert a[:-1]==b[:-1]
    assert a[2]==a[0]*a[1] and a[4]==a[0]*a[3]
    assert (a[5]==a[1]*a[3])==(Z==1)
    assert a[-1]<a[0]*a[5]<b[-1]
    assert b[-1]-a[-1]==F(718414200,22997942553377*Z)
    print("prefix, Z, m, lower box",kx,Z,m,T)
    print("common A B AB C AC BC",*map(str,a[:-1]))
    print("triple",a[-1],b[-1],"delta",b[-1]-a[-1])
