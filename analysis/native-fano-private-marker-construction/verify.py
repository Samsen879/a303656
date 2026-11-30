from math import isqrt, prod, gcd

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
I = (3,7,11,19,23,31)
S = (
    (89,149,157,257,101,113,0,61,173,109,233,229,197,277),
    (293,269,313,349,281,337,0,181,389,401,317,373,461,509),
)
b = 3**46189
H = 25+b**4
A = [3**(c//2) for c in C]
D = [(b*b+s*a)//2 for a in A for s in (-1,1)]

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def add(k,M,r,m):
    return k+M*((r-k)*pow(M,-1,m)%m), M*m

Q = [p for row in S for p in row if p]
assert len(set(D))==14 and D[6]==0
assert len(set(Q))==26 and set(Q).isdisjoint(P+I+(43,))
assert all(prime(p) and p%4==1 for p in P+tuple(Q))

k = 8732953510580026147810689787569370037240378698023
T = 2*prod(p*p for p in P)
for p in I:
    r = next(x for x in range(15) if all((x*x+d)%p for d in D))
    k,T = add(k,T,r,p)

def address(p,i):
    assert D[i]%p and all((D[i]-d)%p
                         for j,d in enumerate(D) if j!=i)
    r = next(r for r in range(1,p) if (r*r+D[i])%p==0)
    return r+(p if (r*r+D[i])%(p*p)==0 else 0)

def safe(p):
    return next(r for r in range(28) if all((r*r+d)%p for d in D))

K = []
for t in range(2):
    x,M = k,T
    for owner,row in enumerate(S):
        for i,p in enumerate(row):
            if p:
                r = address(p,i) if owner==t else safe(p)
                x,M = add(x,M,r,p*p)
    x,M = add(x,M,address(43,4) if t==0 else safe(43),43**2)
    K.append(x)
    assert 0<x<M<b//3
    U = b*b+2*x*x
    n = 25+U*U
    assert H<n<2*H and n-H==(2*x*b)**2+(2*x*x)**2
    assert U%16==11
    for p in I:
        assert all((x*x+d)%p for d in D)
    for i,p in enumerate(P,1):
        for j,a in enumerate(A,1):
            r = (U*U-a*a)%(p*p)
            assert r and (r%p==0)==bool((i&j).bit_count()%2)
    print(t,M.bit_length(),x.bit_length(),x%2**32)

assert K[0]!=K[1]
for t,row in enumerate(S):
    for i,p in enumerate(row):
        if p:
            for u,x in enumerate(K):
                for j,d in enumerate(D):
                    r = (x*x+d)%(p*p)
                    assert (r%p==0)==(t==u and i==j)
                    if t==u and i==j:
                        assert r

U = b*b+2*K[0]**2
assert prime(43) and 43%4==3
assert (U*U-A[2]**2)%(43**2)==38*43
assert all((K[1]**2+d)%43 for d in D)

m = [c//4 for c in C]
assert [m[3]//gcd(m[3],x) for j,x in enumerate(m) if j!=3] == [
    187,143,209,247,323,221]
print("PASS: two unscaled endpoints, 26 private split markers, v43=1")
