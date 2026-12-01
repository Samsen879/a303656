from fractions import Fraction as F
from math import gcd, isqrt, prod

W, address = 695533608, 644012603
s, t = 3**10+5**8, 3**12+5**8
cert = {
    16339513: (97259,), 26224339: (157,97),
    234930391: (1873,113), 1338425243: (45503,),
    9912800143: (26224339,), 375568060327: (305759,204719),
    616887031711: (610157,503), 1453007533039: (16339513,),
    31974496075883: (234930391,), 850070329697759: (616887031711,),
    38895962602570571: (1338425243,),
}
def prime(p):
    if p not in cert:
        return p>1 and all(p%i for i in range(2,isqrt(p)+1))
    qs = cert[p]
    c = prod(qs)
    assert c*c>p and (p-1)%c==0 and all(prime(q) for q in qs)
    assert pow(2,p-1,p)==1
    assert all(gcd(pow(2,(p-1)//q,p)-1,p)==1 for q in qs)
    return True

def iroot(n,k):
    lo,hi=0,1<<((n.bit_length()+k-1)//k)
    while hi-lo>1:
        m=(hi+lo)//2
        if m**k<=n: lo=m
        else: hi=m
    return lo

def psi(x):
    return x-x.__floor__()-F(1,2)

def native(T,u,v,s0,t0):
    j0=(address-s0)*pow(u,-1,W)%W
    return (F(T-t0,W*u*v)+F((t0-s0)*pow(v,-1,W*u),W*u)
            -F(j0*pow(v,-1,W),W)).__floor__()

def retained(X,u,d):
    q=u//d
    assert q**1000>X**481
    power=340 if q*q>X else 444
    assert q**1000>2**1000*X**power
    start=q*618033988//10**9
    for b in range(start,start+1500):
        if gcd(b,q)>1 or min(d*b,u-d*b)**1000<=X**340:
            continue
        z=W*d*b%u  # M=W at these three X.
        if min(z,u-z)**1000<=X**300: continue
        p,n=b,q
        h0,h1,r0,r1=0,1,1,0
        while n:
            k,rem=divmod(p,n)
            h0,h1,r0,r1=h1,k*h1+h0,r1,k*r1+r0
            p,n=n,rem
            m=r1*b-h1*q
            # By Legendre, every possible reduced center is a convergent.
            if 0<h1<r1 and m and (r1*abs(m))**1000<=X**power: break
        else: return b
    raise AssertionError("no retained mode")

rows = [
    (22,1,1,127,10034247792930194272211,1453007533039,9912800143),
    (27,5,13,29,1000009821328723468688377571,850070329697759,375568060327),
    (30,1,23,43,1000000131336497555412635678579,38895962602570571,31974496075883),
]
for n,A,e,r,N,v,Q in rows:
    X=10**n
    d,u=A*e,A*e*r*Q
    ps=[p for p in (A,e,r,Q,v) if p>1]
    assert len(set(ps))==len(ps) and all(prime(p) for p in ps)
    assert gcd(u*v,W)==1 and X<N<2*X and N%W==address
    assert (N-s)%Q==(N-t)%v==0
    assert X**550<u**1000<=X**551 and X**552<v**1000<=X**553
    U,V=(iroot(X**k,1000) for k in (550,552))
    assert u<2*U and v<2*V
    assert (e*r)**1000>=X**93 and (U*V)**1000*X>(e*r*X)**1000
    assert gcd(e,d)==e
    b=retained(X,u,d)
    P=W*Q*v
    R=N%P
    B=(t-R)//v
    jr=[(1,1),(r,-1)]
    ja=[(1,1)] if A==1 else [(1,1),(A,-1)]
    pe=1 if e==1 else e-1
    pref=-F(pe,A*A*e*e*r)  # mu(r)=-1.

    def projected(T):
        x=F(T-t,W*u*v)+F(B*pow(d*r,-1,W*Q),W*Q)
        c=-B*pow(W*Q,-1,A*r)%(A*r)
        assert (e*x-F(T-R,A*r*P)-F(c,A*r)).denominator==1
        return (1 if A>1 else -1)*F(pe,A*e*e*r)*sum(
            F(mj*ml,j)*psi((r//ell)*j*e*x)
            for j,mj in ja for ell,ml in jr)

    for lo,hi in ((X,2*X),(N-1,N),(N,N+1)):
        value=F(0)
        for j,mj in ja:
            for ell,ml in jr:
                v0=j*ell*v
                hits=native(hi,Q,v0,s,t)-native(lo,Q,v0,s,t)
                reverse=native(hi,v0,Q,t,s)-native(lo,v0,Q,t,s)
                assert hits==reverse
                value+=pref*mj*j*ml*(hits-F(hi-lo,W*Q*v0))
        assert projected(lo)-projected(hi)==value
    print(n,A,e,r,b,projected(N-1)-projected(N))

L=F
assert L(".85")*L("1.011")+L(".25")*L(".553")+L(".60")*L(".001")+L(".0005")==L(".9987")
assert L(".875")*L("1.011")+L(".125")*L(".553")+L(".50")*L(".001")+L(".0005")==L(".95475")
assert L("1.160")-L(".376")/2==L(".972")
