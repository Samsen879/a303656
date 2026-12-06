"""Exact independent gap-24 affine and shared-digit controls."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, prod


P, R = 17, 29
D = P*R


def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)


def affine_q(q, r, sign):
    g = gcd(q,r)
    e = r//g
    modulus = g*q
    n = 3
    origin = next(u for u in range(q//2,q) if gcd(u,q)==1)
    counts = []
    for u in range(-q,q+1):
        if u%r != origin%r or gcd(u,q)>1:
            continue
        base = -n*pow(u,-1,q)%q

        def companion(z):
            w,rem = divmod(n+u*z,sign*q)
            assert rem==0
            return w

        def marked(z,w):
            m=z*z+w*w+4*(q*q+u*u)-12
            return m*(m+24)%r == 0

        # This lower endpoint has genuinely irrational slope sqrt(2),
        # but the floors are exact using only integer square roots.
        k=u-origin
        v=isqrt(2*k*k)
        end=base + (v if k>=0 else -v-1)
        lo=end+int(k!=0)
        hi=end+3*r*q
        step=r*q
        brute = Counter()
        for z in range(lo+(base-lo)%q,hi+1,q):
            t=companion(z)
            if marked(z,t):
                brute[z%e,t%g]+=1
        complete = {}
        for i in range(r):
            z=base+q*i
            t=companion(z)
            if not marked(z,t):
                continue
            branch=z%e,t%g
            zstar,t0=branch
            nu=pow(e,-1,modulus)*(
                (sign*q*t0-n)*pow(u,-1,modulus)-zstar
            )%modulus
            restored=zstar+e*nu
            assert (restored-z)%step==0 and branch not in complete
            start=lo+(restored-lo)%step
            complete[branch]=(hi-start)//step+1
        assert +Counter(complete)==brute
        if u==origin:
            # Endpoint atoms at u=origin are literal; no flooring of sqrt(2).
            exact = [(z,marked(z,companion(z))) for z in (lo,hi)]
            assert exact[0][1]==exact[1][1]
            if exact[0][1]:
                assert brute[lo%e,companion(lo)%g]==4
        counts.append(sum(brute.values()))
    return len(counts),sum(counts)


def native(phase):
    # beta=1/192, X^(beta/2)=17. Both primes are in the true balanced block.
    X,H,N = P**384,P**256,P**64
    step=216*R
    p2=P*P
    q=P**144-p2*((P**144-1)*pow(p2,-1,step)%step)
    if q%(P*p2)==0:
        q-=p2*step
    assert q%p2==0 and q%(P*p2)!=0 and q%step==1
    target=crt(crt(35 if phase==73 else 89,216,0,R),step,4,P)
    lim=2*P**48//3
    s=lim-(lim-target)%(P*step)

    def make(top):
        t,c,b=-q*top-3,2,-2*q
        A=top*top+t*t
        x=F(top*c+t*b,A)
        a0=A+F(36,A)-12
        m=A+c*c+b*b-12
        assert top*b-t*c==6 and gcd(top,t)==1
        assert top%2==1 and t%2==c%2==b%2==0 and a0+A*x*x==m
        assert (top-b)**2+(t+c)**2==m and (top+b)**2+(t-c)**2==m+24
        return A,x,a0,m,t,D

    A,x,a0,m,t,_=make(s)
    Z=a0+A*x*x/4
    assert X<3*Z and Z<X and Z-a0>H and 2*A>Z+12
    assert m%216==phase and m%P==0 and (m+24)%R==0
    assert (x/2)**18*X<1 and abs(x/2)<1/2
    for r in (1,P,R,D):
        d=gcd(q,r)
        e=r//d
        zstar,t0=t%e,s%d
        zprime=pow(e,-1,d*q)*(-q*t0-3-zstar)%(d*q)
        assert ((t-zstar)//e-zprime)%(d*q)==0
        numerator=108*D*N+D//r
        xi=F(numerator,108*D)
        assert xi>N and 16*A*(Z-a0)>H*H*xi*xi   # log(log(X)) > 1 suffices.
        assert gcd(numerator,D)==gcd(-numerator,D)==D//r
        def value(j):
            return a0+A*(x+j)**2
        all_lifts=[value(108*r*j) for j in range(D//r)]
        assert all(y.denominator==1 and int(y)%216==phase for y in all_lifts)
        actual=sum(int(y)*(int(y)+24)%D==0 for y in all_lifts)
        omitted=[p for p in (P,R) if r%p]
        assert actual==prod(sum(int(value(j))*(int(value(j))+24)%p==0
                                for j in range(p)) for p in omitted)
    # Two literal endpoints and a real interior plateau crossing.
    for start,want in ((m-H,1),(m,0)):
        assert 3*start>=X and start<=X and a0<=start-H
        assert int(A*x*x<=start+H-a0)-int(A*x*x<=start-a0)==want
    cross=F(m)-F(H,2)
    assert cross-a0<A*x*x<cross+H-a0 and a0<=cross-H
    assert 16*A*(cross-a0)>H*H*F(108*D*N+1,108*D)**2

    s1=s-2*step
    A1,x1,a01,m1,t1,_=make(s1)
    assert m1%216==phase and (m1+24)%R==0 and m1*(m1+24)%P!=0
    assert (t1-t)%q==0 and (t1-t)%(P*q)!=0 and t1%R==t%R
    assert a01<=Z-H and 2*A1>Z+12
    w=F(1024,P**24)
    assert w**18*X<1 and abs(x1)<w/4 and (Z-a01)/A1<(w/4)**2
    print("Native phase",phase,"Q/17^2 mod 17",q//p2%P,
          "valid (m mod 17, m mod 29)",(m%P,m%R),
          "coarse false",(m1%P,m1%R), "companion", (s%P,s1%P),
          "literal atoms (1,0), interior crossing PASS")


if __name__=="__main__":
    rows=[]
    for q in (31,17**2,29**2,17**2*29):
        for r in (1,P,R,D):
            for sign in (-1,1):
                rows.append(affine_q(q,r,sign))
    assert sum(n for n,h in rows)>32 and sum(h for n,h in rows)>0
    print("Exact affine intervals with irrational slope, restricted residue classes:",
          sum(n for n,h in rows),"class entries,",sum(h for n,h in rows),"marked points")
    for phase in (73,181):
        native(phase)
    assert F(3,4)-F(1,6)+F(1,18)==F(23,36)
    assert F(3,4)-F(1,6)+F(1,12)-F(1,36)==F(23,36)
    assert F(2,3)-F(23,36)-F(2,87)==F(5,1044)
    assert F(13,16)+F(2,3)-F(11,12)+F(1,12)==F(31,48)
    print("Both matched completion exponents and #3058 far exponent PASS")
