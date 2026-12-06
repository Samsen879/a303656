from collections import defaultdict
from math import gcd, isqrt

def rows(C,M,count):
    D = M*C
    a0 = isqrt(D)
    assert a0*a0 < D
    a,u,Q = a0,0,1
    old,p,prev,q = 0,1,1,0
    for i in range(count):
        old,p = p,a*p+old
        prev,q = q,a*q+prev
        u = a*Q-u
        Q,r = divmod(D-u*u,Q)
        assert r == 0 and Q > 0
        sign = 1 if i%2 else -1
        assert p*p-D*q*q == sign*Q
        yield M,i,sign,Q,p,q
        a = (a0+u)//Q

def signature(n):
    out = []
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        u,e = n,0
        while u%p == 0:
            u //= p
            e ^= 1
        out.append((e,u%8 if p==2 else pow(u%p,(p-1)//2,p)))
    return tuple(out)

def compare(C,U,V):
    _,_,s,Q,p,_ = U
    _,_,t,R,q,_ = V
    g = gcd(Q,R)
    A,B = Q//g,R//g
    a,b = isqrt(A),isqrt(B)
    if a*a != A or b*b != B:
        return None
    x,y = p*b%C,q*a%C
    assert (x*x-s*t*y*y)%C == 0
    if s != t:
        r = x*pow(y,-1,C)%C
        assert (r*r+1)%C == 0
        return "minus",r
    d,e = gcd(x-y,C),gcd(x+y,C)
    assert d*e == C and gcd(d,e) == 1
    return "plus",min(d,e)

def inspect_literal(C):
    bins = defaultdict(list)
    count = matches = 0
    scaled = defaultdict(int)
    for M in (1,441,39929,441*39929):
        for U in rows(C,M,1024):
            _,_,_,Q,p,q = U
            assert gcd(Q,C) == 1 and isqrt(Q)**2 != Q
            bucket = bins[signature(Q)]
            for V in bucket:
                count += 1
                hit = compare(C,V,U)
                if hit is None:
                    continue
                matches += 1
                H,_,_,_,r,s = V
                assert hit == ("plus",1) and M == 441*H
                assert p*s == 21*r*q
                scaled[H,M] += 1
            bucket.append(U)
    assert (len(bins),count,matches) == (3506,608,511)
    assert dict(scaled) == {(1,441):265,(39929,441*39929):246}
    print("literal",len(bins),count,matches,dict(scaled))

def gauss_gcd(C,r):
    a,b,c,d = C,0,r,1
    while c or d:
        N = c*c+d*d
        x = (2*(a*c+b*d)+N)//(2*N)
        y = (2*(b*c-a*d)+N)//(2*N)
        a,b,c,d = c,d,a-x*c+y*d,b-x*d-y*c
    assert a*a+b*b == C
    return a,b

def factor_control():
    M = 39929
    a = 3*2**414+666
    r = (2*a+25*((-4*a)*pow(25,-1,1597)%1597))%39925
    b0 = isqrt(M*a*a)+1
    b = b0+(r-b0)%39925
    d,e = divmod(b*b-M*a*a,39925)
    C = a*a+d
    assert e == 0 and C.bit_length() == 832 and gcd(C,d) == 1
    U = next(rows(C,1,1))
    V = next(rows(C,M,1))
    assert U[2:5] == (-1,d,a) and V[2:5] == (-1,4*d,b)
    assert isqrt(d)**2 != d
    tag,f = compare(C,U,V)
    g = C//f
    assert tag == "plus" and (f.bit_length(),g.bit_length()) == (413,419)
    assert gcd(f,g) == 1 and f*g == C
    assert {f,g} == {(b-2*a)//25,(b+2*a)//1597}
    print("832-bit factor control",f,g)

def gaussian_control():
    M = 441
    lo = 3*2**414
    a = lo+((-pow(42,-1,445)-lo)%445)
    if a%2:
        a += 445
    d = (42*a+1)//445
    C = a*a+d
    b = 21*a+1
    assert C.bit_length() == 832 and gcd(C,d) == 1
    U = next(rows(C,1,1))
    V = list(rows(C,M,2))[1]
    assert U[2:5] == (-1,d,a) and V[2:5] == (1,4*d,b)
    tag,r = compare(C,U,V)
    assert tag == "minus"
    a,b = gauss_gcd(C,r)
    assert gcd(a,b) == 1
    print("832-bit Gaussian control",a,b)

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r == 0 and C.bit_length() == 832
inspect_literal(C)
factor_control()
gaussian_control()
