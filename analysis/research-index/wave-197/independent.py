from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import gcd, isqrt, prod
from runpy import run_path
from sys import argv


def crt(residues, periods):
    m=prod(periods)
    return sum(r*(m//p)*pow(m//p,-1,p) for r,p in zip(residues,periods))%m


def quotient():
    # Two shared primes and a coprime address prime. The shared
    # exponent of 17 in a makes the completion modulus non-squarefree.
    a,d,J=17**2*13,17*13*5,1512
    g=gcd(a,d)
    q=a*g
    b0,v0,u0=1,1,2
    target=J-a*u0
    # Choose the modulo-g v read forced by the desired equation.
    v0=target%g
    assert gcd(target,q)==1 and gcd(1512*d,q)==g
    bs=[b0+1512*d*k for k in range(a)]
    vs=[v0+1512*d*k for k in range(a)]
    Vs={v%q for v in vs}
    address_roots=sum(gcd(b,q)==1 and target*pow(b,-1,q)%q in Vs for b in bs)
    assert len(set(b%q for b in bs))==len(Vs)==a
    phi=lambda p:sum(gcd(x,p)==1 for x in range(p))
    assert address_roots==phi(q)//phi(g)
    nb,nv=57,111
    # q/a=g and phi(q)=g*phi(a). The mass is restricted to one
    # residue pair mod g; no multiplication by a second g is needed.
    assert F(address_roots*nb*nv,a*a)==F(phi(a)*g,phi(g)*a*a)*nb*nv
    for p in (5,13,17,29):
        i=next(k for k in range(1,p) if k*k%p==p-1)
        for aa,j in ((2,1),(2,0),(0,1)):
            if aa:
                first={(b,v) for b in range(p) for v in range(p) if (b+i*aa)*(v+i*aa)%p==j}
                last={(b,v) for b in range(p) for v in range(p) if (b+i*aa)*(v-i*aa)%p==j}
                assert len(first|last)==(2*(p-1) if j else 3*p-2)
            else:
                states={(b,pow(b,-1,p),z) for b in range(1,p) for z in range(p)}
                bad={t for t in states if t[2]%p in {i*(t[1]+t[0])%p,i*(t[1]-t[0])%p}}
                assert len(bad)==2*(p-1)
    s,t=3**1176+5**8,3**2352+5**3536
    j=(t-s)//196
    a,b=6511,1512
    for r,y in ((71,54),(179,0)):
        v=crt((y*pow(7,-1,216)%216,0,j*pow(b,-1,a)%a),(216,7,a))
        u=(j-b*v)//a
        assert a*u+b*v==j and u%1512==0
        norm=(u+a)**2+(v+b)**2
        n=s+49*norm
        assert n%216==r and n%343==341 and n-t==49*((u-a)**2+(v-b)**2)
    print("shared-modulus complete root projection, four split primes and physical quotient witnesses")


def panel():
    ps=(19,163,271)
    periods=(3,27,5)
    rows={}
    for p,m in zip(ps,periods):
        A=pow(3,1176,p*p)
        z=1
        orbit=[]
        for k in range(m):
            orbit.append(z%p)
            z=z*A%(p*p)
        assert len(set(orbit))==m and z%p==1 and z!=1
        assert pow(5,10584,p)==1
        rows[p]=[{(x+pow(5,d,p))%p for x in orbit} for d in (8,3536)]
    p=271
    assert not rows[p][0]&rows[p][1]
    assert F(1,19*3)-F(1,19**2)==F(16,1083)
    assert F(1,10*p)-F(1,p*p)==F(261,734410)
    # Direct profile in n mod 19 and 163 using one shared i index.
    counter=[]
    for d0 in (8,3536):
        labels=[(pow(3,1176*i,19*163)+pow(5,d0,19*163))%(19*163) for i in range(27)]
        counter.append([Counter(s%163 for s in labels if s%19==h) for h in range(19)])
    coefficients=[]
    full=F(0)
    base=F(0)
    for h in range(19):
        hist=[]
        for d0,tab in zip((8,3536),counter):
            raw=Counter((pow(3,1176*i,163)+pow(5,d0,163))%163 for i in range(27))
            weights={s:20*m-19*tab[h][s] for s,m in raw.items()}
            T=sum(weights.values())
            hist.append([164*T-163*weights.get(z,0) for z in range(163)])
        cross=sum(x*y for x,y in zip(*hist))
        normalized=F(163*cross,prod(sum(a) for a in hist))
        want=normalized*F(271**2-1,271**2)-1
        coefficients.append(want)
        full+=F(cross,19*163*(27*19*163)**2)*F(271**2-1,271**2)
        base+=F(prod(sum(a) for a in hist),19*163**2*(27*19*163)**2)*F(271**2-1,271**2)
    assert coefficients[11]==F(-11857747,240004233267)
    assert coefficients[5]==coefficients[15]==F(-3433907,240004233267)
    assert all(coefficients[i]==F(-456721,17561285361) for i in set(range(19))-{5,11,15})
    assert full>1 and full-base==F(-239142400,19018872045963)
    # Direct depth-two local parity profiles and kernel comparison.
    p=19
    def w(r):
        if r==0: return F(1)
        if r%p==0: return F(0)
        return F(p+1,p)
    for h in (0,1,p):
        raw=sum(w(r)*w((r+h)%(p*p)) for r in range(p*p))/(p*p)
        ram=lambda j: (p**j-p**(j-1)) if h%p**j==0 else -p**(j-1) if h%p**(j-1)==0 else 0
        assert raw==1+sum(F(ram(j),p**(2*j)) for j in (1,2))
    print("direct joint profile enumeration, signed floors and exact unconditioned change",full-base)


def fano(executable):
    argv[:]=["sources/1933/replay.py",executable]
    with redirect_stdout(StringIO()):
        source=run_path(argv[0])
    X,Y,R,P,N0,lo,hi=(source[k] for k in ("X","Y","R","P","N0","lo","hi"))
    E,I,primes=(source[k] for k in ("E","I","F"))
    B,A,S,V=(source[k] for k in ("B","A","S","V"))
    sieve=bytearray(b"\1")*(R+1)
    sieve[0:2]=bytes(2)
    for p in range(2,isqrt(R)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((R-p*p)//p+1)
    ps=[p for p in range(2,R+1) if sieve[p]]
    # A balanced product of exactly the enumerated primes is an
    # independent check of the C++ library's primorial input.
    def balanced(a):
        while len(a)>1:
            a=[a[i]*a[i+1] if i+1<len(a) else a[i] for i in range(0,len(a),2)]
        return a[0]
    Q=balanced(ps)
    assert gcd(Q,N0)==1 and gcd(Q,X)==P and gcd(X//P,P)==1
    roots={}
    for p in primes:
        # Xr+Y/r=±2 iff r=(±1±sqrt(1-XY))/X.
        m=(1-(X%p)*(Y%p))%p
        w=next(k for k in range(1,p//2+1) if k*k%p==m)
        roots[p]=set()
        for a,b in product((-1,1),repeat=2):
            roots[p].add((a+b*w)*pow(X,-1,p)%p)
        assert len(roots[p])==4
    p0=source["P0"]
    den=[prod(p for p,b in zip(p0,v) if b)
         for v in product((0,1),repeat=len(p0))]
    head=[r for r in range(384) if r%6==1 and
          ((X%128)*r+(Y%128)*pow(r,-1,128))%128==54]
    def row(u,j,p):
        for k,e in enumerate(E,1):
            v=(u*u-pow(3,e,p*p))%(p*p)
            if not v or (v%p==0)!=((k&j).bit_count()%2==1):
                return False
        return True
    for extra,wants in (((),(228,172)),((primes[5],),(0,0)),((primes[6],),(0,0))):
        panel=primes[:5]+extra
        moduli=(384,)+panel
        N=prod(moduli)
        addresses=[crt(v,moduli) for v in product(head,*(roots[p] for p in panel))]
        total,above=0,0
        for b in den:
            if b==1: continue
            L=-(-lo*b//X)
            H=hi*b//X
            for r in addresses:
                a=b*r%N
                if not L<=a<=H or gcd(a,b)!=1: continue
                assert gcd(a,Y)==1
                total+=1
                above+=all(row(((X%(p*p))*a*pow(b,-1,p*p)+(Y%(p*p))*b*pow(a,-1,p*p))*pow(2,-1,p*p)%(p*p),primes.index(p)+1,p) for p in panel)
        assert (total,above)==wants
    def gaussian(z,w):
        return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
    def nrm(z):
        return z[0]**2+z[1]**2
    seen=[]
    for (a,d),j,want in zip(source["slopes"],(-2,2,2,2),
          ((174009051,primes[:5]),(1411479835,(73,29,53)),
           (2492174555,(73,1181,29)),(518975259,(1181,29,53)))):
        x,y=gaussian((A//a,S//d),(3,j))
        k,l=gaussian((a,d),(3,j))
        assert (x-13*k)%26==(y-13*l)%26==0
        z=((x-13*k)//26,(y-13*l)//26)
        U=B+2*nrm(z)
        assert B<U<=V and U%64==27 and U%3==2
        assert (U%2**32,tuple(p for k,p in enumerate(primes,1) if row(U,k,p)))==want
        assert all((U*U-pow(3,e,p))%p for e in E for p in I)
        left=(3*a,j*a)
        right=(-j*d,3*d)
        add=lambda z,w:(z[0]+w[0],z[1]+w[1])
        assert 4*nrm(gaussian(z,add(add(z,left),right)))==U*U-3**E[3]
        assert 4*nrm(gaussian(add(z,left),add(z,right)))==U*U-3**E[1]
        seen.append(F(a,d))
    assert len(set(seen))==4
    print("independent support sieve, CRT counts 228/172 and both zeros, four literal slope controls")


{"1929":quotient,"1935":panel,"1933":lambda:fano(argv[2])}[argv[1]]()
