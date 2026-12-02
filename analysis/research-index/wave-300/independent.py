"""Separate exact arithmetic controls for the four Wave 300 scopes."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod


W = 145136801226917022041956472894336429954
V = 145143196559569287228686761269362984834


def cubic(e):
    return 11000*e*e+35600*e-15989,40000*e*e-492800,-640000


def value(abc,x):
    a,b,c=abc
    return ((x+a)*x+b)*x+c


def vpower(x,p):
    v=0
    while x%p==0:
        x//=p
        v+=1
    return v


def compact():
    for e in (W,V):
        a,b,c=cubic(e)
        a4=11*e*e+36*e-16
        b4=22*e+36
        c4=8011-17800*e-5500*e*e
        assert a==-2*c4+33 and b4*b4-44*a4==2000
        # Lambda after theta=9*x+3*a is 144 times the compact lambda.
        assert 9*b4*b4-24*a4*c4-12*a4*a==144*125
        assert -36*a4==144*(-F(a4,4))

        def reduce(x):
            x=list(x)
            for j in range(len(x)-1,2,-1):
                t=x.pop()
                x[j-1]-=t*a
                x[j-2]-=t*b
                x[j-3]-=t*c
            return x

        def mul(x,y):
            z=[0]*5
            for i,j in product(range(3),repeat=2):
                z[i+j]+=x[i]*y[j]
            return reduce(z)

        lam=(125,-F(a4,4),0)
        M=(F(3600,20),F(11-200*e,20),F(1,20))
        assert mul(lam,(400,110,10))==mul(M,M)
        beta=tuple(F(x,40)for x in (40,11,1))
        cols=[reduce([0]*j+list(beta)) if j==2 else reduce([0]*j+list(beta)+[0]*(2-j))
              for j in range(3)]
        tr=sum(cols[i][i] for i in range(3))
        mid=sum(cols[i][i]*cols[j][j]-cols[i][j]*cols[j][i]
                for i,j in ((0,1),(0,2),(1,2)))
        det=sum(cols[0][i]*(cols[1][(i+1)%3]*cols[2][(i+2)%3]
                          -cols[1][(i+2)%3]*cols[2][(i+1)%3]) for i in range(3))
        U=1000*e*e+4895*e+7921
        assert tr.denominator==mid.denominator==1 and det==U*U
        assert U%9==3 and gcd(U,10)==1
        # Direct reduction after x=2+3z and /9.
        ab=(value((a,b,c),2),3*(12+4*a+b),9*(6+a),27)
        assert all(z%9==0 for z in ab)
        assert [z//9%3 for z in ab]==[2,1,1,0]
        assert all((z*z+z+2)%3 for z in range(3))
        assert value((a,b,c),1)%3==0 and (3+2*a+b)%3
        assert value((a,b,c),8)%11==0 and pow((10*(64+88+40))%11,5,11)==10

    a,b,c=cubic(W)
    J=9*a*b-2*a**3-27*c
    L=391600*W+782401
    for p,s,l,o in ((13,6,J,L),(571,204,L,J)):
        assert all(p%d for d in range(2,isqrt(p)+1))
        assert vpower(l,p)==1 and o%p
        assert value((a,b,c),s)%p==0
        # The selected factor is simple and its complement is squarefree.
        A=a+s
        B=b+s*A
        assert (s*s+A*s+B)%p and (A*A-4*B)%p
        lin=(3*s+a) if p==13 else (11*s+40)
        assert lin%p==0
    assert (64*L*pow(11,-3,5))%5 in (1,4) and 11*L%5 in (1,4)
    print("H91 exact class rescale, full integral multiplication, inert quadratic branch, and distinct veto roots")


def q4():
    # Count compatible pairs by solving once for the bottom right entry.
    for alpha in (73,181):
        counts=[]
        for p in (32,27,5,13):
            s=0
            inv=pow(7,-1,p)
            for b,c in product(range(p),repeat=2):
                d=(4+b*c)*inv%p
                n=36*(49+b*b)+c*c+d*d-48
                if p==32:
                    s+=(c%2==d%2==0 and n%32==4*(alpha%8))
                else:
                    m=n*pow(4,-1,p)%p
                    s+=(m==alpha%p if p==27 else m*(m+24)%p==0)
            counts.append(s)
        assert counts==[64,36,15,48] and prod(counts)==1658880

    k,r=F(1,5),F(1,40)
    assert F(3,4)+k-1+(k+r)/2==F(1,16)
    assert F(2,3)-1+r+k==-F(13,120)
    assert 1-r-k==F(31,40)
    N,P=F(1,2)-2*r,k-r
    J=N-P
    assert N>P and J==F(11,40)
    diag=F(1,2)+k+N
    short=F(3,4)+k+J
    out=(F(1,2)+k)/2
    assert (diag,short)==(F(23,20),F(49,40))
    assert (diag/2+out-1+r,short/2+out-1+r)==(-F(1,20),-F(1,80))

    # Cross terms with a sharp lag mask need not form a positive quadratic form.
    u=(1,-1,1)
    def lag(r):
        return sum(u[i]*u[i+r] for i in range(len(u)) if 0<=i+r<len(u))
    assert sum(lag(r) for r in (-1,0,1))==-1
    J0=3
    triangular={r:F(2*J0-abs(r),2*J0) for r in range(-J0,J0+1)}
    inverse={r:1/t for r,t in triangular.items()}
    assert sum(abs(v-w) for v,w in zip([0]+list(inverse.values()),list(inverse.values())+[0]))<=6
    assert all(triangular[r]*inverse[r]==1 for r in triangular)
    print("Q4 two local gate products, wide-box and short-lag exponents, signed sharp-mask control")


def ln_interval(x):
    t=F(x-1,x+1)
    n=160
    low=2*sum(t**(2*j+1)/(2*j+1) for j in range(n))
    return low,low+2*t**(2*n+1)/((2*n+1)*(1-t*t))


def phase_length(b, offset, stride):
    l2,u2=ln_interval(2)
    lb,ub=ln_interval(b)
    t=F(99,100)*2**62-2
    lower,upper=(t*l2)//ub,(t*u2)//lb
    assert lower==upper
    return (lower-offset)//stride+1


def coupling():
    q=205031
    U=phase_length(3,0,2)
    V=phase_length(5,4,18)
    assert (U,V)==(1440276711961887148,109237978373232374)
    k=505
    counts=Counter()
    for u in range(k):
        for v in range(k):
            if (pow(9,u,q)+pow(5,4+18*v,q))%q==1:
                counts[(u,v)]=1
    assert sum(counts.values())==2
    finite=sum((U//k+(u<U%k))*(V//k+(v<V%k)) for u,v in counts)
    discrepancy=k*k*finite-2*U*V
    assert discrepancy==-407808462429136635904

    # Independent exact primitive pairing from the per-prime Ramanujan kernel.
    panel=(5,7)
    anchors=((11,F(2,3)),(13,F(5,7)))
    mu={2:F(1,6),11:F(1,3),30:-F(1,6),35:-F(1,3)}
    choices=[tuple(q for q,keep in zip(panel,bits) if keep)
             for bits in product((False,True),repeat=2)]

    def E(m):
        return sum(a*b for i,a in mu.items() for j,b in mu.items() if (i-j)%m==0)

    def B(factors):
        return sum(a*b*prod(p*(int((i-j)%p==0))-1 for p in factors)
                   for i,a in mu.items() for j,b in mu.items())

    def w(S):
        return prod(F(1,q-1) if q in S else F(q-2,q-1) for q in panel)

    DR=prod(F(q-1,q) for q in panel)
    uncentred=sum(x*F(p,(p-1)**2)*sum(w(S)*E(p*prod(S)) for S in choices)
                 for p,x in anchors)
    terminal=DR*sum(F(x,(p-1)**2)*B(S+(p,))/prod((q-1)**2 for q in S)
                    for p,x in anchors for S in choices)
    panel_only=DR*sum(F(x,(p-1)**2)*B(S)/prod((q-1)**2 for q in S)
                      for p,x in anchors for S in choices)
    direct=sum(F(x,(p-1)**2)*sum(w(S)*E(prod(S)) for S in choices)
               for p,x in anchors)
    spurious=sum(F(x,(p-1)**2)*sum(w(S)*E(prod(S))/prod(S) for S in choices)
                 for p,x in anchors)
    assert 0<spurious<direct==panel_only<uncentred and uncentred==terminal+panel_only
    assert F(1,1)/F(769,1000)*(F(2**50,2**50-1)**2)<F(131,100)
    print("literal phase lengths from directed logs, exact nonzero residue, and independent primitive CRT allocation")


if __name__=="__main__":
    compact()
    q4()
    coupling()
