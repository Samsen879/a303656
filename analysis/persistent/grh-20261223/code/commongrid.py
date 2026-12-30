"""TMPDIR="$PWD/.work" python3 -I -B -S code/commongrid.py | cmp - code/receipts/commongrid.txt"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

base = Path(__file__).parent
cp = run_path(str(base / "commonpair.py"))
Label, fk, exp_bounds = cp["Label"], cp["fk"], cp["exp_bounds"]
factors, divisors, mu = cp["factors"], cp["divisors"], cp["mu"]
pr = run_path(str(base / "pairray.py"))
conv, jacobi, check = pr["conv"], pr["jacobi"], pr["check"]


def constants():
    n, H, K = 8190, 5600, 5700
    assert exp_bounds(".69")[1] < 2 < exp_bounds(".694")[0]
    assert exp_bounds(1)[0]**9 > K > n*F(".694") > n*F(".69") > H
    assert F("2.72") > exp_bounds(1)[1]
    assert F("2.72")**4*(1+2*H) <= 2**8*H
    for c, k in [(2**8*K, 3), (K+1, 2), (400, 2), (17, 1),
                 (2**191*8*K*9**2, 40), (256, 1), (16, 20)]:
        assert c <= 2**(k*n//1000) and k*n%1000>0
    assert F(3,H) < F(".001")
    assert 1*1000==990+3+2+5
    assert F(".69")/256 > F(1,400)
    assert F(".75")*F(".69")/4 > F(".12")
    assert 2 < F(".12")*2**(n*993//1000)
    assert 17*2 < 2**(n//1000)
    assert 990-2-1 >= 985
    assert F(2,64) == F(1,2*16)
    assert 16*15*2**16*2*4 < 2**28
    assert 20-985+27-160+50 == -1048
    assert -985+200+27+730 == -28
    assert 2**(28*n//1000) >= 2
    assert 2*730-160 == 1300 and 3*730-160 == 2030
    assert 730-160+1900 == 2470
    assert 2*80*16*16 < 2**(26*n//1000-195)
    assert 40+30-100+4 == -26
    assert 2**30*2**16*15*17*4*2*8*8 < 2**66
    assert -3000+6+81+130+1500+220 == -1063
    for k,e,gap in ((48,29,350),(63,66,430)):
        assert 80*2**e*1000 < k*2**(k*(n-1)//1000-gap)
    charges = (189,72,590,350,195,430)
    assert sum(F(1,2**e) for e in charges) < F(1,2**71)
    all_charges = ((64,64,75,63,70,70,100,100,200,247,247)
                   +(72,499)*4+(103,103,72,72,72,71,71))
    assert sum(F(1,2**e) for e in all_charges) < F(1,2**60)
    assert 15*2**17 < 2**(n*10//1000)
    assert 120*2<2**(n//1000)
    assert (1+F(".05")*K/F(".69"))**2 < F(3,2)*2**(n//100)
    assert F(2,H)<F(".01")
    assert 2*15-25==5 and F(".15")*F(".001")>F(".00001")
    assert 2**20*2**16*15**2*2**17*8*8<2**67
    assert -2000+4+54+800==-1142
    for k,e,gap in ((63,70,430),(142,67,1080)):
        assert 80*2**e*1000 < k*2**(k*(n-1)//1000-gap)
    extra=(590,195)*12+(430,1080)
    assert sum(F(1,2**e) for e in charges+extra)<F(1,2**71)
    assert 3<2**(n*14//100) and 2*65==130 and 65-10-50==5
    assert 16<2**(n*5//100) and 12*2**17<2**(n*3//1000)
    assert 2*15<6**2 and 17*12 < 2**(n//4)
    assert exp_bounds(6)[0]>240
    assert (20+F("1.10")*K < 2**(n//2)*(F(".40")*H-6))
    assert K<F(".00001")*F(".69")*2**(n//2)
    assert 15000-1==14999
    assert 2*K<F(".00001")*F(".69")*2**(n//4)
    assert 2+F(".25")*K < H*2**(n//2)
    print("constants (5504),(5513)-(5516),(5520)-(5526),(5533)-(5537),(5544)-(5564) OK")


def tuplesieve():
    # Small cutoffs for exact square weights, including omitted and negative shifts.
    chk = Counter()
    for shifts in [(0,), (0,2), (0,-3), (0,2,6), (0,4,-2,8),
                   (0,-3,9,51), (0,3,7,-2,5)]:
        t=len(shifts)
        E=prod(fk.primes_upto(t))*prod(abs(a-b) for a,b in combinations(shifts,2))
        for y,Z in ((17,23), (19,105), (31,120)):
            ps=[s for s in fk.primes_upto(y) if E%s]
            assert all(s>t and len({b%s for b in shifts})==t for s in ps)
            ds=[1]
            for s in ps:
                ds.extend([d*s for d in ds if d*s<=Z])
            g={d:F(t**len(factors(d)),d) for d in ds}
            weight={d:prod((F(t,s-t) for s,b in factors(d)),start=F(1)) for d in ds}
            G=sum(weight.values())
            Gstar=prod((F(s,s-t) for s in ps),start=F(1))
            lam={d:sum(mu(e//d)*mu(e)*weight[e] for e in ds if e%d==0)
                 /G/g[d] for d in ds}
            assert lam[1]==1 and all(abs(x)<=1 for x in lam.values())
            assert G<=Gstar
            assert sum(lam[d]*lam[e]*g[d]*g[e]/g[gcd(d,e)]
                       for d,e in product(ds,repeat=2))==1/G
            # A direct check on [1,N], with exact Selberg majorant.
            N=571
            total=0
            survivors=0
            for n in range(1,N+1):
                u=prod(n+h for h in shifts)
                left=sum(lam[d] for d in ds if u%d==0)**2
                right=int(all(u%s for s in ps))
                assert left>=right
                total+=left
                survivors+=right
                chk["positions"]+=1
            assert survivors<=total and abs(total-N/G)<=Z**4
            chk["survivors"]+=survivors
            chk["tests"]+=1
            chk["weights"]+=len(ds)
            chk["omit"]+=len(fk.primes_upto(y))-len(ps)
    print("translated tuples",dict(chk))


def true_orders():
    # Explicit examples. The first column C=1 does not meet (5503).
    cases=((669611,(1,3,31),0,(230136,84994,158052),47,299,22),
           (2727173,(1,7,61),1,(124425,1099487,1771083),500,571,-166))
    for q,cs,theta,es,a,b,N0 in cases:
        ps=tuple(2*q*c+1 for c in cs)
        for u in (q,)+ps:
            assert u>5 and all(u%d for d in range(2,isqrt(u)+1))
        assert len(set(es))==3 and 0<max(a,b)<=isqrt(q)
        for p,c,e in zip(ps,cs,es):
            assert fk.is_inert(p) and pow(5,(p-1)//2,p)==p-1
            P=Label(p)
            assert P.h==P.g==P.D==P.q==q and P.C==c and P.r==1
            G=9*pow(25,-theta,p)%p
            assert pow(G,q,p)==1 and G!=1 and 0<e<q
            assert pow(G,e,p)==25 and pow(G,1+theta*e,p)==9
            root=pow(G,c,p)
            assert pow(root,q,p)==1 and root!=1
            assert pow(root,1+theta*e,p)==pow(3,2*c,p)
            assert pow(root,e,p)==pow(5,2*c,p)
        assert (b-a)*es[0]+a*es[1]-b*es[2]==N0*q
        gamma=(es[1]-es[0])*pow(es[2]-es[0],-1,q)%q
        assert (a*gamma-b)%q==0
        print("actual triple",q,ps,"theta",theta,"e",es,"a,b,N",a,b,N0)


def small_relation(gamma,q):
    B=isqrt(q)
    seen={}
    for a,b in product(range(B+1),repeat=2):
        k=(a-b*gamma)%q
        if k in seen:
            c,d=seen[k]
            u,v=a-c,b-d
            assert 0<abs(u)<=B and 0<abs(v)<=B and u!=v and (u-v*gamma)%q==0
            return u,v
        seen[k]=(a,b)
    raise AssertionError


def projective():
    counts=Counter()
    for q in (5,7,11):
        for g in range(2,q):
            small_relation(g,q)
        maps=[]
        # Value q denotes infinity in this block. A matrix of cross products
        # encodes (5523), including its values at the three original points.
        for tri in permutations(range(q+1),3):
            (u,v),(x,y),(r,s)=((1,0) if k==q else (k,1) for k in tri)
            c,d=(y*u-v*x)%q,(s*u-v*r)%q
            assert c*d%q
            vals=[]
            for h in range(q+1):
                num=c*((r-h*s) if h!=q else -s)%q
                den=d*((x-h*y) if h!=q else -y)%q
                assert num or den
                z=(num*pow(den,-1,q))%q if den else q
                vals.append(z)
                if h!=q and h not in tri:
                    e,f,g=(0 if k==q else pow(k-h,-1,q) for k in tri)
                    assert z==(f-e)*pow(g-e,-1,q)%q
                    counts["evaluations"]+=1
            assert [vals[k] for k in tri]==[1,q,0]
            assert len(set(vals))==q+1
            maps.append(tuple(vals))
        assert len(set(maps))==len(maps)
        counts["maps"]+=len(maps)
        for X,Y in combinations(maps,2):
            t=sum(a==b for a,b in zip(X,Y))
            assert t<=2
            counts["agreements_"+str(t)]+=1
    print("projective comparisons",dict(sorted(counts.items())))


def jacobi3():
    # Here m=q is only a common projection of the true orders.
    stats=Counter()
    primes=fk.inert_primes(7,6000)
    for q in (7,11,13):
        for theta in (None,0,1,3):
            cols=[]
            for p in primes:
                if (p-1)%q:
                    continue
                M=(p-1)//2
                G=(9*pow(25,-theta,p))%p if theta is not None else 25
                root=pow(G,M//q,p)
                if root==1:
                    continue
                assert pow(root,q,p)==1 and lcm(*fk.periods(p))%q==0
                # Direct comparison on a small subgroup of order at most 13.
                roots={pow(root,j,p):j for j in range(q)}
                u,v=[roots[pow(A,(p-1)//q,p)] for A in (3,5)]
                e=v if theta is not None else u
                assert ((u-1-theta*e)%q==0 if theta is not None else v==1)
                if e in [t[0] for t in cols]:
                    continue
                polys={}
                for A,U in ((3,u),(5,v)):
                    Y,U0=jacobi(p,q,root,A)
                    assert U==U0
                    polys[A]=Y,U
                cols.append((e,p,root,polys))
                stats["positions"]+=1
                if len(cols)==4:
                    break
            assert len(cols)==4
            for rows in combinations(cols,3):
                es=[x[0] for x in rows]
                gamma=(es[1]-es[0])*pow(es[2]-es[0],-1,q)%q
                for flag,g in enumerate((gamma,next(x for x in range(2,q) if x!=gamma))):
                    a,b=small_relation(g,q)
                    eps=(a-b,b,-a)
                    assert all(x%q for x in eps)
                    passed=[]
                    for A in (3,5):
                        slots=[]
                        V=[1]+[0]*(q-1)
                        shift=0
                        for (e,p,root,polys),sgn in zip(rows,eps):
                            Y,U=polys[A]
                            T=[0]*q
                            for v,y in enumerate(Y):
                                T[(v*sgn)%q]+=y
                            V=conv(V,T)
                            slots.append((p,root,sgn))
                            shift+=sgn*U
                        n=prod(p for p,_,_ in slots)
                        N=n**((A-1)//2)
                        check(V,n,A,slots,shift)
                        correction=(N-1)//q
                        ok=all((c-correction-int(v==0))%A==0 for v,c in enumerate(V))
                        assert ok==(shift%q==0)
                        passed.append(ok)
                        stats["products"]+=1
                    assert all(passed)==(flag==0)
                    stats["both"]+=int(all(passed))
                    stats["one"]+=int(sum(passed)==1)
                    stats["neither"]+=int(not any(passed))
    print("three-prime Jacobi",dict(stats))


def edges():
    # Pair incidence ends at each vertex, then follow paths and cycles.
    stats=Counter()
    pairs=list(combinations(range(5),2))
    for mult in (1,2,3):
        for enabled in product((0,1),repeat=len(pairs)):
            edge=[p for p,on in zip(pairs,enabled) if on]*mult
            stats["graphs"]+=1
            stats["edge_count"]+=len(edge)
            ends=defaultdict(list)
            for j,(u,v) in enumerate(edge):
                ends[u].append(j)
                ends[v].append(j)
            paired={}
            for v,L in ends.items():
                for m,n in zip(L[::2],L[1::2]):
                    paired[v,m]=n
                    paired[v,n]=m
            starts=[(v,j) for v,L in ends.items() for j in L if (v,j) not in paired]
            starts.extend((u,j) for j,(u,v) in enumerate(edge))
            owner={}
            for x,j in starts:
                while j is not None and j not in owner:
                    u,v=edge[j]
                    assert x in (u,v)
                    y=u+v-x
                    owner[j]=y
                    x,j=y,paired.get((y,j))
            assert len(owner)==len(edge)
            got=Counter(owner.values())
            assert all(got[x]>=len(L)//2 for x,L in ends.items())
    print("disjoint groups",dict(stats))


def collisions():
    # CRT lifts with a fixed low coordinate. Test repeated prime powers in r.
    q,B=11,4
    stats=Counter()
    for r in (1,7,49,91):
        D=r*q
        def lift(x):
            return (1+r*((x-1)*pow(r,-1,q)%q))%D
        e1=lift(2)
        leaders=[lift(k) for k in range(q) if k!=2]
        for mask in product((0,1),repeat=len(leaders)):
            active=[e for e,c in zip(leaders,mask) if c]
            n=len(active)
            if n*B<2*q:
                continue
            byres=defaultdict(list)
            for e,a in product(active,range(1,B+1)):
                byres[a*(e-e1)%q].append((e,a))
            reps=defaultdict(list)
            for x,L in byres.items():
                assert x
                for (e2,a),(e3,b) in permutations(L,2):
                    assert a!=b and e2!=e3
                    assert all(gcd(v,D)==1 for v in (a,b,b-a))
                    N0,h=divmod((b-a)*e1+a*e2-b*e3,D)
                    assert h==0 and abs(N0)<2*B
                    reps[a,b,N0].append((e2,e3))
            m=sum(map(len,reps.values()))
            assert 2*q*m>=(n*B)**2 and len(reps)<=4*B**3
            stats["leader_sets"]+=1
            stats["collisions"]+=m
            for (a,b,N0),L in reps.items():
                assert len(set(x for x,y in L))==len(set(y for x,y in L))==len(L)
                seen=set()
                for x,y in L:
                    if x in seen or y in seen:
                        continue
                    seen.update((x,y))
                assert 2*len(seen)>=len(L)
                stats["disjoint_pairs"]+=len(seen)//2
    print("lifted short relations",dict(stats))


def markers():
    # Scaled peeling. Each row has four columns, each with a distinct top point.
    # The fixed projections differ by row, including some repeated rows.
    stats=Counter()
    q=7
    points=((0,1,2,3),(0,1,2,4),(5,4,2,3),(0,1,2,3))
    def marker(j,cols,h):
        a,b,c=[points[j][v] for v in cols]
        if h in (a,b,c):
            return 0
        x,y,z=[pow(t-h,-1,q) for t in (a,b,c)]
        return (y-x)*pow(z-x,-1,q)%q
    allvals={(j,S):tuple(marker(j,S,h) for h in range(q))
             for j in range(4) for S in permutations(range(4),3)}
    # All initial tables with at least three of four positions present in
    # each row. Try two choices of the threshold.
    for init in product((7,11,13,14,15),repeat=4):
        for R in (2,3):
            tab=[{k for k in range(4) if x>>k&1} for x in init]
            steps=0
            first={}
            charged=defaultdict(set)
            while True:
                support=defaultdict(set)
                for j,T in enumerate(tab):
                    if len(T)<3:
                        continue
                    for cols in permutations(sorted(T),3):
                        for h,m in enumerate(allvals[j,cols]):
                            support[cols,h,m].add(j)
                remove={}
                for j,T in enumerate(tab):
                    for cols in permutations(sorted(T),3):
                        bad=[]
                        for h,m in enumerate(allvals[j,cols]):
                            key=(cols,h,m)
                            if len(support[key])<R:
                                bad.append(key)
                                first.setdefault(key,set(support[key]))
                        if len(bad)>q//2:
                            remove.setdefault((j,cols[0]),bad)
                if not remove:
                    break
                for (j,k),bad in remove.items():
                    for key in bad:
                        charged[key].add(j)
                        assert charged[key]<=first[key] and len(first[key])<R
                    tab[j].remove(k)
                steps+=1
                assert steps<=16
            count=sum(x.bit_count() for x in init)-sum(map(len,tab))
            assert 2*sum(map(len,charged.values()))>=q*count
            stats["instances"]+=1
            stats["multi_round"]+=int(steps>1)
            stats["removed"]+=count
            stats["empty"]+=int(not any(tab))
    print("marker averaging",dict(stats))


def projected_samples():
    # C=1,3, h=g=D and the same projected m-line. In the other direction
    # a low prime distinguishes the two complete lines.
    for q,r,d,h,split in ((73,16994417,11,(21,9),19),
                          (89,450307,1,(13,None),11)):
        D=q*r
        v=r//d
        m=q*d
        e=next(t for t in range(m) if t%q==h[0] and (d==1 or t%d==h[1]))
        extra=[]
        for C in (1,3):
            p=2*D*C+1
            assert all(p%j for j in range(2,isqrt(p)+1))
            assert fk.is_inert(p) and max(fk.factorize(D))==q
            assert fk.periods(p)==(D,D)
            for A in (9,25):
                assert pow(A,D,p)==1
                assert all(pow(A,D//s,p)!=1 for s in fk.factorize(D))
            parity=5 if q==73 else 15
            assert pow(parity,(p-1)//2,p)==p-1
            assert pow(25,e*v,p)==pow(9,v,p)
            root=pow(25,v*C,p)
            assert pow(root,e,p)==pow(3,(p-1)//m,p)
            assert root==pow(5,(p-1)//m,p)
            f=D//split
            extra.append(next(t for t in range(split) if pow(25,t*f,p)==pow(9,f,p)))
        assert extra[0]!=extra[1]
        print("equal projected pair",q,r,d,"e",e,"split",split,extra)


def concentration():
    # Worst charge by a single top class at each possible current size n.
    checks=Counter()
    for W in [F(j,2) for j in range(3,200)]+[F(10**5,37)]:
        amount=F(0)
        perband=Counter()
        for n in range(1,int(W)+1):
            if n>=W:
                continue
            b=int(W/n).bit_length()-1
            assert n*2**b<=W<n*2**(b+1)
            cost=3*W/(n*(1+b)**2)
            assert 1<cost<F(3*2**(b+1),(1+b)**2)
            amount+=cost
            perband[b]+=cost
            checks["values"]+=1
        assert amount<12*W
        assert all(x<=6*W/(1+b)**2 for b,x in perband.items())
        checks["scales"]+=1
    assert sum((F(2**b,(1+b)**2)*F(8,2**b) for b in range(1,201)),start=F(0))<8
    for b in range(201):
        assert F(2**b,(1+b)**2)>=F(4,9)
    print("concentration and pair charging",dict(checks))


def projected():
    stats=Counter()
    group=defaultdict(list)
    for p in fk.inert_primes(7,100000):
        D=lcm(*fk.periods(p))
        if D>2500:
            continue
        q,a=max(factors(D))
        if a>1:
            continue
        C=(p-1)//(2*D)
        for d in divisors(D//q):
            m=q*d
            if gcd(C,m)!=1:
                continue
            v=D//m
            stats["records"]+=1
            stats["shared_factor"]+=int(gcd(m,v)>1)
            ok={}
            for h in (0,1,2,None):
                G=(9*pow(25,-h,p))%p if h is not None else 25
                g=pow(G,v,p)
                assert pow(g,m,p)==1
                if any(pow(g,m//t,p)==1 for t,b in factors(m)):
                    continue
                b=pow(25 if h is not None else 9,v,p)
                e=next(e for e in range(m) if pow(g,e,p)==b)
                u,t=((1+h*e,e) if h is not None else (e,1))
                assert gcd(u,t,m)==1
                root=pow(g,C,p)
                assert pow(root,u,p)==pow(3,(p-1)//m,p)
                assert pow(root,t,p)==pow(5,(p-1)//m,p)
                assert pow(9,t*v,p)==pow(25,u*v,p)
                ok[h]=(u,t,e)
                stats["parameters"]+=1
            if ok:
                group[m].append((p,v,ok))
    for m,rows in group.items():
        for (p,v,x),(P,V,y) in combinations(rows,2):
            h=next(iter(x))
            u,t,e=x[h]
            same=pow(9,t*V,P)==pow(25,u*V,P)
            assert same==(h in y and e==y[h][2])
            if same:
                assert x==y
            stats["pairs"]+=1
            stats["equal"]+=int(same)
            stats["equal_varying_order"]+=int(same and V!=v)
    print("projected powers",dict(stats))


def actual_grid():
    q,s=43,7
    m=q*s
    rows=((110396126728125,2,(23,2)),(268382553457725,6,(195,174)))
    groups=[]
    stats=Counter()
    for D,low,exps in rows:
        assert D%m==0 and D//m%s==0
        row=[]
        for C,top,e in zip((1,3),(23,2),exps):
            p=2*D*C+1
            assert p%15==1 and p%4==3 and pow(3,(p-1)//2,p)==p-1
            # A separate order criterion verifies p is prime.
            f=factors(p-1)
            assert prod(t**b for t,b in f)==p-1 and max(t for t,b in f)==q
            for t,b in f:
                assert all(t%j for j in range(2,isqrt(t)+1))
                a=next(a for a in range(2,257) if pow(a,p-1,p)==1 and pow(a,(p-1)//t,p)!=1)
                assert a>1
                stats["prime_checks"]+=1
            assert fk.is_inert(p) and fk.top_prime(p)==q
            assert lcm(*fk.periods(p))==D
            assert all(pow(a,D,p)==1 for a in (9,25))
            assert all(any(pow(a,D//t,p)!=1 for a in (9,25)) for t,b in factors(D))
            v=D//m
            assert e%m==e and e%q==top and e%s==low
            assert pow(25,e*v,p)==pow(9,v,p)
            assert all(pow(25,D//t,p)!=1 for t in (q,s))
            root=pow(25,v*C,p)
            assert root==pow(5,(p-1)//m,p) and pow(root,e,p)==pow(3,(p-1)//m,p)
            row.append((p,v,C,e))
        groups.append(row)
    assert rows[0][2][0]-rows[0][2][1]==rows[1][2][0]-rows[1][2][1]==21
    assert rows[0][2][0]-rows[0][2][1]==3*s
    for h in list(range(16))+[None]:
        array=[]
        if h is not None and any(gcd(e-h,m)>1 for row in groups for p,v,C,e in row):
            continue
        for row in groups:
            values=[]
            for p,v,C,e in row:
                G=9*pow(25,-h,p)%p if h is not None else 25
                t=pow(e-h,-1,m) if h is not None else e
                assert pow(G,t*v,p)==pow(25 if h is not None else 9,v,p)
                values.append(t)
            array.append(values)
        det=array[0][0]-array[0][1]-array[1][0]+array[1][1]
        assert det in (-m,0,m)
        stats["readable"]+=1
        stats["integer_zero"]+=int(det==0)
    print("actual two-by-two",dict(stats),[[x[0] for x in row] for row in groups])


def jacobi4():
    # These are four actual positions with the same m-projection in each
    # column, not a claim of equal full orders within a row.
    cases=((7,(127,967,3067,2647)),(11,(67,727,2707,4027)),
           (13,(1951,2731,7411,5851)))
    stats=Counter()
    for m,ps in cases:
        assert len({p%15 for p in ps})==1
        for A in (3,5):
            cols=[]
            for p in ps:
                assert fk.is_inert(p) and (p-1)%m==0
                root=pow(25,(p-1)//(2*m),p)
                assert pow(root,m,p)==1 and root!=1
                Y,t=jacobi(p,m,root,A)
                cols.append((p,root,Y,t))
            assert cols[0][3]==cols[2][3] and cols[1][3]==cols[3][3]
            assert (cols[0][3]!=cols[1][3])==(A==3)
            if A==3:
                k=int(cols[0][3]>cols[1][3])
                b=abs(cols[0][3]-cols[1][3])
            for r in (0,2):
                p,w,L,u=cols[r+k]
                t,W,R,v=cols[r+1-k]
                V=conv(L,R[:1]+R[:0:-1])
                check(V,p*t,A,[(p,w,1),(t,W,-1)],u-v)
                shift=(A*b%m) if A==3 else 0
                assert (A*(v-u)-shift)%m==0
                c=((p*t)**((A-1)//2)-1)//m
                assert all((x-int(j==shift)-c)%A==0 for j,x in enumerate(V))
                stats["pair_shifts"]+=1
            for eps in ((1,-1,-1,1),(1,-1,1,-1)):
                slots=[]
                V=[1]+[0]*(m-1)
                shift=0
                for (p,root,Y,t),sgn in zip(cols,eps):
                    V=conv(V,Y if sgn==1 else Y[:1]+Y[:0:-1])
                    slots.append((p,root,sgn))
                    shift+=sgn*t
                check(V,prod(ps),A,slots,shift)
                assert (shift%m==0)==(eps[2]==-1 or A==5)
                correction=(prod(ps)**((A-1)//2)-1)//m
                ok=all((x-correction-int(j==0))%A==0 for j,x in enumerate(V))
                assert ok==(shift%m==0)
                stats["pass" if ok else "fail"]+=1
    print("four-prime Jacobi",dict(stats))


def grids():
    candidates=[{k for k in range(4) if mask>>k&1}
                for mask in range(16) if mask.bit_count()>=2]
    stats=Counter()
    for block in product(candidates,repeat=4):
        deg=Counter(k for row in block for k in row)
        counts=[len(X&Y) for X,Y in combinations(block,2)]
        assert sum(counts)==sum(t*(t-1)//2 for t in deg.values())
        assert max(counts)*len(counts)>=sum(counts)
        stats["tables"]+=1
        stats["common_at_least_two"]+=int(max(counts)>=2)
    q,s=11,7
    m=q*s
    A=[x for x in range(0,m,q)]
    B=[x for x in range(0,m,s)]
    for X,Y in product(combinations(A,3),combinations(B,3)):
        a=X[1]
        if Y[1]<m-a:
            rows,cols=X[:2],Y[:2]
        else:
            rows,cols=X[1:],Y[1:]
        mat=[[(x+y)%m for y in Y] for x in X]
        for (i,j),(k,l) in product(combinations(range(3),2),repeat=2):
            delta=mat[i][k]-mat[i][l]-mat[j][k]+mat[j][l]
            assert delta in (-m,0,m)
            stats["uncut_rectangles"]+=1
            stats["nonzero_carry"]+=int(delta!=0)
        vals=[(x+y)%m for x in rows for y in cols]
        assert vals[0]-vals[1]-vals[2]+vals[3]==0
        stats["median_cuts"]+=1
    print("common directions and CRT carries",dict(stats))


def equal_offsets():
    q,s=127,19
    stats=Counter()
    for step in range(3,12):
        positions=[n for n in range(2*q//3) if n%step]
        for T in range(3,8):
            L=len(positions)
            J=L//T
            groups=defaultdict(list)
            for j in range(J):
                B=positions[j*T:(j+1)*T]
                if J*(B[-1]-B[0])<=2*q:
                    h=tuple(x-B[0] for x in B)
                    groups[h].append(B)
            assert 2*sum(map(len,groups.values()))>=J
            h=max(groups,key=lambda key:len(groups[key]))
            assert L*h[-1]<=4*T*q
            assert len(groups[h])>=F(q)/(4*T*F(q,L))**T
            stats["offset_sets"]+=1
            for row in range(6):
                for B in groups[h]:
                    es=[q*row+s*b for b in B]
                    assert all(0<=x<q*s for x in es)
                    assert all(es[j]-es[0]==s*h[j] for j in range(T))
                    for j in range(2,T):
                        assert (h[j]-h[1])*es[0]-h[j]*es[1]+h[1]*es[j]==0
                        stats["triple_integers"]+=1
    print("shared offsets",dict(stats))


if __name__=="__main__":
    constants()
    tuplesieve()
    true_orders()
    projective()
    jacobi3()
    edges()
    collisions()
    markers()
    concentration()
    projected()
    projected_samples()
    actual_grid()
    jacobi4()
    grids()
    equal_offsets()
