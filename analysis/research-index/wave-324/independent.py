from fractions import Fraction as F
from functools import cache
from math import gcd,isqrt,prod


@cache
def ln(x):
    x=F(x)
    assert x>=1
    shift=x.numerator.bit_length()-x.denominator.bit_length()
    if x<F(2)**shift:
        shift-=1
    v=x/F(2)**shift
    def atanh(y):
        r=(y-1)/(y+1)
        lower=sum(2*r**(2*k+1)/(2*k+1) for k in range(68))
        return lower,lower+2*r**137/(137*(1-r*r))
    ll,uu=atanh(F(2))
    l,u=atanh(v)
    return l+shift*ll,u+shift*uu


def ceil(q,scale):
    return -(-(q.numerator*scale)//q.denominator)


def windows():
    L2,U2=ln(2)
    a3,a5=F(1099,1000),F(161,100)
    ep=F(27,10000)
    u=1+ep
    R0,R1=F(6299605249,10**10),F(6299605250,10**10)
    assert R0**3<F(1,4)<R1**3 and F(99,70)**2>2
    T=4800162889
    tL,tU=ln(T)
    ps=[p for p in range(3,35802,4) if all(p%d for d in range(2,isqrt(p)+1))]
    assert len(ps)==1914
    P0=2*prod(ps)
    assert P0.bit_length()*U2<21055
    assert 2*prod(F(p,p-1) for p in ps)>F(37,5)
    assert (2*680*216*prod(p for p in ps if p>=7)).bit_length()==25820

    # Low-prime marked tails use the original lifted orders, independently
    # of the new H3 cutoff. This verifies the exact prerequisites at both Z's.
    A_low,B_low=F(0),F(0)
    lifts=[]
    for p in ps:
        if p<7:
            continue
        o=p-1
        n=o
        for f in range(2,isqrt(n)+1):
            if n%f==0:
                while o%f==0 and pow(3,o//f,p)==1:
                    o//=f
                while n%f==0:
                    n//=f
        if n>1:
            while o%n==0 and pow(3,o//n,p)==1:
                o//=n
        assert pow(3,o,p)==1
        b=1
        while pow(3,o,p**(b+1))==1:
            b+=1
        r=F(1,p*p)
        alpha=F(p**b,o)
        A_low+=alpha/(1-r)
        B_low+=alpha*r/(1-r)**2
        lifts.append((p,b,o))
    assert [(p,b,o) for p,b,o in lifts if b>1]==[(11,2,5)]
    assert A_low<12426 and B_low<F(1,4) and max(p**b for p,b,o in lifts)==35771
    for Z in (2**26,2**27):
        assert F(Z,35771)>3 and 2**26<=Z and 3**16<=Z
        # Resulting low deep power invoice still uses the original printed
        # upper linear coefficients rather than the Gaussian alternative.
        M=24*(F(6,5)*12426+0)+36*F(32,5)+16*F(81,40)
        N=24*(F(74,5)*12426+F(66,20))+36*F(1088,75)+16*F(16659,3200)
        assert M<360000 and N<4500000
    print("low prime-power extension certified through exact 1913 lift records")
    phi=list(range(40001))
    for p in range(2,len(phi)):
        if phi[p]==p:
            for j in range(p,len(phi),p):
                phi[j]-=phi[j]//p
    def budget(H,G,inert=False):
        mask=lambda j:not inert or j%4
        return (a3*sum(phi[j] for j in range(1,H+1) if mask(j))
                +a5*sum(phi[j] for j in range(1,G+1) if mask(j))+H+G)

    for label,nz,H,rawy,k,coef,zb,slack,paid in (
        (19,27,40000,F(7311,10**10),34,F(601,250),(900,610,566),26156489,619741376420373928),
        (20,26,27225,F(13,10**7),30,F(2407,1000),(943,637,592),8234311,1161265482257150324),
    ):
        Z=2**nz
        C=F(693147,10**6)*2**(50-label)
        c=F(99,100)*C
        zL,zU=ln(Z)
        H5=10000
        assert 10**6<Z<T and F(6,125)/zL+F(1,Z)<ep
        assert isqrt(Z)>=7481
        assert F(63,20)+F(53,25)*F(isqrt(Z),isqrt(Z)-1)<F(53,10)
        # Boundary at Z and piecewise primitive at the BMOR threshold.
        ec,el=F(3,125),F(1,2000)
        U=2*(ec*(F(1,zL)+F(3,2)/zL**2)-(ec-el)*(F(1,tU)+F(1,2)/tU**2))
        assert 0<U<(F(1,1600) if label==19 else F(1,1250))
        C1=F(891,500)*F(22,56)*prod(1-F(1,p*p) for p in (3,7,11,19,23,31,43,47))
        C3=F(891,500)*F(11,14)*prod(1-F(1,p*p) for p in (5,13,17))
        W0=F(25,9)*F(88473600,102932291)
        assert C1/(1-U)<F(301,500) and C3/(1-U)<F(4,3) and W0**2*C3/(1-U)<F(38,5)
        K,KI=budget(H,H5),budget(H,H5,True)
        assert (K,KI)==((F(72935486793,125),F(243118426961,500)) if label==19
                        else (F(29658580089,100),F(61788970301,250)))
        assert C/2-F(1003,1000)*Z-K-230*U2>slack
        assert 2**(50-label-13)>4*25820+400
        omega=F(3,125)/zL
        for cap,sz,d,epsilon in zip(zb,(K,K,KI),(F(1),F(1,2),F(1,2)),(ep,omega,omega)):
            ur=d+epsilon
            bound=F(Z,Z-1)*(2*epsilon+ur*ln(1+sz/(ur*Z))[1])/zL
            assert bound<F(cap,10000)
        assert F(zb[-1],10000)<F(47,500)
        assert c*c>9*Z and c>2*zU+140 and F(621,1000)*c>Z
        assert ln(3)[1]*(F(91,100)*c+4)+ln(4)[1]<c
        assert ln(5)[1]*(F(621,1000)*c+4)+ln(4)[1]<c
        for p,e,bs in ((5,11,(3,)),(17,6,(3,5))):
            assert p**e<=Z<p**(e+1) and (p-1)*p**e>max(H,H5)
            assert all(pow(b,(p-1)//2,p)==p-1 and pow(b,p-1,p*p)!=1 for b in bs)
        for X in (F(401,4),F(403,4),F(402,4),F(401,3)):
            N=(2*X)//1-X//1
            assert abs(N-X)<=F(1,2)
            for sig in (3+25,27+1,9+25):
                assert (2*X-sig)//1-(X-sig)//1==N

        # Directed sparse-polynomial gates and actual h-only dyadic capacity.
        a,b=F(4,5),F(8,5)
        ka,kb=a-F(1,k*k),b-F(1,k*k)
        assert H>=k**3 and 1/ka+a/(k*k)<F(4,3)
        assert 1/(ka*kb)+a/(kb*k*k)+(a+b/2)/(1-a/k)-1/(k*b)<coef
        assert F(5,2)*a3+F(6,5)*a5+(a3+a5)/isqrt(H)<F(47,10)
        norm=F(891,3700)*F(Z,Z-1)/zL
        L0=ln(H)[1]+3
        B0=2*ep+u*ln(1+F(17,50)*4*H*H/(u*Z))[1]
        diag=norm*(B0*L0+2*u*U2*(L0+2*U2))/(H*H5)
        def Bj(j):
            p=3*(j+1)
            w=F(47,10)*H*isqrt(H)*2**(p//2)*(F(99,70) if p%2 else 1)/(u*Z)
            return 2*ep+u*ln(1+w)[1]
        v=sum((1-R0)*R1**j*Bj(j) for j in range(32))
        v+=R1**32*(Bj(0)+F(3,2)*u*U2*(32+R1/(1-R1)))
        assert rawy**3*H**4>1
        off=norm*coef*rawy*L0*v
        M=35801
        A=F(297,250)
        if H<M:
            # Integral first on [H,M], then on [M,infinity).
            strict=F(15,37)*((A*ln(M)[1]-F(1,2))*(F(1,H)-F(1,M))
                            +(A*ln(M)[1]+A-F(1,2))/M)
            assert strict==F(15,37)*((A*ln(M)[1]-F(1,2))/H+A/M)
        else:
            strict=F(15,37)*(A*ln(H)[1]+F(86,125))/H
        power=F(53,10)*strict/(isqrt(Z)*zL)
        pterm=3*F(15,37)*F(Z,Z-1)*(A+F(86,125)/zL)*(1+3*ep)/Z
        ledger=tuple(ceil(q,10**24) for q in (diag,off,power,pterm,diag+off+power+pterm))
        assert ledger[-1]+1==paid,ledger
        print("L",label,"independent directed tail",ledger,"Z/mod-4 switch",Z,T,"log slack",slack)


def fricke():
    # Independent companion-matrix Dickson evaluation in the quadratic ring.
    p=8566145281
    traces=(38,4706502153,1680348962)
    q=p*p
    Fp=lambda t:t*t+356*t+49284
    roots=[(v+pow(v,-1,p))%p for v in traces[1:]]
    assert len(set(roots))==2 and all(Fp(t)%p==0 for t in roots)
    def norm_at(m,i,j,k):
        zero,one=(0,0),(1,0)
        def red(x):
            return tuple(t%m for t in x) if m else x
        def add(x,y):return red((x[0]+y[0],x[1]+y[1]))
        def mul(x,y):
            a,b=x;c,d=y
            return red((a*c-49284*b*d,a*d+b*c-356*b*d))
        def mm(a,b):
            return [add(mul(a[2*r],b[s]),mul(a[2*r+1],b[2+s]))
                    for r in range(2) for s in range(2)]
        def D(n,t):
            M=[t,(-1,0),one,zero]
            out=[one,zero,zero,one]
            while n:
                if n&1:
                    out=mm(out,M)
                M=mm(M,M)
                n//=2
            return add(out[0],out[3])
        x,y,z=D(i,(38,0)),D(j,(0,1)),D(k,(-356,-1))
        a,b=add(add(mul(x,x),mul(y,y)),add(mul(z,z),mul((-1,0),mul(mul(x,y),z))))
        a-=4
        z=a*a-356*a*b+49284*b*b
        return z%m if m else z
    yes=norm_at(q,4200,7,13090)
    no=norm_at(q,4200,7,12980)
    assert yes==p*1086831063 and gcd(no,q)==1
    assert norm_at(0,4200,7,13090).bit_length()==408116
    assert (88**2+11*89**2)%23==0 and (88**2+11*89**2)%23**2
    assert {sign for sign in (-1,1) if (88+sign*89*9)%23==0}=={-1}
    for p0 in (23,31,43,67,89,101):
        # If (-11/p)=1 and p=±1 mod 11 then the minus sign cannot occur.
        if pow(-11,(p0-1)//2,p0)==1 and p0%11 in (1,10):
            assert p0%11==1
    print("2515 independent Fricke determinant norm: native depth one, adjacent unit, 408116 bits")


if __name__=="__main__":
    windows()
    fricke()

