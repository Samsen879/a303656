"""TMPDIR="$PWD/.work" python3 -I -B -S code/commonfix.py | cmp - code/receipts/commonfix.txt"""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

base = Path(__file__).parent
cp = run_path(str(base / "commonpair.py"))
Label, fk, I = cp["Label"], cp["fk"], cp["I"]
factors, divisors, exp_bounds = cp["factors"], cp["divisors"], cp["exp_bounds"]
xi = lru_cache(maxsize=8192)(cp["line"])
pr = run_path(str(base / "pairray.py"))
conv, jacobi, check = pr["conv"], pr["jacobi"], pr["check"]


def constants():
    assert exp_bounds(".69")[1] < 2 < exp_bounds(".694")[0]
    assert exp_bounds(1)[0] > F("2.7") and exp_bounds(1)[1] < F("2.72")
    H = 5600
    assert F(".69")*8191 > H and F("2.7")**9 > H+1
    assert 2*(11*F(".70")+10+3) <= 50 and 39*F(".70") <= 50
    assert F(".015")*1024**2 > 2*5
    assert 2*F("2.72")*F("1.19") < 7 and F("1.19")**4 > 2
    assert 2**H * F(".000000001") > H
    assert (1+H) + 2 < F(".0001") * 2**H
    assert 2+H+1 < F(".0002")*2**H
    assert 2*2*64*F(1)/F(".74") < 2**10
    assert 2*32*8*2*64 < 2**17
    assert F(".1499")**3 > F(1,2)**20
    assert F(".1499")*F("2.7")**2 > 1
    assert 5*1499 < 7498 and 6*1249 < 7498 and 2*1499>2500
    assert 220+5*9 < F(".10")*H
    assert 20+H+1 < 2**int(F(".05")*(H-2))
    assert 2*(H**3) > (H+2)**3
    assert 5*F(4,3)*16**3*2**182*2*2*8*16 < 2**208
    for a,b,c in ((10,6,".106"),(17,4,".15"),(208,6,".15")):
        assert (500+a)*F(".70")+b*9 < F(c)*H
        assert F(b,H)<F(c)
    assert 5*4*32*8*16 < 2**19
    assert 519+3*9 < F(".1249")*2**H
    assert 2*16*F(1,2**500)<F(1,2**494)
    assert F(1,2**110)*80<F(1,2**103)
    assert 110+156+2==268
    assert F(4,3)**2 < 4 and F(".74")*3>2 and F(".74")*4>2+F(1,1000)
    assert F(".714")+F("1.792")+F(".02")==F("2.526")
    assert 110+5+4+3==122 and 122+182==304
    assert 305*F(".70")+6*9<F(".15")*(H-2)
    assert 6*F(1,H)<F(".15")
    assert F(".01")*F(".1499")*2**H > 400+12*9
    assert 117+3*9 < F(".10")*H and F(".10") > F(3,H+2)
    assert 4*F("2.72")**2<32
    assert F("2.72")**2<8 and 3*F("2.72")**4 < 6**3
    assert 115+3==118 and 115+2==117
    assert 1+F(8,2**316)*2**312 <= 2
    assert F(1,2**400)+F(8,2**316)<=F(1,2**312)
    assert (F(1,2**312)+F(1,2**320))*2**122<=F(1,2**189)
    assert F(1,2**182)-F(1,2**189)>F(5,2**185)
    assert 16*5**4*2**118 < 2**132
    assert 96+2**132+2**122 < 2**133
    assert 4*288+2<2**11
    assert 2**132+2**122 < 2**400
    assert F(1,2**185)-F(2**11,2**400)>F(1,2**186)
    assert 186+4==190 and 186+133==319 and 186+11==197
    exps=(64,64,75,63,70,70,100,100,200,247,247)+(72,499)*4+(103,103,72,72,72)
    assert sum(F(1,2**j) for j in exps) < F(1,2**60)
    print("constants and budget (5139),(5154), section 8 OK")


