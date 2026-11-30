from math import isqrt, prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)

def prime(p):
    return p > 1 and all(p%d for d in range(2,isqrt(p)+1))

assert all(prime(p) for p in P)
I = [p for p in range(3,101400,4) if prime(p)]
M = prod(p*p for p in P)
k,T = 8732953510580026147810689787569370037240378698023,2*M
for p in I:
    a = [pow(3,c//2,p) for c in C]
    roots = {x for v in a for x in (v,-v%p)}
    s = next(s for s in range(15) if (a[3]+2*s*s)%p not in roots)
    k += T*((s-k)*pow(T,-1,p)%p)
    T *= p
assert (T.bit_length(),k.bit_length(),k>>(73200-64),k%2**64) == (
    73201,73200,11018518487015651349,17396238690116892453)

b = 3**46189
U = b*b+2*k*k
H = 25+b**4
K = isqrt((isqrt(2*b**4+25)-b*b)//2)
assert 0<k<T and (K-k)//T == 88 and 194*T < b
assert U%16 == 11 and U%3 == 2 and T%9 in (3,6)
for t in (0,88):
    z = k+t*T
    u = b*b+2*z*z
    assert H<25+u*u<=2*H
    assert u*u-b**4 == (2*z*b)**2+(2*z*z)**2
for i,p in enumerate(P,1):
    for j,c in enumerate(C,1):
        r = (U*U-pow(3,c,p*p))%(p*p)
        assert r and (r%p==0) == bool((i&j).bit_count()%2)

mods = [(2,2),(3,3)] + [(p,p) for p in I if p>3] + [(p,p*p) for p in P]
for j,maximum in zip((1,2,3,5,6,7),(13,12,13,19,14,15)):
    c = C[j-1]
    a = 3**(c//2)
    d,m,largest = 0,1,0
    for p,q in mods:
        if p < 5:
            h = int(p==2)
        else:
            A,V = pow(3,c,p),U%p
            h = next(s for s in range(1,20)
                     if pow((2*s*s*V-A-s**4)%p,(p-1)//2,p)==1)
            largest = max(largest,h)
        d += m*((h-d)*pow(m,-1,q)%q)
        m *= q
    assert m==T and largest==maximum
    d = min((x for x in (d-T,d,d+T) if x%9 in (3,6)),key=abs)
    D = d*d
    f = 2*D*U-a*a-D*D
    assert 0<abs(d)<T and d%2 and 37636*D<U
    assert f%32==4 and f%27==9
    assert all(pow(f,(p-1)//2,p)==1 for p,q in mods if p>3)
    for t in range(89):
        delta = 2*t*T*(2*k+t*T)
        value = f+2*D*delta
        assert isqrt(value)**2 != value
    print(j,largest,D.bit_length())

p = 86975743
assert prime(p) and p%4==3
assert (U*U-pow(3,C[1],p*p))%(p*p)==11241147*p
assert [t for t in range(89)
        if ((b*b+2*(k+t*T)**2)**2-pow(3,C[1],p))%p==0] == [0]
print("PASS: six local axis displacements, 534 nonsquares, sharp p^2 veto")
