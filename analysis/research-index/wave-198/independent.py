from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, lcm, prod
from sys import argv


def gap():
    # Laurent-series calculation after normalizing B/A by lambda.
    def mul(a,b):
        return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(4)]
    def sq(a):
        return mul(a,a)
    def inv(a):
        x=[1/a[0]]
        for k in range(1,4):
            x.append(-sum(a[i]*x[k-i] for i in range(1,k+1))/a[0])
        return x
    def sqrt(a):
        assert a[0]==1
        x=[F(1)]
        for k in range(1,4):
            x.append((a[k]-sum(x[i]*x[k-i] for i in range(1,k)))/2)
        return x
    # These coefficients can depend on v only affinely: it first enters
    # Q(vu²) at order two. The b terms start at degree four.
    for v in (F(0),F(1),F(1,2)):
        den=[F(1),F(178),F(1),F(0)]
        ratio=mul([F(1),0,178*v,0],inv(den))
        au=mul([0,0,17600,0],sq(inv(den)))
        f=sqrt([1+au[0],*au[1:]])
        sf=sq(inv([(f[0]+1)/2,*[h/2 for h in f[1:]]]))
        h=mul(sq(ratio),sf)
        assert [1-h[0],*[-x for x in h[1:]]]==[0,356,-86250-356*v,16292340+126736*v]

    rad=F(1,1000)
    u0=F(1,10**15)
    def span(t):
        d=178*t+t*t
        return 1-d,1+d
    Dlo,Dhi=span(rad)
    Nlo,Nhi=span(rad*rad)
    assert Dlo>F(821,1000) and Nhi/Dlo<F(122,100) and Dhi/Nlo<F(118,100)
    assert 17600*rad**2/Dlo**2<F(27,1000)
    assert 17600*rad**4/Nlo**2<F(1,10**6)
    # Real parts of principal sqrt(1+a) are sqrt((|1+a|+Re(1+a))/2).
    # Lower bounds 0.986 and 0.999 then give the stated upper s^2 bound.
    assert F(986,1000)**2<1-F(27,1000) and F(999,1000)**2<1-F(1,10**6)
    s2=F(4)/F(1985,1000)**2
    assert s2<F(103,100)
    bound=1+F(122,100)**2*s2+2*rad**2*(1+s2)+rad**4*(1+s2*F(118,100)**2)
    assert bound<4 and 4/rad**4/(1-u0/rad)<5*10**12
    sig=550**2
    C,A,D=356*sig,86250*sig,16292340*sig
    assert (C,A,D)==(107690000,26090625000,4928432850000)
    assert 39480499**2>10**15
    correction=C*u0+A*u0*u0
    assert correction<F(1,10**6)
    assert 16292340-5*10**12*u0>0
    assert sig*(16292340+126736+5*10**12*u0)*u0 < F(6,1000)
    assert sig*(16292340+126736-5*10**12*u0)-C>0
    assert 126736-5*10**12*u0>0
    assert sig*(126736+5*10**12*u0)*u0+correction<F(1,1000)

    X,Z=[1,39480499],[0,2496966]
    for k in range(2,25):
        for a in (X,Z):
            a.append(2*X[1]*a[-1]-a[-2])
    T=lambda k:2*X[2*k] if k else 1
    pairs=((1,1),(2,2),(2,3),(3,4),(4,5),(4,6),(5,7),(6,9))
    Q=10**620
    # Separate radical enclosures for J, then reverse the inequalities
    # on squaring and subtracting; no sqrt(U*V) evaluation.
    for n,k in pairs:
        a,b=X[n]**2+44,X[n+k]**2+44
        s=isqrt((a*a+1100)*Q*Q)
        t=isqrt((b*b+1100)*Q*Q)
        lo,hi=b*s-a*(t+1),b*(s+1)-a*t
        I=C*(T(2*k-n)-T(k-n))-A*T(2*k-2*n)+D*(2*k==3*n)
        G0=(1100**2*250*Z[2*k]**2-I)*Q*Q
        L,H=G0-hi**2,G0-lo**2
        assert 0<lo<hi and 0<L<H<Q*Q
        print("separate exact radical intervals",n,k,format(float(F(L,Q*Q)),'.7e'))


groups=((19,127,163),(11,31,71,271),(23,67),(43,),(47,),
        (59,),(79,),(83,),(103,),(107,))
def order(a,m):
    h,t=1,a%m
    while t!=1:
        h+=1
        t=t*a%m
    return h