@lru_cache(maxsize=16384)
def u_pair(p,m):
    s, = [s for s,_ in factors(m)]
    assert (p-1)%m==0
    w=next(t for a in range(2,p) if pow(t:=pow(a,(p-1)//m,p),m//s,p)!=1)
    logs={pow(w,i,p):i for i in range(m)}
    return w,tuple(logs[pow(A,(p-1)//m,p)] for A in (3,5))


def reduced(P,s,se):
    b=dict(factors(P.C)).get(s,0)
    m=se*s**b
    w,raw=u_pair(P.p,m)
    x,y=raw
    assert gcd(x,y,m)==s**b
    return m,w,(x//s**b, -y//s**b)


def proportional(x,y,m):
    return {z for z in range(m) if gcd(z,m)==1 and
            all((a-z*b)%m==0 for a,b in zip(x,y))}


def alignment(labels):
    counts=Counter()
    anchors={}

    def anchor(s,m,i,p,t):
        key=(s,m,i)
        if key not in anchors:
            a=[]
            for z in fk.inert_primes(7,200000):
                if (z-1)%m==0:
                    w,u=u_pair(z,m)
                    if u[i]%s:
                        a.append((z,w,u[i]))
                        if len(a)==3:
                            break
            assert len(a)==3
            anchors[key]=a
        return next(row for row in anchors[key] if row[0] not in (p,t))

    for s,se in ((3,3),(3,9),(5,5),(5,25),(7,7),(11,11)):
        rows=[]
        for P in labels:
            if P.D%se or se*s**dict(factors(P.C)).get(s,0)>125:
                continue
            m,w,x=reduced(P,s,se)
            assert all((i*x[0]+l*x[1])%se==0 for i,l in xi(P,se))
            rows.append((P,m,w,x))
        for (P,m,w,x),(T,n,z,y) in combinations(rows,2):
            counts["pairs"]+=1
            h=proportional(x,y,se)
            assert len(h)==int(xi(P,se)==xi(T,se))
            counts["equal"]+=len(h)
            if not h and all(gcd(a,se)==gcd(b,se) for a,b in zip(x,y)):
                counts["axis_only"]+=1
            if m==n:
                rawP=u_pair(P.p,m)[1]
                rawT=u_pair(T.p,n)[1]
                lifted=proportional(rawP,rawT,m)
                assert {k%se for k in lifted}==h and len(lifted)==len(h)*(m//se)
                counts["lifted"]+=int(m>se)
                continue
            counts["unequal"]+=1
            X=[]; Y=[]
            for i,A in enumerate((3,5)):
                R=max(m,n)
                a,b,e=anchor(s,R,i,P.p,T.p)
                for B,d,w0,ans in ((P,m,w,X),(T,n,z,Y)):
                    v=pow(b,R//d,a)
                    assert pow(v,e,a)==pow(A,(a-1)//d,a)
                    raw=u_pair(B.p,d)[1][i]
                    hs=[k for k in range(d) if (raw-k*e)%d==0]
                    assert len(hs)==1 and hs[0]%(d//se)==0
                    assert pow(w0,e*hs[0],B.p)==pow(A,(B.p-1)//d,B.p)
                    ans.append((1-2*i)*(hs[0]//(d//se)))
                    counts["nonunit"]+=int(hs[0]%s==0)
                    counts["zero"]+=int(hs[0]==0)
            assert proportional(X,Y,se)==h
    assert min(counts.values())>0
    print("(5104)-(5107) true positions",dict(sorted(counts.items())))


def joint_integer_tests(labels):
    # Compute both tests with the very same h, including the ramified axis.
    for s,k in ((3,1),(5,1),(3,2)):
        m=s**k
        c=8-s
        d=m-m//s
        mod=m*s

        def red(V):
            z=list(V[:d])
            for i,v in enumerate(V[d:]):
                for j in range(s-1):
                    z[i+j*(m//s)]-=v
            return tuple(v%mod for v in z)

        def mul(X,Y):
            return red(conv(list(X)+[0]*(m-d),list(Y)+[0]*(m-d)))

        def power(X,n):
            Y=(1,)+(0,)*(d-1)
            for _ in range(n):
                Y=mul(Y,X)
            return Y

        def rotate(V,h):
            z=[0]*m
            for i,v in enumerate(V):
                z[h*i%m]+=v
            return z

        images={power(Z,m) for Z in product(range(s),repeat=d)}
        rows=[]
        for P in labels:
            if P.D%m or P.C%s==0:
                continue
            p=P.p
            w,u=u_pair(p,m)
            Y,t=jacobi(p,m,w,c)
            assert t==u[int(c==5)]
            rows.append((P,w,u,Y,t))
            if len(rows)>=10:
                break
        assert len(rows)==10
        cnt=Counter()
        for (P,w,u,Y,a),(T,z,v,Z,b) in combinations(rows,2):
            both=[]
            for h in range(m):
                V=conv(Y,rotate(Z,-h))
                check(V,P.p*T.p,c,[(P.p,w,1),(T.p,z,-h)],(a-h*b)%m)
                N=(1,)+(0,)*(d-1)
                for j in range(d):
                    N=mul(power(N,c),red(rotate(V,pow(c,j,m))))
                ram=N in images
                assert ram==((u[int(s==5)]-h*v[int(s==5)])%m==0)
                cnt["trials"]+=1
                if gcd(h,m)==1 and ram and (a-h*b)%m==0:
                    both.append(h)
                    cnt["joint"]+=1
            assert len(both)==int(xi(P,m)==xi(T,m))
        print("joint integral tests including (2877) m",m,dict(cnt))


@lru_cache(maxsize=64)
def primitive_lines(d):
    lines=set()
    for i,j in product(range(d),repeat=2):
        if gcd(i,j,d)==1:
            lines.add(frozenset((i*b%d,j*b%d) for b in range(d)))
    return tuple(lines)


def N(d,z):
    ans=1
    for s,e in factors(d):
        g=gcd(*z,s**e)
        ans*=g+int(g==s**e)*s**(e-1)
    return ans


def passage():
    checks=means=0
    for d in (1,3,5,7,9,11,15,21,25,27,35,45,49,63,75):
        actual=Counter(z for line in primitive_lines(d) for z in line)
        for z in product(range(d),repeat=2):
            assert N(d,z)==actual[z]
            checks+=1
        # Every line in the common modulus, with arbitrary unseen higher powers.
        for u in divisors(d):
            for v in primitive_lines(u):
                n=sum(n for (x,y),n in actual.items() if (x%u,y%u) in v)
                assert n*u<=d*d*len(divisors(d))
                means+=1
    for s in (3,5,7,31,37,101):
        for e in range(1,8):
            for b in range(0,10):
                val=F(1)
                for i in range(1,e+1):
                    coeff=(s-1)*s**(i-1)+int(i==e)*s**(e-1)
                    val+=F(coeff,s**(2*i-min(b,i)))*(I(s) if b==0 else 1)
                assert val<=1+e-F(e-1,s)
    print("(5111) grid points",checks,"(5112) conditional Haar means",means,"local factors",6*7*10)


def subset_indices(g):
    return [i for i in range(g.bit_length()) if g>>i&1]


def panel(rows):
    n=len(rows)
    q=rows[0].q
    Q=rows[0].Q
    L=lcm(*(P.r for P in rows))
    top=[xi(P,Q) for P in rows]
    low=[xi(P,P.r) for P in rows]
    assert all(P.Q==Q for P in rows) and n<=12 and L<=200
    states=Counter()
    groups=defaultdict(int)
    lists=defaultdict(lambda:defaultdict(set))
    for i,P in enumerate(rows):
        for d in divisors(P.r):
            groups[d,xi(P,d)]|=1<<i
        d=next((t for t in sorted(divisors(P.r)) if t>1 and (i%2==0 or len(factors(t))>=2)),P.r)
        lists[d][xi(P,d)].add(top[i])
    caps={d:max(map(len,X.values())) for d,X in lists.items()}
    T=sum(len(divisors(d))*k for d,k in caps.items())
    sig={}
    energy=0
    for x,y in product(range(L),repeat=2):
        g=t=0
        for i,P in enumerate(rows):
            if (x%P.r,y%P.r) in low[i]:
                g|=1<<i
                if gcd(x,y,P.r)==1:
                    t|=1<<i
        states[g,t]+=1
        if g not in sig:
            sig[g]=len(set().union(*(top[i] for i in subset_indices(g))))
        assert sig[g]<=Q*sum(k*N(d,(x,y)) for d,k in caps.items())
        assert sig[g]<=Q*len(subset_indices(g))
        energy+=sig[g]**2
    assert F(energy,L*L*Q**4)<=F(T,Q)*sum(F(1,P.D) for P in rows)
    if q!=Q:
        return Counter({"prime_power_panels":1,"states":L*L})
    totals=Counter({"prime_panels":1,"states":L*L})
    compatible=[0]*n
    for i,P in enumerate(rows):
        for b,T0 in enumerate(rows):
            r=gcd(P.r,T0.r)
            if xi(P,r)==xi(T0,r):
                if top[i]!=top[b]:
                    compatible[i]|=1<<b
                if i<b and r>1:
                    totals["proper_match"]+=1
            elif i<b:
                totals["conflict"]+=1
    for d,ray in groups:
        key=groups[d,ray]
        ids=subset_indices(key)
        scores=Counter()
        # All coherent full families, not merely those grouped by d.
        for gs in range(1,1<<len(ids)):
            ix=[ids[i] for i in subset_indices(gs)]
            if any((compatible[i]>>b)&1==0 for i,b in combinations(ix,2)):
                continue
            mask=sum(1<<i for i in ix)
            assert any(t&mask==mask for _,t in states)
            totals["compatible"]+=1
            for i in ix:
                scores[i]=max(scores[i],len(ix))
        byrow=defaultdict(lambda:defaultdict(set))
        for i in ids:
            byrow[rows[i].D][low[i]].add(top[i])
        B=sum(max(map(len,X.values())) for X in byrow.values())
        S=sum(I(D//q)*F(1,D*q)*sum(len(set().union(*X)) for X in E.values()) for D,E in byrow.items())
        assert S<=sum(I(rows[i].r)/rows[i].D for i in ids)
        for i in ids:
            counts=[len({top[b] for b in subset_indices(t&key)}) for _,t in states if (t>>i)&1]
            assert scores[i]==max(counts)<=B
            totals["focal"]+=1
            totals["multiple"]+=int(scores[i]>1)
        # Different orders. A failed row may be paid by another rule.
        for order in (ids,ids[::-1]):
            for cap in (1,2,3):
                active=key
                assigned=0
                for i in order:
                    cl=max(len({top[b] for b in subset_indices(t&active)}) for _,t in states if t>>i&1)
                    if cl<=cap:
                        assigned|=1<<i
                    active^=1<<i
                assert assigned
                mass=0
                for (_,t),frequency in states.items():
                    rays={top[i] for i in subset_indices(t&assigned)}
                    assert len(rays)<=cap
                    mass+=len(set().union(*rays))*frequency
                assert mass*d<=cap*L*L*q
                totals["suffix"]+=1
    return totals


def panels(labels):
    C=Counter()
    done=set()
    for q in (5,7,11,13,17,19,23,29,31,41,43,47,53,59,73,89):
        for a in (1,2,3):
            for L in (15,21,35,45,63,75,105,135,165,175,195):
                rows=[P for P in labels if P.Q==q**a and L%P.r==0]
                key=tuple(P.p for P in rows)
                if key in done or len(rows)<2:
                    continue
                done.add(key)
                C+=panel(rows)
    print("(5109),(5122)-(5126),(5132) selected true panels",dict(sorted(C.items())))
    assert C["conflict"]>0 and C["multiple"]>0 and C["prime_power_panels"]>0


def same_row():
    p,t=(Label(z) for z in (68896759,127951123))
    q=p.q
    assert q==1640399 and p.h==p.g==t.h==t.g==3*q
    assert p.C==7 and t.C==13 and p.r==t.r==3 and t.q==q
    # Compare low exponents on a small modulus, then find a separating vector.
    x=reduced(p,3,3)[2]
    y=reduced(t,3,3)[2]
    h=proportional(x,y,3)
    assert len(h)==1
    limit=isqrt(q)
    cols={pow(25,3*v,p.p):v for v in range(-limit,limit+1)}
    good=[(i,cols[pt]) for i in range(1,limit+1) if (pt:=pow(9,3*i,p.p)) in cols]
    diff=next((i,v) for i,v in good if pow(9,3*i,t.p)!=pow(25,3*v,t.p))
    assert pow(9,diff[0]*3,p.p)==pow(25,diff[1]*3,p.p)
    assert all(fk.is_prime(P.p) and pow(3,(P.p-1)//2,P.p)==P.p-1 for P in (p,t))
    print("(4858) low unit",min(h),"top separating vector",diff,"same row distinct top",2)


def projective_weights(labels):
    # All thresholds and masses here are scaled rational test inputs.
    # The actual numerical GRH constants enter only in constants().
    groups=defaultdict(list)
    arith=Counter()
    budget=Counter()
    costs={}
    for P in labels:
        q=P.q
        for b in range(1,P.a+1):
            for d in divisors(P.r):
                n=q**b*d
                zeta=xi(P,n)
                groups[n,zeta].append(P)
                alpha=F(int(b==1)+int(b==P.a)+F(1,2**(P.a-b)),4*len(divisors(P.r)))
                budget[P]+=alpha
                costs[n]=P.kappa*I(d)
                assert F(1,q**(P.a-b)*(P.r//d))==F(n,P.D)
                # A true integer direction, then one with a common factor.
                i,j=next((x,y) for x,y in zeta if gcd(x,y,n)==1)
                for c in (1,3,5,7,9):
                    e=gcd(c*i,c*j,n)
                    if e%q**b==0:
                        continue
                    arith["directions"]+=1
                    arith["nonprimitive"]+=int(e!=1)
                    assert gcd(c*i//e,c*j//e,n//e)==1
                    assert (c*i//e%(n//e),c*j//e%(n//e)) in xi(P,n//e)
                    assert pow(9,c*i*(P.D//n),P.p)==pow(25,c*j*(P.D//n),P.p)
                assert all((x%d,y%d) in xi(P,d) and (x%(q**b),y%(q**b)) in xi(P,q**b) for x,y in zeta)
    assert max(budget.values())<=1
    arith["classes"]=len(groups)
    arith["mixed_D"]=sum(len({P.D for P in rows})>1 for rows in groups.values())
    arith["mixed_a"]=sum(len({P.a for P in rows})>1 for rows in groups.values())
    assert arith["mixed_D"]>0 and arith["mixed_a"]>0
    print("(5141),(5144),(5155) true projections",dict(sorted(arith.items())))
    B={P:F(1+(P.p%23),8) for P in labels}
    for threshold in (F(1,4),F(1,2),F(1),F(2),F(4)):
        U=set(labels)
        fees=F(0)
        for n,zeta in sorted(groups,key=lambda pair:pair[0]):
            current=[P for P in groups[n,zeta] if P in U]
            mass=sum(B[P]/P.D for P in current)
            if n*mass>threshold*costs[n]:
                fees+=costs[n]/n
                U.difference_update(current)
        assert threshold*fees<=sum(B[P]/P.D for P in labels if P not in U)
        for (n,zeta),rows in groups.items():
            assert n*sum(B[P]/P.D for P in rows if P in U)<=threshold*costs[n]
        allocated={}
        taken=defaultdict(set)
        bylow=defaultdict(list)
        for P in reversed(labels):
            if P not in U:
                continue
            key=P.D,xi(P,P.r)
            line=xi(P,P.Q)
            allocated[P]=F(len(line-taken[key]),P.Q)
            taken[key].update(line)
            for d in divisors(P.r):
                bylow[P.q,P.a,d,xi(P,d)].append(P)
        assert all(0<=x<=1 for x in allocated.values())
        nchecks=0
        for (q,a,d,eta),rows in bylow.items():
            R=max(I(P.r)/B[P] for P in rows)
            for b in range(1,a+1):
                scores=Counter()
                bound=threshold*rows[0].kappa*I(d)*q**(a-b)*R
                for P in rows:
                    scores[xi(P,q**b)]+=allocated[P]*I(P.r)/(P.r//d)
                total=sum(scores.values())
                assert max(scores.values())<=bound
                assert sum(v*v for v in scores.values())<=total*bound
                nchecks+=1
        print("projection threshold",threshold,"deleted",len(labels)-len(U),"remaining",len(U),"top sums",nchecks)


def floor_cuberoot(n):
    lo,hi=0,1
    while hi**3<=n:
        hi*=2
    while hi>lo+1:
        m=(lo+hi)//2
        if m**3<=n:
            lo=m
        else:
            hi=m
    return lo


def matching():
    # A true four-position example. Only the identity and coprimality
    # tests are scaled, not any of the large-prime thresholds.
    ps=(7794019,16147591,14742799,97453687)
    rows=[Label(p) for p in ps]
    q,d=179,3
    complements=(41*59,31*97,37*53,73*113)
    slopes=(87,113,93,160)
    vectors=[(i,j) for i,j in product(range(-10,11),repeat=2)
             if (i-j)%d==0 and (i or j)]
    assert len(vectors)==146
    assert 8*100+d>=len({(i*pow(j,-1,q)%q if j else None) for i,j in vectors})*d
    for P,C,v,slope in zip(rows,(3,5,7,11),complements,slopes):
        p=P.p
        assert fk.is_prime(p) and fk.is_prime(C)
        assert P.h==P.g==P.D==q*d*v and P.C==C and P.Q==q
        assert P.r==d*v and pow(3,(p-1)//2,p)==p-1
        assert (1,1) in xi(P,d) and (1,slope) in xi(P,q)
        for i,j in vectors:
            a=pow(9,i,p)*pow(25,-j,p)%p
            x=pow(a,v,p)
            assert pow(x,q,p)==1 and x!=1
            assert sum(pow(x,k,p) for k in range(q))%p==0
    for P,T in combinations(rows,2):
        assert gcd(P.D,T.D)==q*d and gcd(P.r//d,T.r//d)==1
        assert P.C!=T.C and xi(P,d)==xi(T,d) and xi(P,q)!=xi(T,q)
    print("(5158) true positions",ps,"top slopes",slopes,"order tests",len(vectors)*len(rows))
    # At small integer D use the maximal 6*D^(1/3) positions and I <= 16.
    # Evaluate the resulting worst-case mass per shared prime exactly.
    shapes=terms=secondary=0
    columns=Counter()
    for q in fk.primes_upto(61):
        if q<5:
            continue
        primes=[s for s in fk.primes_upto(q-1) if s>2 and s*s>q]
        for length in (3,4):
            for low in combinations_with_replacement(primes,length):
                r=prod(low)
                D=q*r
                if D<=q**3 or low[0]**6<=D:
                    continue
                shapes+=1
                for d in divisors(r):
                    v=r//d
                    if v==1 or 1<d<=q:
                        continue
                    u=sum(b for _,b in factors(v))
                    weight=F(16*floor_cuberoot(6**3*D),v)
                    if u>=2:
                        assert v*v>q*d and weight<96
                        secondary+=1
                    for s,_ in factors(v):
                        assert s*s>q and v//s<=q**(u-1) and (v//s)*q*d<s**5
                        columns[q,d,u,s]+=weight
                    terms+=1
    for (q,d,u,s),z in columns.items():
        assert z<=288*s and z**3*s*s<=288**3*q**u*d
        assert z**5<=288**5*q**u*d
    print("(5168) rough orders",shapes,"proper terms",terms,"u>=2",secondary,"prime columns",len(columns))


if __name__=="__main__":
    constants()
    labels=[Label(p) for p in fk.inert_primes(7,2**15-1) if lcm(*fk.periods(p))<=2000]
    print("true labels",len(labels),"p<2^15 D<=2000")
    alignment(labels)
    joint_integer_tests(labels)
    passage()
    panels(labels)
    same_row()
    projective_weights(labels)
    matching()
    print("PASS")
