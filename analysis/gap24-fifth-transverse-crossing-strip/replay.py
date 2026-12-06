from math import gcd, isqrt

def root(n, k):
    a, b = 0, 1
    while b**k <= n:
        b *= 2
    while a+1 < b:
        m = (a+b)//2
        if m**k <= n:
            a = m
        else:
            b = m
    return a

M = 216*169
T = 5*M*2**300
ts = [100053*T, 134119*T]
certs = [
    [(2,11),(3,2),(5,2),(13,2),(11117,2)],
    [(2,17),(3,2),(5,2),(13,2),(71,2),(1889,2)],
]
norms = []
for t, cert in zip(ts, certs):
    p, F = 26*t*t+10*t+1, 10*t
    assert F*F > p and (p-1) % F == 0
    rem = F
    for r, a in cert:
        assert all(r % d for d in range(2, isqrt(r)+1))
        while rem % r == 0:
            rem //= r
        assert pow(a,p-1,p) == 1 and gcd(pow(a,(p-1)//r,p)-1,p) == 1
    assert rem == 1
    norms.append(2*p)

Q, R = norms
s = root((20*ts[0]//3)**5, 6)
X, H = s**3, s*s
h = M*(root(X**7,30)//(100*M))
def A(Q, x):
    return Q*(x+48-Q)-576
p0, q0 = h*h*A(R,2*X), A(Q,2*X)
p1, q1 = h*h*A(R,3*X), A(Q,3*X)
L = isqrt(p0//q0)
L += L*L*q0 < p0
U = isqrt(p1//q1)
assert (L-1)**2*q0 < p0 <= L*L*q0
assert U*U*q1 <= p1 < (U+1)**2*q1
assert U-L+1 == 293223 and U < root(X,4)

from fractions import Fraction as F
for t,N in zip(ts,norms):
    c,q=4*t+1,6*t+1
    assert c*c+q*q==N and q<=2*c and 4*c<=3*q and gcd(c,q)==1
    assert gcd(q,M)==1 and c%M==q%M==1
    for a0,b0,phase in [(223,199,73),(61,37,181)]:
        b=b0+M*(((-24*pow(c,-1,q)-b0)*pow(M,-1,q))%q)
        for sign in (-1,1):
            level=sign*(6*isqrt(X)//5)
            b1=b+(level-b+M*q-1)//(M*q)*(M*q)
            a=(24+b1*c)//q
            w=(a-q)**2+(b1+c)**2
            D0=a*c+b1*q
            assert a*q-b1*c==24 and a%M==a0 and b1%M==b0
            assert w%(4*216)==4*phase and w%13==0 and w%169
            m=w//4
            assert X<=3*(m-H) and m<=X and sign*D0>0
            assert D0**2==N*(4*m+48-N)-576
cq=Q+F(576,Q); cr=R+F(576,R)
def level(n):
    return (F(h*h*(R*R+576)-n*n*(Q*Q+576),h*h*R-n*n*Q)-48)/4
assert level(L-1)<F(X,2)<=level(L)<=level(U)<=F(3*X,4)<level(U+1)
for n in (L,U):
    S=4*level(n)+48
    assert S-cq>0 and F(h*h,Q)/(S-cq)==F(n*n,R)/(S-cr)
    assert (F(h*h,Q)/(S-cq))*(cr-cq)**2==F(h*h*R-n*n*Q,Q*R)*(cr-cq)
r=F(1,30)
assert r/40==F(1,1200)
assert 6*F(2,5)-1-F(2,15)/2==F(4,3)
print("Two certified Gaussian prime norms; 293223 transverse harmonics; adjacent floors verified.")
print("Eight native literal endpoint atoms, original phases 73 and 181; crossing phase and exponent exact.")
