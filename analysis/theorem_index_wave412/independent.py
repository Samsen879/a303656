"""Independent exact #3071 controls using 17 and 1009 in different bins."""
from collections import defaultdict
from fractions import Fraction as F
from math import floor, gcd, isqrt, prod


P,Q,V = 17,1009,2**15
D = P*Q
X,H,SCALE = 2**1440,2**960,2**480
M = 108*D
MU = {1:1,P:-1,Q:-1,D:1}


def trial(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def combine(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)


def literal_m(s,j):
    return s*s+4+(s-3+s*j)**2+(2+2*j)**2-12


def native(phase, shared, full_removal=False):
    # Primitive top (s,2) and initial bottom (s-3,2).
    # The two marked primes have exact pivot depth 0 or 2.
    s_class,s_mod=1,216
    j_class,j_mod=(72 if phase==73 else 18),216
    for p,offset in ((P,0),(Q,24)):
        value=p*p if shared%p==0 else 1
        s_class=combine(s_class,s_mod,value,p**3)
        s_mod*=p**3
        local=next(k for k in range(p) if (literal_m(value,k)+offset)%p==0)
        j_class=combine(j_class,j_mod,local,p)
        j_mod*=p
    target=(108 if full_removal else M)*SCALE//34
    j=target+(j_class-target)%j_mod
    target=2*isqrt(X)//(3*(j+1))
    s=target-(target-s_class)%s_mod
    assert s>0 and gcd(s,D)==shared and s%2 and j%2==0
    for p in (P,Q):
        if shared%p==0:
            assert s%p**3==p*p
    A=s*s+4
    x=1-F(3*s,A)
    a0=A+F(36,A)-12
    m=literal_m(s,j)
    c,b=s-3+s*j,2+2*j
    assert gcd(s,2)==1 and b*s-c*2==6 and c%2==b%2==0
    assert (s-b)**2+(2+c)**2==m and (s+b)**2+(2-c)**2==m+24
    assert m%216==phase and m%P==0 and (m+24)%Q==0
    assert a0+A*(x+j)**2==m and A*A<X
    f0=x+j+F(M,3)
    S=A*f0
    R0=A*f0*f0
    start=a0+R0
    assert X<3*start and start<X and a0<=start-H and 2*A<start+12
    assert H/R0<F(1,10000)
    assert start+H-a0<A*(f0+F(M,12))**2
    # Elementary 6<log(log(X))<8, and sqrt(1+u)<=1+u/2.
    # Consequently these rational bounds hold at both actual endpoints.
    lower=6*S/H
    upper=8*(S+F(A*H,2*S))*F(101,100)/H
    def state(r):
        xi=F(1,108*r)
        if xi>20*upper:
            return "inactive"
        if 4*upper<xi<20*lower:
            return "outer"
        assert xi<4*lower
        return "plateau"
    expected=["plateau"]*4 if full_removal else ["inactive","outer","plateau","plateau"]
    assert [state(r) for r in (1,P,Q,D)]==expected

    def gate(jj,p):
        z=literal_m(s%p,jj%p)%p
        return z*(z+24)%p==0

    for ell,mu in MU.items():
        r=D//ell
        for sign in (-1,1):
            k=sign*ell
            assert F(k,108*D)==F(sign,108*r) and gcd(k,D)==ell
            assert sum(w for l,w in MU.items() if k%l==0)==int(r==D)
        indices=[j+108*r*i for i in range(ell)]
        assert all(gate(i,r) and literal_m(s%216,i%216)%216==phase for i in indices)
        count=sum(gate(i,D) for i in indices)
        factor=prod(sum(gate(i,p) for i in range(p)) for p in (P,Q) if ell%p==0)
        assert F(mu*count,108*D)==F(mu,108*r)*F(factor,ell)
        d=gcd(r,s)
        e=r//d
        zstar,t0=c%e,b%d
        value=pow(e,-1,d*s)*((s*t0-6)*pow(2,-1,d*s)-zstar)%(d*s)
        assert (c-zstar)//e%(d*s)==value
    for start,want in ((m-H,1),(m,0)):
        assert X<=3*start and start<=X and a0<=start-H
        assert int(A*(x+j)**2<=start+H-a0)-int(A*(x+j)**2<=start-a0)==want
    adverse=[]
    for p in (P,Q):
        if shared%p:
            continue
        partner=D//p
        for k in range(1,p):
            base=j+108*partner*k
            bad=base+M*floor((f0-x-base)/M+F(1,2))
            if gate(bad,p):
                continue
            assert gate(bad,partner) and not gate(bad,D)
            assert literal_m(s,bad)%216==phase and abs(x+bad-f0)<=F(M,2)
            assert s*(2+2*bad)-2*(s-3+s*bad)==6
            e=D//gcd(s,D)
            delta=s*(bad-j)
            assert delta%(e*s)==0 and delta%(p*e*s)!=0
            assert (2+2*bad)%p != b%p
            adverse.append((p,bad-j,literal_m(s,bad)%p))
            break
        else:
            raise AssertionError("missing shared-pivot near miss")
    return A,adverse


def bin_number(p):
    j,e=0,2
    while p**e<=V:
        j+=1
        e*=2
    return j


def coefficient_checks(A):
    # Exact elementary-symmetric arrays with one integer common denominator.
    bins=defaultdict(list)
    for p in range(5,V+1,4):
        if trial(p):
            bins[bin_number(p)].append(p)
    assert sum(map(len,bins.values()))>1700
    marked={bin_number(P):P,bin_number(Q):Q}
    assert set(marked)=={0,1}

    def optional_roots(p):
        return 4-2*int(A%p==0)-int(A%p==6%p)-int(A%p==(-6)%p)

    for p in marked.values():
        # Independently read the two quadratic roots from a primitive
        # determinant line with the same A when testing the actual marks.
        s=isqrt(A-4)
        assert s*s==A-4
        count=sum(literal_m(s%p,k)%p*((literal_m(s%p,k)+24)%p)%p==0
                  for k in range(p))
        assert count==optional_roots(p)
    arr={}
    for j,ps in bins.items():
        m=13+2*j
        den=1
        coeff=[1]+[0]*m
        for p in ps:
            if p in (P,Q):
                continue
            n=(p+1)*optional_roots(p)
            d=p*(2*p-1)
            for k in range(m,0,-1):
                coeff[k]=d*coeff[k]+n*coeff[k-1]
            coeff[0]*=d
            den*=d
        arr[j]=m,[F(x,den) for x in coeff]

    def raw(values):
        return prod(u for u,v in values.values())-sum(
            v*prod(u2 for j2,(u2,v2) in values.items() if j2!=j)
            for j,(u,v) in values.items())

    def corner(a,b):
        z={0:a,1:b}
        data={}
        for j,(m,e) in arr.items():
            ex=[e[0]]+[x+z.get(j,0)*y for x,y in zip(e[1:],e[:-1])]
            data[j]=sum((-1)**i*ex[i] for i in range(m)),ex[m]
        return raw(data)
    via_corners=corner(1,1)-corner(1,0)-corner(0,1)+corner(0,0)
    shifted={}
    wrong={}
    for j,(m,e) in arr.items():
        s=int(j in marked)
        u=(-1)**s*sum((-1)**k*e[k] for k in range(m-s))
        v=e[m-s]
        shifted[j]=u,v
        wrong[j]=u,(-1)**s*v
    assert shifted[0][1]>0 and shifted[1][1]>0
    assert via_corners==raw(shifted)>0 and via_corners!=raw(wrong)
    print("Full Brun polynomial",sum(map(len,bins.values())),
          "split primes: marked bins (1,0), both corrections nonzero, sign ablation fails")


def disjoint_reciprocal():
    cells=([(13,17),(29,37)],[(257,269),(1009,1013)])
    lists=[[(p,q) for p in ps for q in qs] for ps in cells[0] for qs in cells[1]]
    products=[p*q for group in lists for p,q in group]
    assert len(products)==len(set(products)) and D in products
    assert all(p!=q and p%4==q%4==1 and trial(p) and trial(q)
               for g in lists for p,q in g)
    total=sum(F(1,n) for n in products)
    assert total==sum(F(1,p)*F(1,q) for g in lists for p,q in g)
    assert total==sum(F(1,p) for ps in cells[0] for p in ps)*sum(
        F(1,q) for qs in cells[1] for q in qs)
    assert all(n<=2**18 for n in products)
    print("Exact reciprocal mass of", len(products),"distinct products:",total)


if __name__=="__main__":
    assert P<Q and D<2**18 and V==2**15
    assert F(1,96)<F(1,87) and F(1,80)<F(1,72)
    assert F(2,3)-F(23,36)-2*F(1,80)==F(1,360)
    disjoint_reciprocal()
    for phase in (73,181):
        for shared in (1,P,Q,D):
            A,adverse=native(phase,shared)
            print("Native",phase,"shared",shared,"both signed lifts and endpoint atoms (1,0);",
                  "false coarse (prime, shift, m residue)",adverse)
        coefficient_checks(A)
        native(phase,1,full_removal=True)
    print("Full removal first harmonic also plateaus on a separate original row in each phase")
    print("Surviving support at both endpoints for (1,17,1009,D): inactive, outer, plateau, plateau")
