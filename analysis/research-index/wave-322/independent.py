from collections import defaultdict
from functools import cache
from fractions import Fraction as F
from math import gcd,isqrt,lcm,prod
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def pell():
    A,B=39480499,2496966
    w=145136801226917022041956472894336429954
    seen=defaultdict(list)
    squares={k*k:k for k in range(20000)}
    # Enumerate signed pairs in the covering (inclusive) box by direct squares.
    for d in range(1,107):
        if any(d%(r*r)==0 for r in range(2,1+isqrt(d))):
            continue
        lim=isqrt((A-1)*d//500)
        for b in range(-lim,lim+1):
            a=squares.get(250*b*b+d)
            if a and gcd(a,b)==1:
                seen[d].append((a,b))
    assert set(seen)=={1,6,26,31,39,41,71,74,79,86,89,106}
    assert sum(map(len,seen.values()))==25
    # Test every index in the lcm for a choice of prime pair using an inverse orbit.
    pair={1:(59,103),6:(7,103),26:(7,59),31:(7,59),39:(19,41),41:(37,),
          71:(71,),74:(103,131),79:(37,241),86:(7,103),89:(59,103),106:(19,)}

    def allow(a,b,d,p):
        first=(a%p,b%p)
        ap,bp=first
        r=[]
        while True:
            y=ap*bp+w*d
            x=(11*y*y+(200*bp*bp+36*d)*y-16*d*d)%p
            r.append(pow(x,(p-1)//2,p)!=p-1)
            ap,bp=(A*ap-250*B*bp)%p,(-B*ap+A*bp)%p
            if (ap,bp)==first:
                return r
            assert len(r)<p*p

    for d,rows in sorted(seen.items()):
        for a,b in rows:
            x=[allow(a,b,d,p) for p in pair[d]]
            assert not any(all(y[j%len(y)] for y in x) for j in range(lcm(*map(len,x))))
    for a in range(71):
        for b in range(1,71):
            if (a*a-250*b*b)%71==0:
                f=(11*(a*b)**2+200*b*b*a*b)%71
                assert pow(f,35,71)==70
    a,b=A,-B
    a,b=A*a+250*B*b,B*a+A*b
    assert (a,b)==(1,0)
    a,b=16,-1
    for _ in range(2):
        a,b=A*a+250*B*b,B*a+A*b
    assert (a,b)==(587981808231016,37187234735087)
    print("2507 12 squarefree cases, 25 signed representatives, inverse-orbit CRT, 71 universal")


def gcd_depth():
    p=67763063787851521
    M=p*p
    def mul(x,y):
        a,b,c,d=x
        e,f,g,h=y
        return ((a*e+b*g)%M,(a*f+b*h)%M,(c*e+d*g)%M,(c*f+d*h)%M)
    def trace_pow(n,z):
        x=(z,-1,1,0)
        r=(1,0,0,1)
        while n:
            if n&1:
                r=mul(r,x)
            x=mul(x,x)
            n//=2
        return (r[0]+r[3])%M
    def U(n):
        return (trace_pow(1728*n,38)-1)%M
    disc=356**2-4*49284
    # Lift the two trace roots constructed from the specified independent residues.
    zz=[]
    for w in (25041164466548384,51647144227538272):
        u=(w+pow(w,-1,p))%p
        f=lambda x:x*x+356*x+49284
        assert f(u)%p==0
        u=(u-p*(f(u)//p)*pow(2*u+356,-1,p))%M
        assert f(u)%M==0
        zz.append(u)
    assert sum(zz)%M==M-356 and (zz[0]-zz[1])**2%M==disc%M
    def S(n):
        r=[trace_pow(3*n,u) for u in zz]
        A=prod(t**4-t**3-4*t*t+4*t+1 for t in r)%M
        B=prod(t+1 for t in r)%M
        return A,B
    t=(5,11,29,137,293,1187)
    s=(11,43,29,137,293,1187)
    for x,y,wanted in ((t,s,p),(t+(13,),s,1),(t,s+(13,),1)):
        m,n=prod(x),prod(y)
        g=gcd(M,U(m),*S(n))
        # Modular polynomial composition instead of multiplication of expanded norms.
        w=1
        for q in x:
            w=w*U(m//q)%M
        for q in y:
            w=w*prod(S(n//q))%M
        assert g==p and g//gcd(g,w)==wanted
    # Depth > 1 and simultaneous missing addresses in a known abstract control.
    M0=2*7**6*41**5
    G=gcd(M0,7**7*41**7)
    G7=G//gcd(G,7**8)
    assert (G,G7,G//gcd(G,7**8*41**8))==(7**6*41**5,41**5,1)
    print("2508 independent matrix trace mod p^2, retained/deleted/deleted controls and depth 6/5")


# Directed logarithms independent of the frozen window routines.
@cache
def ln(z):
    assert z>=1
    e=z.numerator.bit_length()-z.denominator.bit_length()
    if z<F(2)**e:
        e-=1
    v=z/F(2)**e
    def atanh(w):
        gam=(w-1)/(w+1)
        s=sum(2*gam**(2*j+1)/(2*j+1) for j in range(68))
        t=2*gam**137/(137*(1-gam*gam))
        return s,s+t
    l,u=atanh(v)
    ll,uu=atanh(F(2))
    return l+e*ll,u+e*uu


def up(v,scale=10**24):
    return -(-(v.numerator*scale)//v.denominator)


def tail():
    Z,H3,H5=19*2**28,40000,10000
    Z4=4800162889
    T=2**32
    assert 10**6<T<Z4<Z
    l2,u2=ln(F(2)); zl,zu=ln(F(Z)); al,au=ln(F(H3))
    assert zl>22 and zu<23
    p0=2*prod(p for p in range(3,35802,4) if all(p%d for d in range(2,isqrt(p)+1)))
    assert p0.bit_length()*u2<21055
    for q,e,bases in ((5,13,(3,)),(17,7,(3,5))):
        assert q**e<=Z<q**(e+1) and (q-1)*q**e>max(H3,H5)
        for b in bases:
            assert pow(b,(q-1)//2,q)==q-1 and pow(b,q-1,q*q)!=1
    c=F(99,100)*F(693147,10**6)*2**34
    assert c>=2**33 and c*c>9*Z and c>2*zu+140
    K0=F(72935486793,125)
    assert F(693147,10**6)*2**33-F(1001,1000)*Z-K0-230*u2>265229399
    assert F(2,2000*22)+F(5,Z)<F(1,10**4)
    tt=ln(F(T)); error=F(3,125)*(F(3,2)/tt[0]**2+F(1,2)/zl**2+1/tt[0]-1/zu)
    terminal=ln(zu/tt[0])[1]/2+error+F(40,10000)
    assert terminal<F(47,500)
    assert F(9999,10000)*Z4>2**32*u2
    e=F(1,10000)
    u=1+e
    pref=F(891,3700)*F(Z,Z-1)/zl
    L=au+3
    diagB=2*e+u*ln(1+F(17,50)*4*H3**2/(u*Z))[1]
    diag=pref*(diagB*L+2*u*u2*(L+2*u2))/(H3*H5)
    # Near cells use exact rational envelopes on right endpoint h/H3,
    # with separately directed bounds for 2^(-2/3) and sqrt(2).
    lo,hi=F(6299605249474365823,10**19),F(6299605249474365824,10**19)
    assert lo**3<F(1,4)<hi**3
    rt2=F(141421356237309504881,10**20)
    assert rt2**2>2
    # Use same printed 7311/1e10 power factor as the original.
    y=F(7311,10**10)
    assert y**3*H3**4>1
    def B(j,root2):
        n=3*(j+1)
        v=F(47,10)*H3*isqrt(H3)*2**(n//2)*(root2 if n%2 else 1)/(u*Z)
        return 2*e+u*ln(1+v)[1]
    # Audit the old quantized envelope by independent ATANH and exact tail.
    r0,r1=F(6299605249,10**10),F(6299605250,10**10)
    g=F(99,70)
    J=32
    s=F(3,2)*u*u2
    old=sum((1-r0)*r1**j*B(j,g) for j in range(J))
    old+=r1**J*(B(0,g)+s*(J+r1/(1-r1)))
    oldoff=pref*F(601,250)*y*L*old
    high=F(53,10)/isqrt(Z)/zl*F(15,37)*(F(297,250)*au+F(86,125))/H3
    p=F(3,2*Z)
    led=tuple(up(x) for x in (diag,oldoff,high,p,diag+oldoff+high+p))
    assert led==(689675430286101,115272177363481742,446761872109108,294101865668046,116702716531544996),led
    print("2509 independent h-only Abel (diag, offdiag, powers, Jacobi, total)",led,flush=True)
    # Different mh-shell kernel uses log a <= log sqrt(mh), hence the half-log slope.
    # The same h right endpoint can be used because m >= H3.
    k0,k1=l2/2,u2/2
    alt=sum(hi**j*((1-lo)*(L+j*k1)-lo*k0)*B(j,g) for j in range(J))
    off_tail=hi**J*((B(0,g)+s*J)*(L+J*k1)
         +s*(L*hi/(1-hi)+k1*(J*hi/(1-hi)+hi/(1-hi)**2)))
    altoff=pref*F(601,250)*y*(alt+off_tail)
    print("2509 separate mh Abel offdiag and total ceilings",up(altoff),up(diag+altoff+high+p))
    for k,cost in ((34,F(601,250)),(40,F(12,5))):
        a,b=F(4,5),F(8,5)
        an,bn=a-F(1,k*k),b-F(1,k*k)
        assert 1/an+a/k**2<F(4,3)
        assert 1/(an*bn)+a/(bn*k*k)+(a+b/2)/(1-a/k)-1/(k*b)<cost
    print("2509 two BMOR ranges, sparse max-order floors, terminal and predecessor lattice guard")


if __name__=="__main__":
    pell()
    gcd_depth()
    tail()

