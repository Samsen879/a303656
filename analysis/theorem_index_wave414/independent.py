"""Independent rank-three/control of the original single-correction Brun polynomial."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod

V,X,H=2**15,2**1440,2**960
MARKS=(5,17,193)
D=prod(MARKS)


def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)


def trial(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def bin_of(p):
    j,e=0,2
    while pow(p,e)<=V:
        j,e=j+1,2*e
    return j


def subsets(items):
    return (z for j in range(len(items)+1) for z in combinations(items,j))


def norm(s,j):
    return s*s+4+(s-3+s*j)**2+(2+2*j)**2-12


def native(phase,offsets):
    s_res=1
    current=216
    for p,a in zip(MARKS,(1,0,1)):
        s_res=crt(s_res,current,a,p)
        current*=p
    j,period=(72 if phase==73 else 18),216
    for p,off in zip(MARKS,offsets):
        u=next(j for j in range(p) if (norm(s_res,j)+off)%p==0)
        j=crt(j,period,u,p)
        period*=p
    j+=2*period
    target=2*isqrt(X)//(3*(j+1))
    s=target-(target-s_res)%current
    A=s*s+4
    c,b=s-3+s*j,2+2*j
    m=norm(s,j)
    assert s%2==1 and c%2==b%2==0 and gcd(s,2)==1 and s*b-c*2==6
    assert (s-b)**2+(2+c)**2==m and (s+b)**2+(2-c)**2==m+24
    assert m%216==phase and all((m+off)%p==0 for p,off in zip(MARKS,offsets))
    x=1-F(3*s,A)
    a0=A+F(36,A)-12
    y=A*(x+j)**2
    assert a0+y==m
    for start,atom in ((m-H,1),(m,0)):
        assert X<=3*start and start<=X and a0<=start-H
        assert int(y<=start+H-a0)-int(y<=start-a0)==atom
        assert 16*A*(start-a0)*108**2>H*H
    return s,A,m,j


def divided_forms(m):
    for kept in subsets(MARKS):
        r=prod(kept)
        m0=m%r
        a=gcd(m,r)
        b=r//a
        assert m0%a==0 and (m0+24)%b==0
        c,d=m0//a,(m0+24)//b
        assert gcd(b,c)==gcd(a,d)==1 and b*d-a*c==24
        assert (b*d+a*c)**2-4*r*c*d==24**2
        assert max(r,b*d+a*c,c*d)<=25*r
        j=(m-m0)//r
        assert a*(b*j+c)==m and b*(a*j+d)==m+24
        for p in (2,3,5,7,17,193):
            count=sum((b*z+c)*(a*z+d)%p==0 for z in range(p))
            assert count==(1 if 24*r%p==0 else 2)
            if r%p==0:
                assert F(p-1,p-2)<=F(4,3)


def projections(s,phase,m,j):
    marks0=[a for a in range(108) if norm(s,a)%216==phase]
    roots={p:[a for a in range(p) if norm(s,a)*(norm(s,a)+24)%p==0] for p in MARKS}
    full=[]
    for t in product(marks0,*(roots[p] for p in MARKS)):
        a,mod=t[0],108
        for p,z in zip(MARKS,t[1:]):
            a,mod=crt(a,mod,z,p),mod*p
        full.append(a)
    assert set(full) and len(full)==len(set(full))
    # Literal descent of each full mark through the surviving modulus.
    views={}
    for kept in subsets(MARKS):
        r=prod(kept)
        shape=108*r
        fibers=Counter(a%shape for a in full)
        lifted=set(fibers)
        assert len(set(fibers.values()))==1
        assert set(fibers.values())=={prod(len(roots[p]) for p in MARKS if p not in kept)}
        assert len(lifted)==len(marks0)*prod(len(roots[p]) for p in kept)
        assert all(norm(s,a)%216==phase and norm(s,a)*(norm(s,a)+24)%r==0 for a in lifted)
        views[D//r]=lifted,(-1)**(len(MARKS)-len(kept))*next(iter(fibers.values()))
    A=s*s+4
    x=1-F(3*s,A)
    a0=A+F(36,A)-12
    assert m-a0==A*(x+j)**2
    assert j%(108*D) in full
    unit=F(len(full),108*D)
    coeff=[F(mu*len(rows),108*D) for rows,mu in views.values()]
    # The two actual radii in (m-H,m] multiply this coefficient
    # by different positive factors. For the lower, preserve the
    # exact squared radius without rounding its square root.
    for endpoint in (m-H,m):
        radius_square=(endpoint-a0)/A
        assert radius_square>0 and unit>0
        assert len(coeff)==8 and sum(coeff)==0 and all(abs(a)==unit for a in coeff)
        assert sum(coeff[:-1])!=0
        assert 4*radius_square*unit**2>0  # true unprojected zero mean squared
    for k in (0,1,-1,2,-2,*(prod(z) for z in subsets(MARKS))):
        direct=Counter(k*a%(108*D) for a in full) if gcd(k,D)==1 else {}
        rebuilt=defaultdict(int)
        for ell,(rows,mu) in views.items():
            if k%ell==0:
                for a in rows:
                    rebuilt[k*a%(108*D)]+=mu
        assert direct=={a:n for a,n in rebuilt.items() if n}
    print("Native phase",phase,"root counts",tuple(map(len,roots.values())),
          "all 8 true assignments and zero corrections; literal atoms (1,0)")


def elementary(primes, cap, a):
    # Use a single common denominator and integer updates in T.
    den=1
    values=[1]+[0]*cap
    for p in primes:
        roots=4-2*(a%p==0)-(a%p==6%p)-(a%p==(-6)%p)
        n,d=(p+1)*roots,p*(2*p-1)
        for k in range(cap,0,-1):
            values[k]=values[k]*d+values[k-1]*n
        values[0]*=d
        den*=d
    return tuple(F(n,den) for n in values)


def coefficients(bins,a,marks):
    degree=len(marks)
    def mult(A,B):
        out=defaultdict(F)
        for i,x in A.items():
            for j,y in B.items():
                if x and y and i+j<=degree:
                    out[i+j]+=x*y
        return out
    def add(A,B):
        out=defaultdict(F,A)
        for k,v in B.items():
            out[k]+=v
        return out

    # Independently collapse marked variables to one variable z and
    # retain the coefficient of z^degree. That top z-degree can arise
    # only by taking each original marked prime once.
    U,S={0:F(1)},{0:F(0)}
    expected={}
    for j,ps in sorted(bins.items()):
        m=13+2*j
        count=len(set(ps)&marks)
        e0=elementary((p for p in ps if p not in marks),m,a)
        cell=[{0:q} for q in e0]
        for k in range(count):
            for h in range(m,0,-1):
                cell[h]=add(cell[h],mult(cell[h-1],{1:F(1)}))
        u={}
        for h in range(m):
            u=add(u,{k:(-1)**h*q for k,q in cell[h].items()})
        v=cell[m]
        U,S=mult(U,u),add(mult(S,u),mult(U,v))
        q=m-count
        expected[j]=((-1)**count*sum((-1)**i*e0[i] for i in range(q)),
                     e0[q] if q>=0 else F(0))
    direct=U.get(degree,F(0))-S.get(degree,F(0))
    shifted=prod(u for u,v in expected.values())-sum(
        v*prod(U0 for h,(U0,V0) in expected.items() if h!=j)
        for j,(u,v) in expected.items())
    assert direct==shifted
    return direct,expected


def bin_checks(a):
    bins=defaultdict(list)
    for p in range(5,V+1,4):
        if trial(p):
            bins[bin_of(p)].append(p)
    assert tuple(map(bin_of,MARKS))==(2,1,0)
    direct,shifted=coefficients(bins,a,set(MARKS))
    assert direct<0 and shifted[0][1]>0 and shifted[1][1]>0
    wrong=prod(U for U,V in shifted.values())-sum(
        (-1 if j in (0,1,2) else 1)*V*prod(U0 for k,(U0,V0) in shifted.items() if j!=k)
        for j,(U,V) in shifted.items())
    assert wrong!=direct
    first=set(bins[0][:13])
    second=set(bins[1][:15])
    assert len(first)==13 and len(second)==15
    only,shifted=coefficients(bins,a,first)
    assert shifted[0]==(0,1) and only==-prod(u for j,(u,v) in shifted.items() if j)
    assert only<0
    over,_=coefficients(bins,a,first|{bins[0][13]})
    double,shifted=coefficients(bins,a,first|second)
    assert over==double==0 and shifted[0]==shifted[1]==(0,1)
    print("Exact collapsed marked polynomial: bins (2,1,0), sign ablation,",
          "single cap nonzero, overcap zero, two distinct caps zero;",
          sum(map(len,bins.values())),"split primes")


def parameters():
    a=F(10,9)
    for p in (5,13,17,193):
        assert F(p+1,2*p-1)/F(p-2,p)<=a
    assert a*(4+F(16,3))==F(280,27)
    assert 4+F(60,7)==F(88,7)
    for sigma in (F(1,8),F(1,2),F(333,500),F(1999,3000)):
        delta=min(1,(1-sigma)/(2*sigma))
        eps=min(F(1,64),(F(2,3)-sigma)/(32*(1-sigma)))
        assert 1-sigma-delta*sigma>0
        assert F(2,3)-sigma-16*eps*(1-sigma)>0
        assert 0<eps<F(1,32)
    assert D<2**45 and 29*F(1,96)<F(1,3)
    print("Uniform height/length margins and explicit rank base PASS")


if __name__=="__main__":
    parameters()
    A=None
    for phase in (73,181):
        for offsets in product((0,24),repeat=3):
            s,A,m,j=native(phase,offsets)
            divided_forms(m)
        projections(s,phase,m,j)
    bin_checks(A)