def coupled(ps,h=None):
    m=prod(ps)
    ni,nj=(order(pow(x,s,m),m) for x,s in ((3,1176),(5,10584)))
    if h is not None:
        ni=lcm(ni,3)
    tables=[]
    for d in (8,3536):
        T=Counter()
        for i in range(ni):
            root=(pow(3,1176*i,19)+pow(5,d,19))%19
            w=1 if h is None or root==h else 20
            for j in range(nj):
                T[(pow(3,1176*i,m)+pow(5,d+10584*j,m))%m]+=w
        tables.append(T)
    # Use a single complete common-period histogram per component.
    # For multiple primes evaluate the positive product for each pair;
    # singleton components need only mass and collision.
    left,right=tables
    mass=sum(left.values())*sum(right.values())
    if len(ps)==1:
        return 1+F(sum(n*right[z] for z,n in left.items()),ps[0]*mass)
    v={d:prod(F(p+1,p) for p in ps if d%p==0)
       for k in range(len(ps)+1) for q in combinations(ps,k) for d in (prod(q),)}
    return sum(n*w*v[gcd(x-y,m)] for x,n in left.items() for y,w in right.items())/mass


def projection():
    for x,s in ((3,1176),(5,10584)):
        periods=[order(pow(x,s,prod(g)),prod(g)) for g in groups]
        assert all(gcd(a,b)==1 for a,b in combinations(periods,2))
        assert all(n%19 for n in periods)
    table=[coupled(g) for g in groups]
    assert table[0]==F(97519820,95576517) and table[3]==F(44,43)
    sieve=bytearray(b"\1")*4001
    sieve[:2]=b"\0\0"
    for p in range(2,64):
        if sieve[p]:
            sieve[p*p::p]=bytes((4000-p*p)//p+1)
    B=F(15999,16000)*prod(1-F(1,p*p) for p in range(11,4001,4) if sieve[p])
    total=B*prod(table)-1
    assert total>F(4785,10**5)
    lower={}
    want={5:F(2829349004,2818668861),11:F(943083224,939556287),15:F(2829349004,2818668861)}
    for h in range(19):
        c=coupled((127,163),h)
        assert c==want.get(h,F(15131020,15091029))
        lower[h]=B*F(361,360)*prod(table[1:])*c-1
    assert min(lower.values())>F(3255,10**5) and lower[11]>F(3369,10**5)
    # Exact local telescoping, also at shared higher conductor cells.
    for p in (11,19,43):
        for k in range(1,6):
            for v in range(k+2):
                ram=lambda j:p**j*(v>=j)-p**(j-1)*(v>=j-1)
                K=1+sum(F(ram(j),p**(2*j)) for j in range(1,k+1))
                expected=(1-F(1,p*p))*sum(F(1,p**j) for j in range(min(k-1,v)+1))
                assert K==expected+F(v>=k,p**k)
    print("direct common-period divisor sums and exact rational bounds",*[format(float(x),'.10f') for x in (total,min(lower.values()),lower[11])])


def selector():
    p=43
    factor={2:5,7:3,13:1,29:1,43:1,73:1,197:1,1009:1,3529:1}
    g=gcd(3**1176-1,5**3528-1)
    assert g==prod(q**e for q,e in factor.items())
    assert all(all(q%d for d in range(2,isqrt(q)+1)) for q in factor)
    assert set(q for q in factor if q%4==3 and q not in (3,7))=={p}
    step=pow(3,1176,p*p)
    assert (step-1)//p%p==13
    for d0 in (8,3536):
        for j in (0,1,7):
            residues={(1+13*p*i+pow(5,d0+10584*j,p*p))%(p*p) for i in range(p)}
            assert residues=={14+p*i for i in range(p)}
    L=F(4785,10**5)
    floor=(1+L)*F(p,p+1)-1
    gain=(1-F(1,p*p))*(1+F(1,p))-1
    assert floor==F(21151,880000) and floor>F(24035,10**6)
    assert gain==F(1805,79507) and gain*(1+floor)>F(23248,10**6)
    assert (1+F(3255,10**5))*F(p,p+1)-1>F(90829,10**7)
    assert (1+F(3369,10**5))*F(p,p+1)-1>F(10197,10**6)
    # Compare exact finite-cell residual and between-cell weights.
    u=[1+F(1,p)]+[F(1,p)]*p
    prob=[F(p-1,p)]+[F(1,p*p)]*p
    assert sum(a*b for a,b in zip(u,prob))==1
    assert sum(a*b*b for a,b in zip(prob,u))-1==F(p-1,p*p)
    assert all(x*y*y==F(1,p**4) for x,y in zip(prob[1:],u[1:]))
    print("unique new inert common root, full lift residues and exact covariance weights")


{"1939":gap,"1938":projection,"1941":selector}[argv[1]]()
