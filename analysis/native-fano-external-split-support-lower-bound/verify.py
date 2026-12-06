from math import isqrt, prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
A = [3**(c//2) for c in C]
M = prod(p*p for p in P)
assert all(p%4 == 1 and all(p%d for d in range(2,isqrt(p)+1))
           for p in P)
F = [prod(p for i,p in enumerate(P,1) if (i&j).bit_count()%2)
     for j in range(1,8)]

def chi(a,p):
    assert a%p
    return int(pow(a,(p-1)//2,p)==p-1)

def vec(a):
    return sum(chi(a,p)<<i for i,p in enumerate(P))

def profile(rr,d):
    ans = 0
    for i,(r,p) in enumerate(zip(rr,P)):
        r %= p*p
        z = p if d%p==0 else 1
        assert r%z==0 and r//z%p
        ans |= chi((r//z)*(d//z),p)<<i
    return ans

base = [profile([1-a*a]*7,d) for a,d in zip(A,F)]
assert base == [15,38,63,80,23,39,103]
t = vec(2)
assert t == vec(3) == 94
assert len({v^b for v in base for b in (0,t)}) == 14
assert all(v not in (0,t) for v in base)

for j,w in ((3,10),(5,101)):
    assert (w&t).bit_count()%2 == 0
    for side in (-1,1):
        for s in range(128):
            rr = [(-1 if s>>i&1 else 1)+side*A[j-1]
                  for i in range(7)]
            d = prod(p for p,r in zip(P,rr) if r%p==0)
            assert (profile(rr,d)&w).bit_count()%2 == 1

def kernel(rows):
    out = []
    for mask in range(1,128):
        value = 0
        for i,v in enumerate(rows):
            if mask>>i&1:
                value ^= v
        if value == 0:
            out.append(mask)
    return out

for u in (5,11,21,27,37,43,53,59):
    rows = []
    for v,a,d in zip(base,A,F):
        r = (u*u-a*a)%64
        assert r%16 == 8
        q8 = (r//8)*d%8
        assert q8 in (1,5)
        rows.append(v^t^(128 if q8==5 else 0))
    assert kernel(rows) == [53]

k = 12042711336670490721619773226098690622811186914782342337
a = A[3]
b = 3**(C[3]//4)
U = a+2*k*k
H,n = 25+a*a,25+U*U
assert H<n<=2*H and U%M==1 and U%16==11 and U%3!=0
assert n-H == (2*k*b)**2+(2*k*k)**2
L,r = divmod(U+a,4*F[3])
assert r==0 and all(L%p for p in P)
assert vec(L) == 14
print("PASS",base,t,vec(L))
