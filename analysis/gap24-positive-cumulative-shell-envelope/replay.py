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
def count_interval(D,period,lo,hi):
    if lo>hi:return 0
    return (hi-D)//period-(lo-1-D)//period
control=[]
for t,Q0 in zip(ts,norms):
    c,q=4*t+1,6*t+1
    assert c*c+q*q==Q0 and gcd(c,q)==1 and gcd(q,M)==1
    for phase,a0,b0 in ((73,223,199),(181,61,37)):
        b=b0+M*(((-24*pow(c,-1,q)-b0)*pow(M,-1,q))%q)
        for sign in (-1,1):
            goal=sign*(6*isqrt(X)//5)
            bb=b+(goal-b+M*q-1)//(M*q)*(M*q); aa=(24+bb*c)//q
            f=(aa-q)**2+(bb+c)**2
            assert aa*q-bb*c==24 and f%(4*216)==4*phase and f%13==0 and f%169
            m=f//4; D0=aa*c+bb*q
            assert D0**2==Q0*(4*m+48-Q0)-576 and 3*(m-H-1)>=X and m<=X
            counts=[]
            for Z in (m-H-1,m-H,m-1,m):
                lo=isqrt(Q0*(4*Z+48-Q0)-576)
                hi=isqrt(Q0*(4*(Z+H)+48-Q0)-576)
                intervals=((lo+1,hi),(-hi,-lo-1))
                counts.append(count_interval(D0,M*Q0,*intervals[sign<0]))
            assert counts==[0,1,1,0]
            control.append(counts)
B,K,S,Y=F(2,5),F(1,10),F(1,5),F(1,2)
assert 2*B-K==2*B-S/2==F(7,10)
assert K+Y+S-2*B==0 and F(7,4)*B==F(7,10)>F(2,3)
print("Verified",len(control),"native phase/branch controls of exact progression counts 0,1,1,0.")
print("All cumulative discrepancy powers balance at 7/10; it exceeds the physical window 2/3.")
