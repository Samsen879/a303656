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
Ulen=root(X**39,40)
Ulen+=Ulen**40<X**39
h=root(X**7,30); K=root(X,4)
controls=[]
for t,N in zip(ts,norms):
    c,q=4*t+1,6*t+1
    assert c*c+q*q==N and q<=2*c and 4*c<=3*q and gcd(c,q)==1
    inv=pow(c,-1,q); u=inv; v=(1-u*c)//q
    for a0,b0,phase in [(223,199,73),(61,37,181)]:
        b=b0+M*(((-24*inv-b0)*pow(M,-1,q))%q)
        for sign in (-1,1):
            goal=sign*(6*isqrt(X)//5)
            bb=b+(goal-b+M*q-1)//(M*q)*(M*q); aa=(24+bb*c)//q
            f=(aa-q)**2+(bb+c)**2; m=f//4
            assert aa*q-bb*c==24 and aa%M==a0 and bb%M==b0
            assert f%(4*216)==4*phase and f%13==0 and f%169
            t0=m-H;t1=t0+Ulen
            assert X<=3*t0 and t0<m<=t1<=X and sign*(aa*c+bb*q)>0
            Ds=u*(N*a0-24*q)+v*(N*b0+24*c)
            assert (aa*c+bb*q-Ds)%(M*N)==0
            pl,ql=h*h*A(R,4*t0),A(Q,4*t0)
            pu,qu=h*h*A(R,4*t1),A(Q,4*t1)
            L0=isqrt(pl//ql)
            L0+=L0**2*ql<pl
            U0=isqrt(pu//qu)
            assert (L0-1)**2*ql<pl<=L0**2*ql
            assert U0**2*qu<=pu<(U0+1)**2*qu
            assert U0-L0+1==75 and U0<=K
            controls.append(U0-L0+1)
delta=F(1,20)
assert F(73,75)+F(1,600)==F(39,40)
assert F(1,600*400)==F(1,240000)
assert -F(1,5)+F(33,25)*delta<=-F(3,2)*delta
assert F(1,50)-F(79,100)-F(9,10)<-F(3,2)
assert F(3,16)-F(6,100)-F(1,200)>F(1,10)
print("Eight original short intervals and both literal starts; native hard-strip counts:",controls)
print("Shift average, principal short-start and bad-start exponents verified.")
