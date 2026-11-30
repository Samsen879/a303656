from fractions import Fraction
from math import gcd, isqrt, prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
T = 2*prod(p*p for p in P)
k = 8732953510580026147810689787569370037240378698023
for p in range(3,101400,4):
    if any(p%d==0 for d in range(3,isqrt(p)+1,2)):
        continue
    a = [pow(3,c//2,p) for c in C]
    roots = {x for v in a for x in (v,-v%p)}
    s = next(s for s in range(15) if (a[3]+2*s*s)%p not in roots)
    k += T*((s-k)*pow(T,-1,p)%p)
    T *= p
assert (T.bit_length(),k.bit_length(),k>>(73200-64),k%2**64) == (
    73201,73200,11018518487015651349,17396238690116892453)

b = 3**46189
K = isqrt((isqrt(2*b**4+25)-b*b)//2)
assert 0<k<T and (K-k)//T==88
A = [3**c for j,c in enumerate(C,1) if j!=4]
lo,hi = min(A),max(A)

def gap(U,p,q):
    m = p*p+q*q
    for a in A:
        w = m*m*(U*U-a)
        h = isqrt(w)
        if not (256*h+1)**2 <= 256**2*w <= (256*h+255)**2:
            return False
    return True

def f(U,x):
    return 2*U*x*x/(1+x*x)

def convergents(U,D,Q):
    N = D*(2*U-D)
    root = isqrt(N)
    P,S = 0,2*U-D
    p0,p1,q0,q1 = 0,1,1,0
    while S:
        a = (P+root)//S
        p0,p1,q0,q1 = p1,a*p1+p0,q1,a*q1+q0
        if q1>Q:
            return
        yield p1,q1
        v = a*S-P
        if root*root==N:
            P,S = S,root-v
            N = root = 0
        else:
            assert (N-v*v)%S==0
            P,S = v,(N-v*v)//S

for t in range(89):
    U = b*b+2*(k+t*T)**2
    Q = isqrt(U)//128
    assert Q>=2**24 and 256**2*Q*Q>=U
    assert lo*Q*Q>=8192*U and 2048*hi*Q<=U
    assert 12*hi<U and 10000*(U*U-hi)>9801*U*U

for t,low in ((0,2534138955),(1,67265501),
              (73,2543325070),(88,908442116)):
    U = b*b+2*(k+t*T)**2
    Q = isqrt(U)//128
    q = (Q+1)//2
    q += (1-q)%3
    p = (q-1)//3
    assert Q<=2*q<=2*Q and 2*p<=q<=4*p and gcd(p,q)==1
    assert gap(U,p,q)
    x = Fraction(p,q)
    L,H = f(U,x-Fraction(3,U)),f(U,x+Fraction(3,U))
    d = f(U,x)
    D = (2*d.numerator+d.denominator)//(2*d.denominator)
    assert H-L>2 and L<D<H
    assert (p,q) in convergents(U,D,Q)
    assert D%2**32==low
    print(t,D.bit_length(),low)

assert 2*17*41-81-17**2==32**2
assert 3*24+4*32==5*40
print("PASS: common positive-density gaps; exact anchor membership")
