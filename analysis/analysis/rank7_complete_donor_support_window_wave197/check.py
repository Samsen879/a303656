from math import gcd, isqrt, prod

cert = {
    1493659963: (2, [(2,1),(3,2),(1447,1),(57347,1)]),
    111183161769061: (2, [(2,2),(3,1),(5,1),(1489,1),(1244494759,1)]),
    818014947925073: (3, [(2,4),(3686239,1),(13869403,1)]),
    5786102759846023404259: (2, [(2,1),(3,1),(7,4),(491,1),
                                (818014947925073,1)]),
    40578061365692998791169: (19, [(2,12),(3,1),(7,1),(4243,1),
                                  (111183161769061,1)]),
}

def prime(n):
    if n not in cert:
        assert 2 <= n < 2**31
        return all(n % j for j in range(2, isqrt(n)+1))
    a, factors = cert[n]
    return (prod(q**e for q,e in factors) == n-1
            and pow(a,n-1,n) == 1
            and all(prime(q) and gcd(pow(a,(n-1)//q,n)-1,n) == 1
                    for q,e in factors))

def lift(d, p, r, k):
    assert k > 0 and (r*r-r+d) % p == 0
    inv, m = pow(2*r-1,-1,p), p
    for _ in range(1,k):
        r += (-((r*r-r+d)//m)*inv % p)*m
        m *= p
    assert (r*r-r+d) % m == 0
    return r,m

def reduce(a,b,c):
    while True:
        q = (a-b)//(2*a)
        b,c = b+2*a*q,c+b*q+a*q*q
        if a <= c:
            return a,abs(b) if a == c else b,c
        a,b,c = c,-b,a

def key(P, pairs, exponents):
    d,a,r = (P+1)//4,1,0
    for (p,rp),e in zip(pairs,exponents):
        if e:
            u,m = lift(d,p,rp,abs(e))
            if e < 0:
                u = (1-u) % m
            r += a*((u-r)*pow(a,-1,m) % m)
            a *= m
    c,rem = divmod(r*r-r+d,a)
    assert rem == 0
    return reduce(a,1-2*r,c)

def vectors(ps, cap):
    if not ps:
        yield (),1
        return
    p,*tail = ps
    k,w = 0,1
    while w <= cap:
        for e,v in vectors(tail,cap//w):
            yield (k,)+e,w*v
            if k:
                yield (-k,)+e,w*v
        k,w = k+1,w*p

def table(P, pairs, cap, sign):
    out = {}
    for e,w in vectors([p for p,_ in pairs],cap):
        k = key(P,pairs,[3*sign*x for x in e])
        out.setdefault(k,[]).append((e,w))
    return out

z = 3**540+5**270+7986363-3**113-5**200
C,rem = divmod(z,441*39929)
assert rem == 0 and C.bit_length() == 832
P = (isqrt(C)+452)**2-C  # Prior ECPP certificate.
d = (P+1)//4
r,two = lift(d,2,0,214)
ps = (7673,573899,1493659963,
      5786102759846023404259,40578061365692998791169)
assert all(prime(p) for p in ps)
assert r*r-r+d == two*prod(ps) and gcd(prod(ps),C*P) == 1
left = [(2,0),(ps[3],r%ps[3])]
right = [(p,r%p) for p in ps if p != ps[3]]
cap = isqrt(P//3)
L,R = table(P,left,cap,1),table(P,right,cap,-1)
assert (sum(map(len,L.values())),sum(map(len,R.values()))) == (1253,2759)
unit = (1,1,d)
assert L.keys() & R.keys() == {unit}
assert L[unit] == [((0,0),1)] and R[unit] == [((0,0,0,0),1)]
assert sum(1 for _ in vectors((2,)+ps,cap)) == 341763

pairs = [(2,0)]+[(p,r%p) for p in ps]
assert key(P,pairs,(214,1,1,1,1,1)) == unit
assert 4*ps[0]**6 < P
assert key(P,pairs,(642,-3,3,3,3,3)) != unit

assert key(199,[(7,3)],[1]) != (1,1,50)
assert key(199,[(7,3)],[3]) == (1,1,50)
assert 31333**2+199*1304**2 == 1097**3 and gcd(1304,1097) == 1
assert 1097 == 36**2-199 == 16**2+29**2
assert 869 == 11*79 and 869%121 != 0
print("Literal full support excluded through the norm cap. Controls verified.")