"""TMPDIR="$PWD/.work" python3 -I -B -S code/commonpair.py | cmp - code/receipts/commonpair.txt"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial, gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "wave4" / "tools"))
import fibrekit as fk


def exp_bounds(x):
    x = F(x)
    assert 0 <= x <= 8
    lo = sum(x**i/factorial(i) for i in range(25))
    return lo, lo + x**25/factorial(25)/(1-x/26)


def constants():
    assert exp_bounds(".69")[1] < 2 < exp_bounds(".70")[0]
    assert exp_bounds(1)[1] < F("2.72")
    assert exp_bounds(6)[1] < 700 < F(".69") * 1024
    assert exp_bounds(7)[0] > 1000 and exp_bounds(5)[0] > 60
    assert exp_bounds("1.79176")[0] > 6
    assert 700**4 < 2**70
    for i in (0,1):
        assert 2*F("2.72")*160**(1+i)+1 < 2**(10+8*i)
    assert 1+F("1.40")+F(1,4)<3
    assert F(".069")*2**24 > 10**6
    assert 2**12+80 < 2**13 and 2**20 + 805*6 < 2**21
    assert F("4.5")*F("1.21")+1 < 8
    assert F("4.5")*F("2.01") < 10
    assert 6*2**21 < 2**24
    assert 18*3*2**42 < 2**48
    assert 48-176 == -128
    assert F(10,1023*2**69) < F(1,2**75)
    assert F(2,2**64)+F(1,2**75)<F(1,2**60)
    assert sum(F(1,2**i) for i in (42,46,60)) < F(243,10**15)
    assert 70+3*(2**12+1)+5*24 < F(".09")*2**24
    assert F(".2")-F(7,64)>F(".09")
    assert 176+12+8+12+5+10==223
    assert 4+2+2+1+2+4==15
    rows = [(4096,5,75,0,1800,110),(8192,10,100,0,1800,70),
            (8192,10,100,8,1800,54),(8192,10,1000,0,900,70),
            (8192,10,1700,0,180,90),(65536,10,164,0,1792,14)]
    gaps = []
    for l,gamma,delta,rho,chi,alpha in rows:
        assert alpha == 2000-chi-delta-3*gamma-2*rho
        assert l == 1 << (l.bit_length()-1)
        assert F(alpha,1000)*F(".69")*(l-1)>15
        gap = alpha*(l-1)-1000*(223+15*(l.bit_length()-1))
        assert gap>0
        gaps.append(gap)
    for l,factor,chi in [(4096,1,"1.8"),(8192,2,".90"),(8192,10,".18"),
                         (65536,1,"1.792")]:
        assert (F(chi)-F("1.79176")/factor)*F(".69")*(l-1)>F(1,3)
    print("constants OK; (3940) lower log2 margins x1000",gaps)


@lru_cache(maxsize=65536)
def factors(n):
    return tuple(fk.factorize(n).items())


@lru_cache(maxsize=65536)
def divisors(n):
    ds = [1]
    for s,b in factors(n):
        ds = [d*s**i for d in ds for i in range(b+1)]
    return tuple(ds)


def mu(n):
    f=factors(n)
    return 0 if any(b>1 for _,b in f) else (-1)**len(f)


@lru_cache(maxsize=65536)
def J0(n):
    return prod((F(s,s-1) for s,_ in factors(n)),start=F(1))


def sieve():
    # Sample lengths and sieve cutoffs for the finite identities in (3921)-(3923).
    ps=(2,3,5,7,11)
    A=257
    Z=23
    us=range(A,2*A)
    tables=expectations=0
    for D in (1,3,35,231):
        for eps in (0,1):
            expr=Counter()
            masks=Counter()
            for flags in product(range(2),repeat=len(ps)):
                roots = {s:f+eps*((2*D)%s!=0) for s,f in zip(ps,flags)}
                assert max(roots.values())<=2 and roots[2]<=1
                active=prod(s for s in ps if roots[s])
                support=[d for d in divisors(active) if d<=Z]
                g={d:prod((F(roots[s],s) for s,_ in factors(d)),start=F(1))
                   for d in divisors(active)}
                h={d:prod((F(roots[s],s-roots[s]) for s,_ in factors(d)),start=F(1))
                   for d in divisors(active)}
                gtotal=sum(h.values())
                assert gtotal==prod(F(s,s-roots[s]) for s in ps)
                G=sum(h[d] for d in support)
                lam={d:sum(mu(v//d)*mu(v)*h[v] for v in support if v%d==0)/(G*g[d])
                     for d in support}
                assert lam[1]==1 and max(map(abs,lam.values()))<=1
                assert sum(lam[x]*lam[y]*g[lcm(x,y)]
                           for x in support for y in support)==1/G
                survivors=0
                square=F(0)
                for u in us:
                    bad=prod(s for s,f in zip(ps,flags)
                             if (f and u%s==0) or (eps and (2*D*u+1)%s==0))
                    survivors+=bad==1
                    square+=sum(lam[d] for d in support if bad%d==0)**2
                assert survivors <= square
                assert abs(square-A/G)<=sum(len(divisors(d)) for d in support)**2
                expr[sum(flags)] += 1/gtotal
                masks[sum(flags)] += survivors
                tables+=1
            for t in (F(0),F(1,4),F(2,3),F(1)):
                prob={i:t**(len(ps)-i)*(1-t)**i for i in range(len(ps)+1)}
                assert sum(expr[i]*prob[i] for i in prob)==prod(
                    1-(1-t+eps*((2*D)%s!=0))/s for s in ps)
                exact=sum(t**sum(u%s==0 for s in ps) for u in us
                          if not eps or all((2*D*u+1)%s for s in ps))
                assert sum(masks[i]*prob[i] for i in prob)==exact
                expectations+=1
    print("Selberg supports and square identities",tables,"random-sieve expectations",expectations)


def gamma_s(s):
    return F(4,3) if s<=31 else F(2)


@lru_cache(maxsize=65536)
def I(n):
    return prod((gamma_s(s) for s,_ in factors(n)),start=F(1))


@lru_cache(maxsize=65536)
def JI(n):
    val=sum(mu(n//f)*f/I(f) for f in divisors(n))
    assert val>0
    return val


def gamma_order(D,h,g):
    k = D//gcd(h,g)
    if D>=16*k*k:
        return F(1)
    n=41**3*k*k
    a,b=0,1
    while b**3*D<n:
        b*=2
    while b-a>1:
        u=(a+b)//2
        if u**3*D<n:
            a=u
        else:
            b=u
    assert (b-1)**3*D<n<=b**3*D
    return min(F(D,max(h,g)),F(b,16))


def check_jordan(r):
    n=0
    product_factor=F(1)
    for s,b in factors(r):
        n+=b
        a = gamma_s(s)
        val = a*a*(1+b/a-(1+(b-1)/a)/s)
        assert val<=4+2*b<=6**b
        if b==1:
            assert val==(6-F(4,s) if s>31 else F(28,9)-F(16,9*s))
        if b==4 and s>31:
            assert val==12-F(10,s)
        product_factor *= val
    assert sum(JI(d) for d in divisors(r)) == r/I(r)
    assert I(r)**2*sum(JI(d)/d for d in divisors(r)) == product_factor <= 6**n
    return product_factor


class Label:
    def __init__(self,p):
        self.p=p
        h,g=self.h,self.g=fk.periods(p)
        D=self.D=lcm(h,g)
        q=self.q=fk.top_prime(p)
        a=self.a=dict(factors(D))[q]
        Q=self.Q=q**a
        r=self.r=D//Q
        C=self.C=(p-1)//(2*D)
        self.j,self.m=p.bit_length()-1,C.bit_length()-1
        self.X,self.L=1<<self.j,1<<self.m
        self.kappa=F(4,3) if q<=31 else F(1)
        self.G=gamma_order(D,h,g)
        assert self.G>=1 and p==2*D*C+1 and gcd(Q,r)==1
        assert self.X <= 4*D*self.L and D*self.L<self.X
        self.t={}
        self.z={}
        for d in divisors(r):
            x,y=h//gcd(h,d),g//gcd(g,d)
            assert lcm(x,y)*d==D
            self.t[d]=D//(d*max(x,y))
            self.z[d]=min(F(1),self.t[d]/self.G)
            assert self.G**2*self.z[d]>=1
            assert (p-1)%(2*C*Q*d)==0
            assert all(self.t[f]>=self.t[d] for f in divisors(d) if f in self.t)
        assert self.t[r]==1
        self.phi=self.kappa*check_jordan(r)


def labels():
    a2=g2=near=0
    for s in (3,5,29,31,37,41,97,997):
        for b in range(1,10):
            check_jordan(s**b)
    points=[]
    for p in fk.inert_primes(7,2**17-1):
        t=Label(p)
        points.append(t)
        a2+=t.a>=2
        g2+=t.G>1
        near+=t.X**21<=t.C**100<=t.X**40
    print("inert <2^17",len(points),"top exponent >=2",a2,"Gamma>1",g2,
          "C in exponent band",near,"extra prime powers",8*9)
    return points


def line(P,d):
    p,D=P.p,P.D
    y=defaultdict(list)
    for j in range(d):
        y[pow(25,(D//d)*j,p)].append(j)
    xi=frozenset((i,j) for i in range(d) for j in y[pow(9,(D//d)*i,p)])
    assert len(xi)==d
    i,j=min((i,j) for i,j in xi if gcd(i,j,d)==1)
    assert all((i*l%d,j*l%d) in xi for l in range(d))
    assert pow(9,(p-1)//d*i,p)==pow(25,(p-1)//d*j,p)
    return xi


def conditional(P,parity,nonzero):
    p,h,g=P.p,P.h,P.g
    z=(3**parity[0]+5**parity[1])%p if nonzero else 0
    assert bool(z)==bool(nonzero)
    fibre=fk.fibre(p,parity,z)
    G=P.G if nonzero else F(1)
    values={}
    for d in divisors(P.r):
        f,e=gcd(h,d),gcd(g,d)
        T=Counter()
        for a,b in fibre:
            for u in range(a%f,d,f):
                for v in range(b%e,d,e):
                    T[u,v]+=1
        T={key:F(x*P.D*f*e,h*g) for key,x in T.items()}
        assert max(T.values(),default=0)<=d*P.t[d]
        assert sum(T.values())==F(d*d*len(fibre)*P.D,h*g)
        assert sum(x*x for x in T.values())<=d**3*G**2
        values[d]=T
    return values


def fibre_pairs(points):
    bins=defaultdict(list)
    weights=0
    for p in points:
        if p.p>=4096:
            continue
        p.xi={d:line(p,d) for d in divisors(p.r)}
        bins[p.q].append(p)
    pairs=with_overlap=changes=0
    for group in bins.values():
        for parity in product(range(2),repeat=2):
            for nz in (0,1):
                for p in group:
                    p.cond=conditional(p,parity,nz)
                    weights+=len(p.cond)
                for p in group:
                    for t in group:
                        e=gcd(p.r,t.r)
                        v,w=p.cond[e],t.cond[e]
                        haar=sum(x*w.get(k,0) for k,x in v.items())/F(e*e)
                        assert I(p.r)*I(t.r)/I(e)==I(lcm(p.r,t.r))
                        if not nz:
                            agree=[d for d in divisors(e) if p.xi[d]==t.xi[d]]
                            b=len(p.xi[e]&t.xi[e])
                            assert set(agree)==set(divisors(b)) and haar<=b
                            bound=sum(JI(d) for d in agree)
                        else:
                            assert haar<=e*p.G*t.G*min(p.z[e],t.z[e])
                            bound=p.G*t.G*sum(JI(d)*min(p.z[d],t.z[d]) for d in divisors(e))
                        assert haar/I(e)<=bound
                        pairs+=1
                        with_overlap+=e>1 and t.p!=p.p
                        changes+=(p.j,p.m,p.a)!=(t.j,t.m,t.a)
                for p in group:
                    del p.cond
    print("conditional fibre tables",weights,"ordered tests",pairs,
          "overlap e>1 distinct",with_overlap,"different groups",changes)


def toy_schur(points):
    # Keep the true orders and the arithmetic support. Use rational test
    # weights for w and Lambda, since none of these primes reaches j >= 1024.
    bins=defaultdict(list)
    for t in points:
        bins[t.j,t.m,t.q,t.a].append(t)
    tested=rows=mixed=0
    for group in bins.values():
        for nz in (0,1):
            small=group[0].j<12
            cells=defaultdict(list)
            p_rhs=F(0)
            for p in group:
                wt=F(1+p.C%7,7)
                y=F(1+p.p%13,13)
                G=p.G if nz else F(1)
                rhs=F(0)
                for d in divisors(p.r):
                    v=p.r//d
                    U=F(p.X,p.L*p.Q*d)
                    assert U/4 <= v < U
                    Lam=F(5+v%5,5)+(F(2+p.Q%3,d+1) if not nz else F(0))
                    z=p.z[d] if nz else F(1)
                    rhs+=JI(d)*z/(d*Lam)
                    key=(d,p.xi[d] if (small and not nz) else None)
                    cells[key].append((y*I(p.r)*G/p.D,z,wt*Lam/(J0(2*p.D)*p.D)))
                phi=p.kappa*I(p.r)**2*G**2*rhs
                assert 0<phi<=p.phi*G**2
                p_rhs+=y*y*J0(2*p.D)*phi/(wt*p.D)
            cap=F(0)
            cell_rhs=F(0)
            for (d,_),data in cells.items():
                R=sum(a[2] for a in data)
                cap=max(cap,d*R)
                # Before taking the geometric mean, the pair has the smaller z.
                zmin=sum(a[0]*b[0]*min(a[1],b[1]) for a in data for b in data)
                u=sum(a[0]**2*a[1]/a[2] for a in data)
                assert zmin<=R*u
                cell_rhs+=group[0].kappa*JI(d)*R*u
                rows+=1
                mixed+=len(data)>1
            assert cell_rhs<=cap*p_rhs
            tested+=1
    print("Schur group-type tests",tested,"projection cells",rows,
          "cells with multiple primes",mixed)


def extra_constants():
    assert exp_bounds(".694")[0] > 2
    assert exp_bounds(5)[0] > 80
    assert F(".69")*23>15 and F(".69")*2**24>1000**2
    assert F(".69")*2**24>exp_bounds(8)[1]**2
    assert exp_bounds(3)[0]>16
    assert 10*F("8.5")*3==255<256
    assert F(2,2**64)+F(1,2**75)+F(1,2**63)<F(1,2**60)
    assert 147**25*2**3 < (2**8)**25
    assert F(".79")*F(".12") < F(".095")
    assert F(".155")*1024 > 92+5*10
    assert F("2.1")**3==F("9.261") < 16
    assert 41**3 > 16**4
    lower=[]
    for a in range(6,17):
        l=2**a
        phi=F(".694")/(F(".69")*(l-1)-F("1.40")*a-6)
        eta=F(85+5*l,2**l)
        threshold=F(1,4)-(phi/4+eta)/(2-phi)
        lower.append(int(10**7*threshold))
    assert lower==[2469797,2487864,2494523,2497399,2498734,2499376,
                   2499690,2499845,2499923,2499961,2499980]
    margins=[]
    for a,ds in [(11,(400,900)),(13,(360,860)),(16,(350,850))]:
        l=2**a
        for rho,d in enumerate(ds):
            power=2*d-1000*rho-694
            assert power*F(".69")*(l-1)>6000
            margin=power*(l-1)-1000*(96+6*a)
            assert margin>0
        margins.append(margin)
    print("(3951) lower x1e7",lower)
    print("(3952) lower log2 margins x1000",margins)


def extra_coupon(points):
    groups=defaultdict(list)
    usable=0
    for t in points:
        k=t.D//gcd(t.h,t.g)
        a=F("9.261")*k*k
        h=max(t.h,t.g)
        assert F("2.1")**3*t.C**4*k*k/F((t.p-1)//2)==a*t.C**3/t.D
        if t.G==1:
            assert a<=t.D or h==t.D
        if a<=t.D or h==t.D:
            assert min(a/t.D,F(t.D,h)**3)<=1
            usable+=1
        groups[t.j,t.C].append(t)
    cases=0
    for group in groups.values():
        assert len(group)==len({t.D for t in group})
        pairs=[(t.kappa*I(t.r),2**len(factors(t.D))) for t in group]
        assert all(K<=major for K,major in pairs)
        for b in range(7):
            x=2**b
            lhs=sum(K/min(K,x) for K,_ in pairs)
            tail=sum(K for K,_ in pairs if K>x)
            bound=sum(major for _,major in pairs if major>=x)
            assert x*lhs<=x*len(pairs)+tail<=x*len(pairs)+bound
            cases+=1
    trials=0
    for a in (6,8,10,12):
        n=2**a-1
        fs=[len(factors(m)) for m in range(1,n+1)]
        primes=[s for s in range(2,n+1) if factors(s)==((s,1),)]
        S=sum(F(1,s) for s in primes)
        for b in range(max(fs)+2):
            count=sum(j>=b for j in fs)
            assert count<=n*S**b/factorial(b)
            lhs=sum(2**j for j in fs if j>=b)
            assert lhs<=n*sum((2*S)**k/factorial(k) for k in range(b,max(fs)+1))
            trials+=1
    print("true (j,C) groups",len(groups),"truncations",cases,
          "(3949) hits",usable,"integer tail checks",trials)


def divisor_constants():
    eta=F(85+3*8192,2**8192)
    phi=F(".694")/(F(".69")*8191-F("1.40")*13-6)
    assert F(".694")/(F(".69")*8191-F(".70")*13-1)<F(".0002")
    assert F(".2699")+eta < F(".27")*(1-phi)
    assert 2*(F(".5")-F("1.5")*F(".27")) > F(".27")/2
    assert F("1.5")*(F(".5")-F(".27"))>F(".2699")
    c=F(".2539")
    beta=(c+eta)/(1-phi)
    assert 31*c/32+beta<F(".5")
    assert beta-c<F(".000032")<F(".21")/32
    row_bounds=[]
    for a,cap in ((13,31),(14,16),(15,8),(16,4)):
        l=2**a
        phi0=F(".694")/(F(".69")*(l-1)-F("1.40")*a-6)
        eta0=F(85+3*l,2**l)
        c=F(".250000001")
        beta=(c+eta0)/(1-phi0)
        assert max(c+beta-F(".5"),beta-c)<F(cap,10**6)
        assert beta/2<F(".126")
        row_bounds.append(cap)
    assert -F(".000032")<F(".5")-2*c-(F(".5")-c)*phi-F(85+5*8192,2**8192)
    assert F(".7498")+c-1+F(".000032")*3 < -F(".0001")
    assert (F("2.1")**3*2)<32
    assert 180<2**8
    assert F(".0002")+F(".2699")+F(".135")-F(".5")< -F(".09")
    assert F(".095")*6>F(".5")
    assert F(".005")*8191>40 and 2**40>8192*8
    assert F(".10")*8191>31 and F(1,2**31)<F(1,10**9)
    assert F(".72")*8191>30 and 5*F(".0001")<F(".21")/32
    assert 64*80 < 2**13
    assert F(".694")-1+F(".28")-1+F(".005")==-F("1.021")
    assert F(".694")-1-F(".72")==-F("1.026")
    assert 640*(2**11+6)+160*(256+1)<2**23
    assert F(".021")*8191 > 130+23+1+8 and F(4)/F(".021")<256
    print("(3956) residual exponent upper x1e6",row_bounds)


def divisor_shapes():
    shapes=Counter()
    types=Counter()
    for C in range(3,2**14,2):
        ps=sorted((s for s,e in factors(C) for _ in range(e)),reverse=True)
        ell=ps[0]
        ds=divisors(C)
        # c=m/100 and beta=b/100 are toy parameters for (3955)-(3956).
        for m,b in ((23,24),(24,25),(24,27),(25,26),(26,27)):
            lo,hi=C**b,C**(50-b)
            if any(t*t>=lo and t<=hi for t in (d**m for d in ds)):
                shapes["middle"]+=1
                continue
            assert m+b>50
            if ell**m>hi:
                assert (C//ell)**m<C**(m+b-50)
                shapes["one"]+=1
            else:
                s=ps[1]
                assert s**(2*m)>C**(100-3*b)
                a=C//(ell*s)
                assert (a*ell)**(2*m)<lo
                assert (a*ell)**m<s**m*C**(b-m)
                shapes["two" if ell!=s else "square"]+=1
        for V,T in ((1,2),(2,4),(3,5)):
            if C<(V*T)**2:
                continue
            if ell**2>=C:
                types[1]+=1
                continue
            n=C//ell
            if (ell*V*T)**2>C and (ps[1]*V*T)**2>=C:
                s=ps[1]
                assert C<n**2<=C*(V*T)**2 and 1<n//s<=(V*T)**2
                assert ps[-1]<=(V*T)**2
                types[3]+=1
                continue
            d=1
            for s in ps:
                d*=s
                if d*d>=C*V**2:
                    break
            assert d*d>=C*V**2 and d*T<=C and C%d==0
            types[2]+=1
    assert all(shapes[k] for k in ("one","two","middle","square"))
    assert all(types[k] for k in (1,2,3))
    print("(3956) toy shapes",sorted(shapes.items()),
          "(3958) toy choices",sorted(types.items()))


def angular_constants():
    assert F(".88")/8==F(".11")
    assert 1-F(".11")/F(".112")==F(1,56)>F(1,64)
    assert 8*F(8,7)**7>20
    for z,L,logbound in ((2,14,25),(4,4096,29)):
        assert F(z**8,20*L)<1
        assert F(512*z**7)/(1-F(z**8,20*L))**2 < 2**logbound
    assert F(".126")*3+F(".112")==F(".49")
    assert F(".0045")*8191>36
    assert F(".003")*2**36>20510*8192+32
    assert F(".0045")*F(".69")*8191>1
    assert 3**3>2**4
    assert F("2.02")*6>F("5.95")+F("8.75")*F(".701")
    assert F("1.42")**2>2 and F("2.42")*(F("2.02")*(3+F(4,27))+F(".70")/27)<16
    assert 3/(2*F(".69"))<F("2.2")
    assert F(".126")*3+2*F(".004")+F(".112")+F(2,2**36)+F(".0002")<F(".5")
    assert F("14")*F(".0045")+F(".0045")==F(".0675")
    assert (122-25-6-1)*F(".69")>61
    assert F(".0675")+F(".90")==F(".9675")
    assert 2**20*8192 < 2**(8191*9//10)
    assert F(40,3)*640*4 < 2**16
    assert F(".0325")*8191>138+7+110 and 4/F(".0325")<128
    assert F(".69")*8191>2**12
    assert 23+13 < F(".0045")*8191
    assert 580+17*13 < F(".10")*8191
    assert F(".10")*F(".69")*8191>17
    assert F(".003")*2**23>20510+32
    assert F(".498")+F(2,2**35)+F(".0002")<F(".5")
    assert F(".250000001")-F(".001")>F(".249999999")-F(".001")>F(".24")
    assert 138+23*15-580==-97 and F(".69")**2*8190>2**11
    assert 97+11>100+1
    assert sum(F(1,2**k) for k in (64,64,75,63,70,100)) < F(1,2**60)
    print("angular constants (3961)-(3969) OK; optional W coefficient log2",-580,
          "window cost coefficient log2",-97)


def subset_test():
    ps=[s for s in range(3,200,2) if factors(s)==((s,1),)]
    tested=kept=0
    for h in range(34):
        for shape in (0,1):
            bs=ps[:h]
            m=prod(s**(1+(i%5 if shape else 0)) for i,s in enumerate(bs))
            k=h//8
            count=sum(prod(c)**55<=m**7 for c in combinations(bs,k))
            assert count*56>=comb(h,k) and comb(h,k)*(h+1)>=20**k
            assert 2**h<=2**25*count*14**k and 4**h<=2**29*count*4096**k
            kept+=count
            tested+=1
    print("(3962) toy subsets",tested,"retained",kept)


def subgroup_sieve():
    tested=0
    for uw in (1,3,5,9,15,25,63,105,3*5*7*11):
        for y in (3,7,11,15,29):
            ds=[i for i in range(1,y+1,2) if mu(i)]
            def g(i):
                return F(1,i)*J0(uw*i)/J0(uw)
            b={d:prod((g(s)/(1-g(s)) for s,_ in factors(d)),start=F(1)) for d in ds}
            G=sum(b.values())
            assert G>=sum(F(1,j) for j in range(1,y+1,2))
            lam={d:sum(mu(v//d)*mu(v)*b[v] for v in ds if v%d==0)/(G*g(d)) for d in ds}
            assert lam[1]==1 and max(map(abs,lam.values()))<=1
            assert sum(lam[i]*lam[j]*g(lcm(i,j)) for i in ds for j in ds)==1/G
            tested+=1
    print("(3965) subgroup sieve tests",tested)


def projection_test(points):
    groups=atoms=0
    for T in (1,3,5,7,9,11,15,21,25,27):
        for E in (T,3*T):
            vec=[(i,j) for i in range(E) for j in range(E) if (i*T)%E==(j*T)%E==0]
            mass=excess=0
            for x in range(T):
                for z in range(T):
                    count=sum((u*x+v*z)%E==0 for u,v in vec)
                    assert count==T*gcd(T,x,z)
                    wt=1
                    for s,b in factors(T):
                        m=s**b
                        index=(x%m)*m+z%m
                        wt*=2 if index<m*m//2 else int(index==m*m//2)
                    mass+=wt
                    excess+=wt*gcd(T,x,z)
                    atoms+=1
            assert mass==T**2
            assert F(excess,mass)<=prod(1+F(2,s) for s,_ in factors(T))
            groups+=1
    true_tests=lines=0
    for t in points:
        for u in divisors(t.C):
            m=(t.p-1)//(2*u)
            for y in (3,7,29):
                E=prod(s**b for s,b in factors(m) if s<=y)
                T=prod(s**b for s,b in factors(t.D) if s<=y)
                assert E//gcd(E,t.C//u)==T and gcd(m//E,t.D)==t.D//T
                assert all(s>y for s,_ in factors(m//E))
                true_tests+=1
                if T<=21:
                    a=Counter(pow(9,(m//E)*i,t.p) for i in range(T))
                    b=Counter(pow(25,(m//E)*i,t.p) for i in range(T))
                    assert sum(v*b[k] for k,v in a.items())==T
                    lines+=1
    print("(3964) groups",groups,"atoms",atoms,"true smooth projections",true_tests,
          "direct line counts",lines)


if __name__=="__main__":
    constants()
    sieve()
    points=labels()
    fibre_pairs(points)
    toy_schur(points)
    extra_constants()
    extra_coupon(points)
    divisor_constants()
    divisor_shapes()
    angular_constants()
    subset_test()
    subgroup_sieve()
    projection_test(points)
