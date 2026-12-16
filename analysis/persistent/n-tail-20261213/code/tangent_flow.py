# Here: python3 -I -B -S code/tangent_flow.py
from math import gcd,factorial,comb
from collections import Counter
from fractions import Fraction as F

def times(A,B):
    out=Counter()
    for (a,b),v in A.items():
        for (c,d),w in B.items():out[a+c,b+d]+=v*w
    return {ij:v for ij,v in out.items() if v}

def tang(C,P):
    out=Counter()
    for (a,b),v in C.items():
        for (c,d),w in P.items():
            if b*c!=a*d:out[a+c-1,b+d-1]+=(b*c-a*d)*v*w
    return {ij:v for ij,v in out.items() if v}

def at(P,x,y):
    return sum(v*x**i*y**j for (i,j),v in P.items())

def valuation(n,p):
    if not n:return 10**9
    i=0
    while n%p==0:n//=p;i+=1
    return i

def jets(C,P,u,v):
    for j in range(17):
        yield at(P,u,v)
        P=tang(C,P)

def mult(A,B):
    return [sum(comb(j,i)*A[i]*B[j-i] for i in range(j+1)) for j in range(17)]

def weights(V,p,r,nu):
    return [F(valuation(x,p)-valuation(factorial(i),p)+i*(2-r)*nu)+F(i,p-1)
            for i,x in enumerate(V)]

def prime_factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:n//=p
        p+=1
    if n>1:yield n
count=Counter()
for L in [1,2,3,4,5,6,9,12,15,16,20]:
    u,v=9**L-1,25**L-1
    q=gcd(u,v)
    for c in [1,q]:
        for r in [1,2,3,5]:
            # C = x^(r-1) (c*(u*y-v*x)/q + x*(x-u)).
            C={(r-1,1):c*u//q,(r,0):-c*v//q-u,(r+1,0):1}
            assert at(C,u,v)==0 and gcd(C[r-1,1],C[r,0])==c
            s=r+5
            S={**C,(s+1,0):1,(s,0):-u}
            assert at(S,u,v)==0 and min(map(sum,S))==r
            for a,g in [(1,1),(2,q),(3,q**2)]:
                G={(0,0):g-u,(1,0):1}
                P=G
                for _ in range(a):P=times(P,S)
                V,W,Fv=[list(jets(C,X,u,v)) for X in (S,G,P)]
                Z=W
                for _ in range(a):Z=mult(V,Z)
                assert Fv==Z and W[0]==g
                count['products']+=1
                for p in prime_factors(q):
                    nu=valuation(q,p)
                    A,B,U=[weights(T,p,r,nu) for T in (V,W,Fv)]
                    assert min(A)>=r*nu and min(B)>=0
                    assert min(U)>=s*nu
                    if a*A.index(min(A))+B.index(min(B))<17:
                        assert min(U)==a*min(A)+min(B)
                        count['gauss']+=1
                    gain=max(F(0),F(s*nu-(s-r)*valuation(c,p)-valuation(g,p),a)-r*nu)
                    assert min(A)>=r*nu+gain
                    count['jets']+=len(A)
                    count['positive']+=int(gain>0)
                    # x=u*(1+t), y=v*(1+t)-u*q/c*t*(1+t).
                    # S on this arc is u^(s+1)*t*(1+t)^s.
                    assert (s+1)*valuation(u,p)>=r*nu+gain
                    count['arcs']+=1
                    count['odd']+=p>2
K=3**16
assert K**1000<3**(K//1000)
for power in [0,1,2,3]:
    for f in (1,10,1000):
        # M^2/D < K^(-1000) throughout. Use still weaker D/H^2 >= K^100.
        H=f*1000*K**3
        D=H*H*K**100
        r=H
        z=F(1,K**power)
        s=int(z*D/(10**6*H))
        n=int(z*s/8)
        assert s*z*z>=10**7*r
        assert n>=z*s/9 and (n+1)*(n+2)//2-r*s>=z*z*s*s/200
        assert 400*H/z**2<=s*z*D/1000
        assert n*(D+3)+400*H/z**2<=s*z*D/6
        assert s*H<=s*z*D/100
        assert s*z*D/2/(800*H/z**2)>=z**4*D**2/(4*10**9*H**2)
        count['scales']+=1
print(dict(count))
