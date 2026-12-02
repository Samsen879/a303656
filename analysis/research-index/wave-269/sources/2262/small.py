from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod

W, a, X = 695533608, 644012603, 10**22
s, t = 3**10+5**8, 3**12+5**8
rows = [
    (10302403162558613718923, (23,43,1272946427), (1421612381911,)),
    (10011763802925849305267, (23,43,1272936839), (1430156980207,)),
    (11090992395993738055523, (23,43,1272927631), (1400149662959,)),
    (17616124692107555971283, (23,43,1272927631), (23,63448148359)),
]

def table(ps):
    return {prod(p): ((-1)**k, prod(x-1 for x in p))
            for k in range(len(ps)+1) for p in combinations(ps,k)}

def psi(x):
    return x-x.__floor__()-F(1,2)

def root(Q,v,s,t):
    L = W*Q
    w = a+W*((s-a)*pow(W,-1,Q)%Q)
    return (t+v*((w-t)*pow(v,-1,L)%L))%(L*v)

def hits(R,P,lo,hi):
    return range(R+P*((lo-R)//P+1),hi+1,P)

def switch(u,v,d,A,s,t,lo,hi):
    q = u//d
    rlist = {r:f for r,f in A.items() if q%r==0}
    hlist = {h:f for h,f in A.items() if d%h==0}
    phase, physical, slope = F(0), F(0), F(0)
    for r,(mr,pr) in rlist.items():
        Q,l = q//r,d*r
        if gcd(Q,v)>1:
            continue
        R,P = root(Q,v,s,t),W*Q*v
        B = (t-R)//v
        c = -B*pow(W*Q,-1,l)%l
        def projected(T):
            x = F(T-t,W*u*v)+F(B*pow(l,-1,W*Q),W*Q)
            assert (x-F(T-R,l*P)-F(c,l)).denominator == 1
            return sum(F(mh*me,h)*psi((r//e)*h*x)
                       for h,(mh,_) in hlist.items()
                       for e,(me,_) in rlist.items() if r%e==0)
        pref = F(A[d][0]*mr,d*r)
        phase += pref*(projected(lo)-projected(hi))
        for N in hits(R,P,lo,hi):
            z = (N-t)//v
            ram = sum(h*hlist[d//h][0] for h in hlist if z%h==0)
            physical += pref*F(ram,d)*(gcd(z,r)==1)
        if d==1:
            slope += pref*F(pr*(hi-lo),r*P)

    fused = F(0)
    for N in hits(root(1,v,s,t),W*v,lo,hi):
        z = (N-t)//v
        g = gcd(q,N-s)
        ram = sum(h*hlist[d//h][0] for h in hlist if z%h==0)
        if gcd(q,z)==1:
            fused += F(A[d][0]*ram*A[q//g][0]*A[g][1],d*d*q)
    w = gcd(q,v)
    closed_slope = F(A[w][0]*A[w][1]*(hi-lo),W*q*q*v) if d==1 else F(0)
    assert physical == fused and slope == closed_slope
    assert phase == physical-slope
    return physical,slope

def retained(u,d):
    q=u//d
    assert q**1000>X**481
    power=340 if q*q>X else 444
    assert (q//2)**1000>X**power
    for b in range(q*618033988//10**9,q*618033988//10**9+1500):
        if gcd(b,q)>1 or min(d*b,u-d*b)**1000<=X**340:
            continue
        z=W*d*b%u  # M=W at X=10^22.
        if min(z,u-z)**1000<=X**300:
            continue
        p,n=b,q
        a0,a1,r0,r1=0,1,1,0
        good=True
        while n:
            k,rem=divmod(p,n)
            a0,a1,r0,r1=a1,k*a1+a0,r1,k*r1+r0
            p,n=n,rem
            # Legendre: all possible centers are convergents.
            m=r1*b-a1*q
            if 0<a1<r1 and m and (r1*abs(m))**1000<=X**power:
                good=False
                break
        if good:
            return b
    raise AssertionError("no retained mode in replay")

for N,ps,vs in rows:
    u,v=prod(ps),prod(vs)
    assert all(p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
               for p in set(ps+vs))
    assert X<N<2*X and N%W==a and (N-t)%v==0
    assert X**550<u**1000<=X**551 and X**552<v**1000<=X**553
    assert gcd(u*v,W)==1
    for pp,vv,s0,t0 in ((ps,vs,s,t),(vs,ps,t,s)):
        u0,v0,A=prod(pp),prod(vv),table(pp)
        for d in ([1,23] if 23 in pp else [1]):
            retained(u0,d)
            for lo,hi in ((X,2*X),(N-1,N),(N,N+1)):
                switch(u0,v0,d,A,s0,t0,lo,hi)
        if gcd(u0,v0)==1:
            j0=(a-s0)*pow(u0,-1,W)%W
            def native(T):
                return (F(T-t0,W*u0*v0)
                        + F((t0-s0)*pow(v0,-1,W*u0),W*u0)
                        - F(j0*pow(v0,-1,W),W)).__floor__()
            assert native(N)-native(N-1)==int((N-s0)%u0==0 and (N-t0)%v0==0)
            assert native(N+1)-native(N)==0
        else:
            assert (t0-s0)%gcd(u0,v0)  # Original pair incompatible.
    print(N,gcd(u,v),switch(u,v,1,table(ps),s,t,N-1,N))
