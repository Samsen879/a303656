"""Independent #3076 control: exact marks/means and direct physical integration."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import ceil, cos, floor, fsum, gcd, log, pi, prod, sin, sqrt

P,Q,D = 5,13,65
M = 108*D
MU = {1:1,P:-1,Q:-1,D:1}


def logs(x):
    """Outward rational natural log for x>=1."""
    n=0
    while x>=2:
        x/=2
        n+=1

    def bracket(t):
        t=F(t-1,t+1)
        value=2*sum(t**(2*k+1)/ (2*k+1) for k in range(20))
        error=2*t**41/(41*(1-t*t))
        return value,value+error

    a,b=bracket(x)
    c,d=bracket(F(2))
    scale=10**26
    return F(floor(scale*(a+n*c)),scale), F(ceil(scale*(b+n*d)),scale)


def loglog(x):
    low,high=logs(F(x))
    return logs(low)[0],logs(high)[1]


def build_profile():
    # Piecewise-linear flat tent in truncated powers, then convolve
    # with eight width-one uniforms via antiderivative differences.
    terms={F(-16):F(1,8), F(-8):F(-1,8),
           F(8):F(-1,8), F(16):F(1,8)}
    for degree in range(2,10):
        new=defaultdict(F)
        for t,c in terms.items():
            new[t-F(1,2)]+=c/degree
            new[t+F(1,2)]-=c/degree
        terms={t:c for t,c in new.items() if c}

    def phi(x):
        if abs(x)>=20:
            return F(0)
        return sum(c*max(0,x-t)**9 for t,c in terms.items())
    assert phi(F(0))==phi(F(4))==1 and phi(F(20))==0
    assert 0<phi(F(5))<1 and 0<phi(F(19))<1
    return phi


def physical(Fi, lam, x, marks, roots):
    # Direct integration of the sinc kernel in scaled coordinates.
    # The exact rational sweep accounts for how many shifted disk
    # integration intervals overlap each piece inside [-4,4].
    radius=4
    events=defaultdict(F)
    events[F(-radius)]=events[F(radius)]=F(0)
    tail_multiplier=0
    for ell,mu in MU.items():
        r=D//ell
        period=108*r
        w=F(mu*prod(roots[p] for p in (P,Q) if ell%p==0),ell)
        tail_multiplier+=abs(w)*len(marks[r])*(floor(2*Fi/period)+2)
        for a in marks[r]:
            first=ceil((-Fi-radius/lam-x-a)/period)
            last=floor((Fi+radius/lam-x-a)/period)
            for j in range(first,last+1):
                y=x+a+j*period
                lo=max(-radius,lam*(y-Fi))
                hi=min(radius,lam*(y+Fi))
                if lo<hi:
                    events[lo]+=w
                    events[hi]-=w

    def sinc(t):
        return sin(pi*t)/(pi*t) if t else 1.0

    def kernel(t):
        return (32*sinc(16*t)**2-8*sinc(8*t)**2)*sinc(t)**8

    weighted_parts=[]
    w=F(0)
    largest=0
    cuts=sorted(events)
    for a,b in zip(cuts,cuts[1:]):
        w+=events[a]
        largest=max(largest,abs(w))
        if not w:
            continue
        n=2*ceil((b-a)*4096)
        h=float((b-a)/n)
        a,b=float(a),float(b)
        quad=kernel(a)+kernel(b)+fsum(
            (4 if i%2 else 2)*kernel(a+i*h) for i in range(1,n))
        weighted_parts.append(float(w)*h*quad/3)
    # Analytical truncation and composite Simpson bounds. Floating
    # elementary evaluations supply the numerical cross-check only.
    bulk_error=F(8*11_000_000_000,180*8192**4)*largest
    tail_error=F(tail_multiplier,18*3**10*radius**9)
    return fsum(weighted_parts),float(bulk_error+tail_error)


def phase_check(alpha, phi):
    s=2**400+(1-2**400)%1080
    s+=1080*((4-s)*pow(1080,-1,13)%13)
    t,c,b=2,s-3,2
    A=s*s+t*t
    x=F(s*c+t*b,A)
    a0=A+F(36,A)-12
    assert s*b-t*c==6 and gcd(s,t)==1 and s%2==1
    assert t%2==c%2==b%2==0

    def m(j):
        return A+(c+s*j)**2+(b+t*j)**2-12

    def gate(j,r):
        return m(j)*(m(j)+24)%r==0

    roots={p:sum(gate(j,p) for j in range(p)) for p in (P,Q)}
    assert roots=={P:2,Q:3}
    marks={r:[j for j in range(108*r) if m(j)%216==alpha and gate(j,r)]
           for r in (1,P,Q,D)}
    assert [len(marks[r]) for r in (1,P,Q,D)]==[2,4,6,12]
    j0=marks[D][0]+2*M
    j1=next(j for j in range(j0+M//2,j0+M+1) if j%M in marks[D])
    y0,y1=m(j0),m(j1)
    h=y1-y0
    scale=round(sqrt(float(F(h,A))/log(log(2*y0))))
    B=A*scale**2
    G=F(h,B)
    # Establish an original real X with B=H/log(log(X)) by strict
    # rational enclosures. Take X=exp(exp(G)), C=H/X^(2/3).
    assert loglog(y0)[1]<G<loglog(3*y0)[0]
    assert y0>Q**96 and F(1,96)<F(1,87)
    assert B**2>3*y0 and h<B*8 and B<=h
    spectra=[]
    physicals=[]
    for j,Y in ((j0,y0),(j1,y1)):
        Fi=x+j
        lam=F(1,scale)+Fi/scale**2
        assert Y-a0==A*Fi**2 and (Y-a0)*B>0 and a0<=y0-h
        c1,b1=c+s*j,b+t*j
        assert (s-b1)**2+(t+c1)**2==Y and (s+b1)**2+(t-c1)**2==Y+24
        assert (y0<Y<=y1)==(j==j1)
        for r in (1,P,Q,D):
            aa=prod(p for p in (P,Q) if r%p==0 and Y%p==0)
            bb=r//aa
            m0=Y%r
            u=(Y-m0)//r
            assert m0%aa==0 and (m0+24)%bb==0
            lo,hi=m0//aa,(m0+24)//bb
            assert gcd(bb,lo)==gcd(aa,hi)==1 and bb*hi-aa*lo==24
            assert (bb*hi+aa*lo)**2-4*r*lo*hi==24**2
            assert aa*(bb*u+lo)==Y and bb*(aa*u+hi)==Y+24
        means=[]
        for ell,mu in MU.items():
            r=D//ell
            omitted=prod(roots[p] for p in (P,Q) if ell%p==0)
            means.append(F(mu*omitted,ell)*len(marks[r])*2*Fi/(108*r))
        assert means[0]>0 and means==[means[0],-means[0],-means[0],means[0]]
        assert sum(means)==0 and sum(means[:-1])!=0

        spectral=[]
        ceiling=ceil(20*lam*M)
        for k in range(1,ceiling+1):
            expected=Counter(k*z%M for z in marks[D]) if gcd(k,D)==1 else {}
            for sign in (-1,1):
                actual=defaultdict(int)
                for ell,mu in MU.items():
                    if k%ell==0:
                        omitted=prod(roots[p] for p in (P,Q) if ell%p==0)
                        for z in marks[D//ell]:
                            actual[sign*k*z%M]+=mu*omitted
                if sign==1:
                    truth=expected
                else:
                    truth={-z%M:n for z,n in expected.items()}
                assert {z:n for z,n in actual.items() if n}==truth
            profile=phi(F(k,M)/lam)
            if not expected or not profile:
                continue
            kphase=F(k,M)
            disk=sin(2*pi*float((kphase*Fi)%1))/(pi*float(kphase))
            oscillation=fsum(cos(2*pi*float((kphase*(x+z))%1)) for z in marks[D])
            spectral.append((2/M)*float(profile)*disk*oscillation)
        fourier=fsum(spectral)
        literal,error=physical(Fi,lam,x,marks,roots)
        assert abs(literal-fourier)<error+1e-10
        assert abs(fourier)>1e-4 and error<1e-5
        spectra.append(fourier)
        physicals.append((literal,error))
        print(alpha,"lower" if j==j0 else "upper","root counts",tuple(roots.values()),
              "mode cap",ceiling,"spectrum",format(fourier,".12f"),
              "direct integral",format(literal,".12f"),
              "quadrature+tail bound",format(error,".2g"))
    difference=spectra[1]-spectra[0]
    assert abs(difference)>1e-4
    assert abs(physicals[1][0]-physicals[0][0]-difference)<sum(e for v,e in physicals)+2e-10
    print("Phase",alpha,"both literal atoms (0,1); four endpoint means sum to zero;",
          "upper-minus-lower nonzero packet",format(difference,".12f"))


if __name__=="__main__":
    phi=build_profile()
    for alpha in (73,181):
        phase_check(alpha,phi)
