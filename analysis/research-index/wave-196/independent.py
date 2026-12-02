from ast import Assign, Name, literal_eval, parse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
from sys import argv


def boolean():
    labels = [3**c + 5**d for c,d in [(8,8),(16,8),(24,80),(32,80)]]
    for p,target in ((7,({(0,3)},{(0,3)})),(11,(set(),set())),(23,({(0,2)},set()))):
        out = tuple({(i,j) for i,j in combinations(range(4),2) if labels[i]%m==labels[j]%m}
                    for m in (p,p*p))
        assert out==target
    top=isqrt(62_000_000)
    squares=[x*x for x in range(top+1)]
    square_set=set(squares)
    inert_square_primes=[p*p for p in range(3,top+1,4)
                        if all(p%d for d in range(2,isqrt(p)+1))]
    full,cutoff=Counter(),Counter()
    for n in range(61_900_000+1+(71-61_900_000-1)%216,62_000_001,216):
        actual,tiny=0,0
        for s in labels[:2]:
            m=n-s
            norm=any(m-h in square_set for h in squares[:isqrt(m//2)+1])
            actual+=norm
            tiny+=norm and all(m%p2 for p2 in inert_square_primes if p2<=m)
        full[actual]+=1
        cutoff[tiny]+=1
    assert [full[i] for i in range(3)]==[127,229,107]
    assert [cutoff[i] for i in range(3)]==[135,233,95]
    assert [sum(w**j*n for w,n in full.items()) for j in range(1,4)]==[443,657,1085]
    print("direct sum-of-squares enumeration, exact square compatibility and three ordinary moments")


def constants():
    out={}
    for node in parse(Path("sources/1885/check.py").read_text()).body:
        if isinstance(node,Assign) and isinstance(node.targets[0],Name):
            name=node.targets[0].id
            if name in {"E","S","BASE"}:
                out[name]=literal_eval(node.value)
    return out["E"],out["S"],out["BASE"]


def mpower(base,e,p):
    # Diagonalizing is unnecessary. Square the companion matrix from
    # left to right and read its first column.
    def mul(a,b):
        return tuple(sum(a[i+k]*b[2*k+j] for k in range(2))%p
                     for i in (0,2) for j in (0,1))
    x,z=base
    g=(x,250*z,z,x)
    z=(1,0,0,1)
    for bit in bin(e)[2:]:
        z=mul(z,z)
        if bit=="1":
            z=mul(z,g)
    return z[0],z[2]


def monomial():
    for offset,norm in ((-176,48576),(-180,50000)):
        assert offset**2+11*40**2==norm and isqrt(norm)**2!=norm
    assert 48576*50000==2428800000 and isqrt(48576*50000)**2!=48576*50000
    def mul(a,b):
        return a[0]*b[0]-11*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    def power(z,n):
        out=(1,0)
        for _ in range(n):
            out=mul(out,z)
        return out
    polys=((3,(-3,1)),(5,(5,-5,1)),(7,(-7,14,-7,1)))
    count=0
    for v in range(-16,17):
        for w in range(-16,17):
            if w==0 or (v-w)%2 or v*v+11*w*w>=256:
                continue
            count+=1
            z=(F(v,2),F(w,2))
            for q,cs in polys:
                s=tuple(sum(c*power(z,2*i+1)[j] for i,c in enumerate(cs))
                        for j in range(2))
                assert s!=(-178,40), (z,q)
    assert count==104
    E,S,g=constants()
    p=3061
    cur=mpower(g,E,p)
    step=mpower(g,S,p)
    a,b=step
    roots=[]
    for t in range(1531):
        x,z=cur
        if (100*z**4+36*z*z+5)%p==0:
            roots.append((t,(x*x+250*z*z)%p,2*x*z%p))
        cur=((a*x+250*b*z)%p,(b*x+a*z)%p)
    assert roots==[(208,2357,603),(477,2357,2458),(771,526,3016),(1445,526,45)]
    p=1439
    for t,e,u in ((205,1,276),(1010400,2,757)):
        x,z=mpower(g,E+S*t,p**(e+1))
        assert (100*z**4+36*z*z+5)%p**(e+1)==u*p**e
    print("104 trace lattice points via explicit power polynomials; complete 1531-class torus and two 1439 controls")


def quadratic():
    E,S,g=constants()
    roots={}
    for p in (53,79):
        assert mpower(g,2*S,p)==(1,0)
        a,b=mpower(g,2*E,p)
        roots[p]=sorted((a+b*c)%p for c in range(p) if c*c%p==250%p)
    # Recover anchors by iterating the nonnegative square root and
    # looking up the other coordinate as a signed square.
    signed={j*j:{j,-j} for j in range(224)}
    anchors=sorted(a-180 for b in range(224) for a in signed.get(50000-b*b,()))
    assert len(anchors)==12 and 0 not in anchors
    p_counts=Counter()
    def v(x):
        return x*x+178*x+1
    for k in anchors:
        bad=[]
        for p,xs in roots.items():
            squares={j*j%p for j in range(p)}
            if any((17600*x*x-2*k*v(x)-k*k)%p not in squares for x in xs):
                bad.append(p)
        assert bad and (bad[0]==(79 if k==-140 else 53))
        p_counts[bad[0]]+=1
    assert p_counts=={53:11,79:1}
    # Test the line construction after solving for the other root of
    # the shifted conic. The numerator and denominator of X(s)
    # cannot share a root: simultaneous vanishing forces s=140
    # and 140^2!=17560.
    for s in (F(-7,3),F(140),F(571,31)):
        x=1+F(28000-200*s,s*s-17560)
        y=100+s*(x-1)
        assert x and (v(x)+20)**2+y*y==v(x)**2+17600*x*x
        assert 11*(2*x)**2 - v(x)/10 - 1 == (y/20)**2
    print("quadratic parametrization and independent split-prime exclusion counts",sorted(p_counts.items()))


def donor():
    C,R=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
    assert not R
    P=(isqrt(C)+452)**2-C
    d=(P+1)//4
    def root(p,k,r):
        m=p
        while m<p**k:
            m=min(m*m,p**k)
            r=(r-(r*r-r+d)*pow(2*r-1,-1,m))%m
        assert (r*r-r+d)%m==0
        return r,m
    r,_=root(2,214,0)
    ps=(2,7673,573899,1493659963,5786102759846023404259,40578061365692998791169)
    data=next(literal_eval(node.value) for node in parse(Path("sources/1928/check.py").read_text()).body
              if isinstance(node,Assign) and isinstance(node.targets[0],Name) and node.targets[0].id=="cert")
    verified=set()
    def confirm(n):
        if n in verified:
            return
        if n in data:
            g,fac=data[n]
            assert prod(p**e for p,e in fac)==n-1
            for q,_ in fac:
                confirm(q)
            assert pow(g,n-1,n)==1 and prod(gcd(pow(g,(n-1)//q,n)-1,n) for q,_ in fac)==1
        else:
            assert 1<n<2**31 and all(n%k for k in range(2,isqrt(n)+1))
        verified.add(n)
    for p in ps:
        confirm(p)
    assert r*r-r+d==2**214*prod(ps[1:]) and gcd(prod(ps),C*P)==1
    cap=isqrt(P//3)
    def reduced(x,y,z):
        # Lagrange reduction of the twice-scaled integral Gram matrix.
        while True:
            if z<x:
                x,y,z=z,-y,x
            if 2*abs(y)<=x:
                return x//2,abs(y) if x==z or 2*abs(y)==x else y,z//2
            shift=(2*y+x)//(2*x)
            y,z=y-shift*x,z-2*shift*y+shift*shift*x
    cache={}
    def key(spec):
        atoms=[]
        for p,expo in spec:
            if not expo:
                continue
            if (p,expo) not in cache:
                z,m=root(p,abs(expo),r%p)
                cache[p,expo]=((1-z)%m if expo<0 else z,m)
            atoms.append(cache[p,expo])
        M=prod(m for _,m in atoms)
        z=sum(z*(M//m)*pow(M//m,-1,m) for z,m in atoms)%M
        return reduced(2*M,1-2*z,2*((z*z-z+d)//M))
    def products(primes,j=0,n=1,vec=()):
        if j==len(primes):
            yield vec
            return
        p=primes[j]
        for e in range((cap//n).bit_length()):
            new=n*p**e
            if new>cap:
                break
            yield from products(primes,j+1,new,vec+((p,e),))
            if e:
                yield from products(primes,j+1,new,vec+((p,-e),))
    identity=(1,1,d)
    classes=[]
    for panel,sign in (((ps[0],ps[4]),3),((ps[1],ps[2],ps[3],ps[5]),-3)):
        table=Counter(key((p,sign*e) for p,e in row) for row in products(panel))
        classes.append(table)
    L,R=classes
    from contextlib import redirect_stdout
    from io import StringIO
    from runpy import run_path
    with redirect_stdout(StringIO()):
        reference=run_path("sources/1928/check.py")
    assert L=={key:len(rows) for key,rows in reference["L"].items()}
    assert R=={key:len(rows) for key,rows in reference["R"].items()}
    assert sum(L.values())==1253 and sum(R.values())==2759
    assert L.keys()&R.keys()=={identity} and L[identity]==R[identity]==1
    assert sum(1 for _ in products(ps))==341763
    assert key(zip(ps,(214,1,1,1,1,1)))==identity
    assert key(zip(ps,(642,-3,3,3,3,3)))!=identity
    print("independent prime checks, 4012 canonical keys, identity-only intersection and 341763 exponent vectors")


{"1920":boolean,"1926":monomial,"1930":quadratic,"1928":donor}[argv[1]]()
