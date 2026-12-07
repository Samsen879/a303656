#!/usr/bin/env python3
"""Independent bounded D-CORR referee controls. Python >=3.10. The two literal phase audits also use NumPy.
Usage: python W4-R03-S3-verify.py /path/to/fibrekit.py [mode ...]
All checks are bounded. Modes: quick, bounded, budget, grouped, orders, prefix,
bridge, large, sector, other00, sector11, rot00, rot11a, rot11b, literal-right,
literal-left. With no modes specified, run quick. Run Python with assertions enabled.
No mode loops over the full natural pool of 26,696,714 prime pairs.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm, isqrt, prod
import runpy
import time

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("fibrekit")
parser.add_argument("modes", nargs="*")
args = parser.parse_args()
kit = runpy.run_path(args.fibrekit)
classes = list(product(range(2), repeat=2))


def factors(n):
    fs = {}
    i = 2
    while i*i <= n:
        while n % i == 0:
            fs[i] = fs.get(i, 0)+1
            n //= i
        i += 1
    if n > 1:
        fs[n] = 1
    return fs


@lru_cache(None)
def dims(p):
    def order(base):
        n = (p-1)//2
        for r in factors(n):
            while n % r == 0 and pow(base, n//r, p) == 1:
                n //= r
        assert pow(base, n, p) == 1
        return n
    assert p > 3 and p % 4 == 3 and all(p % i for i in range(2,isqrt(p)+1))
    hg = order(9), order(25)
    assert hg == kit["periods"](p)
    return hg


def fresh(n,r):
    s = 1
    while n % (s*r) == 0:
        s *= r
    return s


def sizes(p,r):
    h,g = dims(p)
    s,t = fresh(h,r), fresh(g,r)
    return h//s,g//t,s,t


def xy(A,B):
    return product(range(A),range(B))


def native(p,c,z):
    h,g = dims(p)
    # Independently match residues. Check every point against the frozen code.
    inv = {(z-5**c[1]*pow(25,b,p))%p:b for b in range(g)}
    pts = [(a,inv[x]) for a in range(h) if (x:=3**c[0]*pow(9,a,p)%p) in inv]
    assert pts == kit["fibre"](p,c,z)
    return pts


def kweight(alpha, delta, bad):
    if alpha <= delta:
        return F(0) if bad else 1/(1-alpha)
    if bad:
        return (alpha-delta)/(alpha*(1-delta))
    return 1/(1-delta)


def oldlaw(old,c,schedule):
    axes = [dims(p) for p in old]
    A = lcm(*(a for a,b in axes))
    B = lcm(*(b for a,b in axes))
    D = {(0,0):F(1)}
    a0=b0=1
    events = {p:set(native(p,c,z)) for p,z in old.items()}
    for r in sorted(factors(A*B)):
        a1,b1 = a0*fresh(A,r),b0*fresh(B,r)
        active = [p for p in old if max(factors(prod(dims(p))))==r]
        bad = {(a,b) for a,b in xy(a1,b1) if any(
            (a%dims(p)[0],b%dims(p)[1]) in events[p] for p in active)}
        n = a1*b1//(a0*b0)
        hits = Counter((a%a0,b%b0) for a,b in bad)
        delta = schedule.get(r,F(1,4))
        weights = {(hits[x],v):kweight(F(hits[x],n),delta,v)
                   for x in D for v in (False,True)
                   if not (hits[x] == n and not v)}
        D = {(a,b):D[a%a0,b%b0]*weights[hits[a%a0,b%b0],(a,b) in bad]
             for a,b in xy(a1,b1)}
        assert sum(D.values()) == a1*b1
        a0,b0=a1,b1
    return A,B,D


def capped(values,kappa,ascending=False):
    n = len(values)
    values = sorted(values, reverse=not ascending)
    b = int(F(n)/kappa)
    rem = 1-b*kappa/n
    return kappa*sum(values[:b])/n + (rem*values[b] if rem else 0)


def chronological(table,A,B,cap):
    for r in sorted(factors(A*B),reverse=True):
        a,b = A//fresh(A,r),B//fresh(B,r)
        rows=defaultdict(list)
        for (x,y),v in table.items():
            rows[x%a,y%b].append(v)
        table = {key:capped(values,cap.get(r,F(1))) for key,values in rows.items()}
        A,B=a,b
    return table[0,0]


def actual(old,c,targets,r,sched,check=None):
    p,q = targets
    u,v = sizes(p,r),sizes(q,r)
    A,B = lcm(u[0],v[0]),lcm(u[1],v[1])
    oa,ob,D = oldlaw(old,c,sched)
    da,db = gcd(oa,A),gcd(ob,B)
    marginal = Counter()
    for (x,y),w in D.items():
        marginal[x%da,y%db] += w*F(da*db,oa*ob)
    fs=[]
    oms=[]
    pcs=[]
    ga,gb = gcd(u[0],v[0]),gcd(u[1],v[1])
    for i,(m,n,s,t) in zip((p,q),(u,v)):
        pts=native(i,c,targets[i])
        fs.append(Counter((x%m,y%n) for x,y in pts))
        pcs.append(Counter((x%ga,y%gb) for x,y in pts))
        oms.append(F(len(pts),m*n*s*t))
    S=Counter()
    shared=defaultdict(Counter)
    tab={}
    for a,b in xy(A,B):
        f=fs[0][a%u[0],b%u[1]]
        g=fs[1][a%v[0],b%v[1]]
        w=marginal[a%da,b%db]
        S["p"]+=w*f
        S["q"]+=w*g
        S["pq"]+=w*f*g
        S["H"]+=f*g
        sh=shared[a%ga,b%gb]
        sh["P"]+=w
        sh["p"]+=w*f
        sh["q"]+=w*g
        if A*B <= 10000:
            tab[a,b]=f*g
    fp,fq=u[2]*u[3],v[2]*v[3]
    mp=S["p"]/(A*B*fp)
    mq=S["q"]/(A*B*fq)
    joint=S["pq"]/(A*B*fp*fq)
    haar=F(S["H"],A*B*fp*fq)
    massprod=oms[0]*oms[1]
    cp=sum(sh["p"]*sh["q"]/sh["P"] for sh in shared.values() if sh["P"])/(A*B*fp*fq)
    assert haar == F(ga*gb*sum(v*pcs[1][x] for x,v in pcs[0].items()),prod(dims(p))*prod(dims(q)))
    caps={max(factors(prod(dims(i)))):1/(1-sched.get(max(factors(prod(dims(i)))),F(1,4))) for i in old}
    if tab:
        envelope=chronological(tab,A,B,caps)/(fp*fq)
        I=prod(caps.get(j,1) for j in factors(A*B))
        var=F(sum(w*w for w in tab.values()),A*B*(fp*fq)**2)-haar**2
        assert joint <= envelope <= min(I*haar,F(1,max(u[2:])*max(v[2:])))
        assert (envelope-haar)**2 <= (I-1)*var
    else:
        envelope=None
    if check is not None:
        assert joint==check,(joint,check)
    print("panel",old,c,targets,"H, P, marginals, cond product, envelope:",
          haar,joint,mp,mq,cp,envelope,flush=True)
    return haar,joint,mp,mq,cp,massprod


def witnesses():
    h,j,p,q,cp,base=actual({31:2},(0,1),{43:0,71:36},7,{},F(1,3150))
    assert j/(p*q)==F(21,17) and h==F(1,3675)
    h,j,p,q,cp,base=actual({31:14},(0,0),{43:7,211:6},7,{},F(223,2160900))
    assert j/cp==F(223,208) and cp==h
    c=(0,0)
    assert native(5167,c,1929)==native(19927,c,11767)==[(9,4)]
    assert native(7,c,5)==[(0,1),(2,0)]
    for z,d,expected in [(3,F(2,9),F(63)),(5,F(1,5),F(648)),(5,F(10,49),F(3159,4)),
                         (5,F(2,9),None),(5,F(1,4),None)]:
        h,j,p,q,cp,base=actual({7:z},c,{5167:1929,19927:11767},41,{3:d})
        if z==3:
            assert j/base==F(729,7)
        if expected is not None:
            # Compare to the exact kernel expression independently of the explicit example.
            density=kweight(F(2,9),d,z==5)
            assert j/(p*q)==81/density
            assert j/(p*q)==expected
        else:
            assert p==q==j==0
    h,j,p,q,cp,base=actual({7:1},(0,1),{19531:8720,519499:307087},31,{},F(1,375770220))
    assert h*3255*259749==2 and j*3255*259749==F(9,4)
    actual({7:0,19:0},(1,0),{151:0,271:0},5,{3:F(1,2)},F(1,3000))
    # One active zero fibre plus a nonzero fibre need not allow cap 1.
    h,j,*_=actual({7:0,19:1},(1,0),{151:0,271:0},5,{},F(89,293625))
    A,B,C=local_cost(151,271,3,(1,0),(7,19))
    old=menu_bits((7,19),(1,0))
    union=old[0][0]|old[1][1]
    assert F(union.bit_count(),A*B)==F(29,81)
    assert F((union&C).bit_count(),C.bit_count())==F(1,3)
    assert j/h==F(89,87)

    h,j,p,q,cp,base=actual({7:4,19:2,31:0,151:0},(1,1),{43:9,71:38},7,{},F(409,3241350))
    assert j/(p*q)==F(231903,126236)
    pts=native(19,(0,0),2)
    print("P-proj",pts,"lower projection",set((a%3,b%3) for a,b in pts))
    assert len(pts)==5 and len(set((a%3,b%3) for a,b in pts))==4
    assert kit["slice_count"](7,(0,1),0,3,0,0)==(3,1,1)


def census():
    """Independent grouped denominator counts, no pair enumeration at 10^7."""
    from array import array
    limit=10**7
    primes=kit["primes_upto"](limit)
    spf=array("H",[0])*(limit//2+1)
    for r in primes:
        if r*r>limit//2:
            break
        for j in range(r*r,limit//2+1,r):
            if not spf[j]:
                spf[j]=r
    groups=Counter()
    supports=Counter()
    for p in primes:
        if p<7 or p%4!=3: continue
        n=(p-1)//2
        fs=[]
        while n>1:
            r=spf[n] or n
            fs.append(r)
            while n%r==0:
                n//=r
        h=g=(p-1)//2
        for r in fs:
            while h%r==0 and pow(9,h//r,p)==1: h//=r
            while g%r==0 and pow(25,g//r,p)==1: g//=r
        top=max(r for r in fs if h%r==0 or g%r==0)
        groups[top]+=1
        axes=tuple([2*r for r in fs if r!=top and h%r==0]
                   +[2*r+1 for r in fs if r!=top and g%r==0])
        supports[top,axes]+=1
    pairs=sum(n*(n-1)//2 for n in groups.values())
    # Inclusion-exclusion over shared (axis,prime) labels; empty intersection iff D=1.
    # Skip singleton rounds because they contribute zero to every binomial sum.
    subs=Counter()
    for (top,labels),mult in supports.items():
        if groups[top]<2: continue
        for k in range(len(labels)+1):
            for subset in combinations(labels,k):
                subs[top,subset]+=mult
    disj=sum((1 if len(subset)%2==0 else -1)*n*(n-1)//2
             for (top,subset),n in subs.items())
    result=sum(groups.values()),len(groups),pairs,disj
    assert result==(332397,77648,26696714,14365031),result
    print("grouped counts (primes, rounds, unordered pairs, D=1)",result,flush=True)


def log_in_group(base,target,p,n):
    width=isqrt(n)+1
    baby={}
    x=1
    for i in range(width):
        baby.setdefault(x,i)
        x=x*base%p
    step=pow(pow(base,width,p),-1,p)
    x=target
    for j in range(width+1):
        if x in baby:
            e=(j*width+baby[x])%n
            assert pow(base,e,p)==target
            return e
        x=x*step%p
    raise ValueError("outside subgroup")


@lru_cache(None)
def line(p,r):
    M=lcm(*dims(p))
    n=fresh(M,r)
    assert n>1
    x,y=(pow(b,M//n,p) for b in (9,25))
    if pow(x,n//r,p)!=1:
        return 1,-log_in_group(x,y,p,n),n
    assert pow(y,n//r,p)!=1
    return log_in_group(y,x,p,n),-1,n


def gamma(p,q,last):
    val=1
    for r in factors(gcd(lcm(*dims(p)),lcm(*dims(q)))):
        if r!=last:
            u,v,n=line(p,r)
            x,y,m=line(q,r)
            val*=gcd(n,m,u*y-v*x)
    return val


@lru_cache(None)
def fibres(p,c):
    h,g=dims(p)
    sets=[[] for _ in range(p)]
    X=[3**c[0]*pow(9,a,p)%p for a in range(h)]
    Y=[5**c[1]*pow(25,b,p)%p for b in range(g)]
    for a,x in enumerate(X):
        for b,y in enumerate(Y):
            sets[(x+y)%p].append((a,b))
    assert [len(L) for L in sets]==kit["fibre_counts"](p,c)
    return sets


def sign(x,p):
    return 1 if pow(x%p,(p-1)//2,p)==1 else -1


def nonzero_bound(n,m,xi):
    if n==m:
        C=(n-1)*(n+(1 if xi==1 else -3))//4
    else:
        C=((n-1)*(m-1)+(xi-1)*(gcd(n,m)-1))//2
    b=min(n,m,(1+isqrt(1+4*C))//2)
    return C,b


def atomdata(p,c,ga,gb):
    h,g=dims(p)
    xi=sign(3**c[0]*5**c[1],p)
    n,m=h//ga,g//gb
    Cp,bp=nonzero_bound(n,m,xi)
    sp=min(nonzero_bound(h,g,xi)[1],(p+1-4*(xi==-1))//4)
    ep=min(sp*bp,sp+Cp)
    vectors=[]
    for z,pts in enumerate(fibres(p,c)):
        v=Counter((a%ga,b%gb) for a,b in pts)
        vectors.append(v)
        if z:
            coll=sum(k*(k-1) for k in v.values())
            assert len(pts)<=sp and max(v.values(),default=0)<=bp and coll<=Cp
            assert sum(k*k for k in v.values())<=ep
            if n==m:
                e=sign(3**c[0]*z,p)
                f=sign(5**c[1]*z,p)
                exact=(n-1)*(n-2-e-f+e*f)//4
                assert coll<=exact
                if h==g==(p-1)//2:
                    assert coll==exact
    return vectors,(bp,sp,ep)


def smallpairs():
    num=nonzero=feasiblezero=opposite=equal=0
    for p,q in combinations(kit["inert_primes"](7,251),2):
        last=max(factors(prod(dims(p))))
        if last!=max(factors(prod(dims(q)))): continue
        u,v=sizes(p,last),sizes(q,last)
        A,B=lcm(u[0],v[0]),lcm(u[1],v[1])
        ga,gb=gcd(u[0],v[0]),gcd(u[1],v[1])
        D=ga*gb
        G=gamma(p,q,last)
        for c in classes:
            vp,params=atomdata(p,c,ga,gb)
            vq,paramq=atomdata(q,c,ga,gb)
            bp,sp,ep=params
            bq,sq,eq=paramq
            matrix=[[0]*q for _ in range(p)]
            def lower(i,m,n):
                rows=defaultdict(Counter)
                for z,pts in enumerate(fibres(i,c)):
                    for a,b in pts: rows[a%m,b%n][z]+=1
                return rows
            lp=lower(p,*u[:2])
            lq=lower(q,*v[:2])
            for a,b in xy(A,B):
                for z,k in lp[a%u[0],b%u[1]].items():
                    for t,j in lq[a%v[0],b%v[1]].items():
                        matrix[z][t]+=k*j
            for z in range(p):
                for t in range(q):
                    dot=sum(k*vq[t][cell] for cell,k in vp[z].items())
                    assert matrix[z][t]==dot # One compatible CRT solution per lower pair.
                    if z and t:
                        assert dot<=min(sp*bq,sq*bp,sp*sq) and dot*dot<=ep*eq
                        nonzero+=1
                    num+=1
            if vp[0] and vq[0]:
                assert D*matrix[0][0]==G*len(fibres(p,c)[0])*len(fibres(q,c)[0])
                feasiblezero+=1
            for i,j,vi,vj,bound,transpose in [
                (p,q,vp,vq,paramq,False),(q,p,vq,vp,params,True)]:
                if not vi[0]: continue
                hj,gj=dims(j)
                si=gcd(*dims(i))
                k0=gcd(dims(i)[0]//ga,dims(i)[1]//gb)
                assert set(vi[0].values())=={k0} and (D*k0)%si==0
                ix=D*k0//si
                M=lcm(hj,gj)
                xi=sign(3**c[0]*5**c[1],j)
                bj,sj,ej=bound
                R=M//G
                diffs={1:[],-1:[]}
                for t in range(1,j):
                    dot=matrix[t][0] if transpose else matrix[0][t]
                    sz=len(fibres(j,c)[t])
                    assert dot<=min(k0*sj,si*bj,k0*((R-1)//2 if xi==-1 else R))
                    assert dot*dot<=k0*si*ej
                    restricted=sum(k for cell,k in vj[t].items() if cell in vi[0])
                    assert k0*restricted==dot
                    diffs[sign(t,j)].append(ix*restricted-sz)
                ds=diffs[1]+diffs[-1]
                if xi==1:
                    assert (max(ds)<=0)==(ix==1)
                    equal+=1
                else:
                    if ix>G:
                        assert all(min(k)<0<max(k) for k in diffs.values())
                        opposite+=1
                    if hj==gj==(j-1)//2:
                        assert (max(ds)<=0)==(ix==G)
    assert num==755316 and nonzero==737872
    print("bounded (label pairs, both nonzero, feasible double zero, same-sign mixed orientations, opposite B>Gamma):",
          num,nonzero,feasiblezero,equal,opposite,flush=True)


def orders_and_pins():
    cert=[(3,1743127,1685503,2401),(5,410671,684451,4563),
          (7,3754843,3888151,1587),(11,547999,3893671,1311),
          (13,3071251,3656251,1875),(17,3343051,8621551,1725),
          (19,1889551,4157011,1989),(23,426007,1156303,1323)]
    R={row[0] for row in cert}
    for r,p,q,cost in cert:
        h,g=dims(p); k,n=dims(q)
        assert set(factors(h*g*k*n))<=R and gcd(lcm(h,g),lcm(k,n))%r==0
        G=gamma(p,q,r)
        cs=[c for c in classes if all(sign(3**c[0]*5**c[1],i)==-1 for i in (p,q))]
        assert G==cost and cs
        print("last block witness",r,p,q,G,cs)
    p,q=5543119,6598951
    hp,gp=dims(p); hq,gq=dims(q)
    assert (hp,gp,hq,gq)==(2771559,2771559,3299475,3299475)
    assert [sign(3,i) for i in (p,q)]==[-1,-1]
    G=gamma(p,q,41)
    assert G==3219
    for zs,ratios in [((4,5,35),(4292,None)),((1,0,0),(None,9657))]:
        c=(1,1)
        A,B,D=oldlaw(dict(zip([7,19,163],zs)),c,{})
        rows=[line(i,3) for i in (p,q)]
        fine=[set() for _ in rows]
        for j,(u,v,n) in enumerate(rows):
            assert A%n==B%n==0
            fine[j]={(a,b) for a,b in xy(A,B) if
                     (u*(2*a+c[0])+v*(2*b+c[1]))%n==0}
        def scale(s):
            return sum(D[x] for x in s)/len(s)
        s,t=fine
        J=F(G,hp*hq)*scale(s&t)
        m,n=scale(s)/hp,scale(t)/hq
        assert s<=t
        value_native,value_actual=J*hp*hq,J/(m*n)
        print("five-prime fixed zero witness",zs,"joint and marginals:",J,m,n,
              "ratios:",value_native,value_actual)
        if ratios[0]: assert value_native==ratios[0]
        if ratios[1]: assert value_actual==ratios[1]
    print("p,q private 3-depths",rows)


def strong_shared_test():
    """All targets on the two named three-prime tori; checks hold for every delta_5.
    4 times density deviation at t=1 is an integer per atom.
    Compare actual and conditional products with denominator common across old labels.
    Compute chronological cap by backward sorting, independently for each schedule breakpoint.
    """
    total=0
    for q in (71,211):
        ql=sizes(q,7)
        D=gcd(3,ql[0])*gcd(3,ql[1])
        cellsize=9//D
        counts=Counter()
        for c in classes:
            # 43 reads X=(a3,b3). Y=(a5,b5) is fresh in the old 31 update.
            xs=list(xy(3,3))
            ys=list(xy(5,5))
            P=[[sum((a%3,b%3)==x for a,b in pts) for x in xs] for pts in fibres(43,c)]
            def common(x):
                return (x[0]%gcd(3,ql[0]),x[1]%gcd(3,ql[1]))
            cell=[common(x) for x in xs]
            old=[]
            for pts in fibres(31,c):
                rows={x:{a%5 for a,b in pts if (a%3,b%3)==x} for x in xs}
                assert all(len(k)<=1 for k in rows.values())
                old.append([[-4 if y[0] in rows[x] else int(bool(rows[x])) for y in ys] for x in xs])
            for zq,pts in enumerate(fibres(q,c)):
                T=Counter((a%ql[0],b%ql[1]) for a,b in pts)
                def value(x,y):
                    a=(10*x[0]+6*y[0])%15
                    b=(10*x[1]+6*y[1])%15
                    return T[a%ql[0],b%ql[1]]
                V=[[value(x,y) for y in ys] for x in xs]
                base=[sum(row) for row in V]
                assert all(base[i]==base[j] for i in range(9) for j in range(9) if cell[i]==cell[j])
                # For a fixed row and sorted prefix size j, kappa=25/j.
                # kappa in [1,2]; check both endpoints + 5/4 + all sorting breaks.
                # Between breaks the true mean and relaxed envelope are affine in kappa.
                breaks=[(25,j) for j in range(13,26)]+[(2,1)]
                sorted_rows=[sorted(row,reverse=True) for row in V]
                for oldz,oldrows in enumerate(old):
                    diff=[sum(a*b for a,b in zip(row,w)) for row,w in zip(V,oldrows)]
                    for i in range(9):
                        assert sum(oldrows[i])==0
                        for num,den in breaks:
                            # 25*den times relaxed expectation from filling point caps.
                            filled,rem=divmod(25*den,num)
                            upper=num*sum(sorted_rows[i][:filled])
                            if rem: upper+=rem*sorted_rows[i][filled]
                            # delta-bad saturation at kappa=5/4 (included at j=20).
                            left=4*den*base[i]+min(4*(num-den),den)*diff[i]
                            assert left<=4*upper
                    ds=Counter()
                    for key,w in zip(cell,diff):ds[key]+=w
                    preserved=all(d==0 for d in ds.values())
                    for zp,row in enumerate(P):
                        joint_diff=sum(a*b for a,b in zip(row,diff))
                        covnum=cellsize*joint_diff-sum(a*ds[key] for a,key in zip(row,cell))
                        counts["config"]+=1
                        if preserved:
                            counts["both means agree"]+=1
                            if covnum:
                                counts["both means agree but cov persists"]+=1
                        if covnum>0: counts["positive residual"]+=1
                        if covnum<0: counts["negative residual"]+=1
                        if q==211 and c==(0,0) and zp==7 and oldz==14 and zq in (4,6):
                            numerator=sum(a*(4*b+t) for a,b,t in zip(row,base,diff))
                            assert preserved and numerator=={4:193,6:223}[zq]
                            print("indistinguishable conditional marginals: z211 =",zq,
                                  "actual numerator",numerator,"four times old-weighted q sums",
                                  [4*b+t for b,t in zip(base,diff)])
        assert counts["config"]==4*31*43*q
        print("31,43,",q,"counts",dict(counts),flush=True)
        total+=counts["config"]
    print("fixed triples with parity",total)


def stated_big_witness():
    """One all-nonzero five-prime fixed point, directly on original coordinates."""
    from array import array
    c=(0,0)
    p,q=5543119,6598951
    hp,gp=dims(p); hq,gq=dims(q)
    da=gcd(sizes(p,41)[0],sizes(q,41)[0])
    db=gcd(sizes(p,41)[1],sizes(q,41)[1])
    def points(i,z):
        h,g=dims(i)
        lookup=array("i",[-1])*i
        y=5**c[1]
        for b in range(g):
            lookup[y]=b
            y=(25*y)%i
        x=3**c[0]
        for a in range(h):
            b=lookup[(z-x)%i]
            if b>=0: yield a,b
            x=(9*x)%i
    olda,oldb,D=oldlaw({7:6,19:15,163:103},c,{})
    W=Counter()
    for (a,b),v in D.items():
        W[a%9,b%9]+=v*F(81,olda*oldb)
    right=array("H",[0])*(da*db)
    n=0
    for a,b in points(q,6514891):
        right[(a%da)*db+(b%db)]+=1
        n+=1
    groups=Counter(); m=0
    for a,b in points(p,5542390):
        groups[a%9,b%9]+=right[(a%da)*db+(b%db)]
        m+=1
    value=F(da*db,m*n)*sum(W[k]*v for k,v in groups.items())
    print("nonzero native point-pair lower witness",m,n,da,db,value,flush=True)
    assert value==F(638269258961649,628697448461500)


def pure_history():
    p,q=3872023,5694151
    G=gamma(p,q,29)
    assert G==1309
    c=(1,0)
    for more,ans in [(False,F(359840009375,187871088)),(True,F(24523296875,12778944))]:
        val=G
        menu3={7:1,19:2,163:12}
        if more: menu3[487]=151
        for r,old in [(3,menu3),(5,{11:7,251:18}),(11,{23:5,67:2})]:
            A,B,D=oldlaw(old,c,{})
            rows=[line(i,r) for i in (p,q) if lcm(*dims(i))%r==0]
            assert all(A%n==0 and B%n==0 for u,v,n in rows)
            C=[key for key in D if all((u*(2*key[0]+c[0])+v*(2*key[1]+c[1]))%n==0 for u,v,n in rows)]
            ratio=sum(D[key] for key in C)/len(C)
            val*=ratio
            print("pure history",more,r,A,B,len(C),ratio)
        assert val==ans
        print("pure menu bottleneck for the specified last block",val)


def budget5000():
    """Outward dyadic sums of the maximum of the four per-edge bounds, n<=5000."""
    rounds=defaultdict(list)
    for p in kit["inert_primes"](7,5000): rounds[max(factors(prod(dims(p))))].append(p)
    Q=2**64
    total=Counter(); count=0
    for ell,ps in rounds.items():
        for p,q in combinations(ps,2):
            count+=1
            u,v=sizes(p,ell),sizes(q,ell)
            ga,gb=gcd(u[0],v[0]),gcd(u[1],v[1])
            D=ga*gb
            J=set(factors(u[0]*u[1]*v[0]*v[1]))
            I=prod(F(4,3) if r<=31 else F(2) for r in J)
            G=gamma(p,q,ell)
            vol=prod(dims(p))*prod(dims(q))
            for c in classes:
                pars=[]
                for i in (p,q):
                    h,g=dims(i)
                    xi=sign(3**c[0]*5**c[1],i)
                    Cp,b=nonzero_bound(h//ga,g//gb,xi)
                    s=min(nonzero_bound(h,g,xi)[1],(i+1-4*(xi==-1))//4)
                    E=min(s*b,s+Cp)
                    pars.append((xi,b,s,E,gcd(h,g),gcd(h//ga,g//gb),lcm(h,g)))
                xp,bp,sp,ep,np,kp,mp=pars[0]
                xq,bq,sq,eq,nq,kq,mq=pars[1]
                costs=[min((sp*bq)**2,(sq*bp)**2,ep*eq,(sp*sq)**2)]
                for left,right in (pars,pars[::-1]):
                    xi,_,_,_,n,k,_=left
                    x,b,s,e,_,_,M=right
                    if xi==-1:
                        R=M//G
                        cost=min((k*s)**2,(n*b)**2,k*n*e,
                                 (k*((R-1)//2 if x==-1 else R))**2)
                        costs.append(cost)
                pair_sq=F(D*D,vol**2)*max(costs)
                if xp==xq==-1: pair_sq=max(pair_sq,F(G,mp*mq)**2)
                for name,factor in [("H",1),("P",I)]:
                    t=pair_sq*(factor*Q)**2
                    y=isqrt(t.numerator//t.denominator)
                    total[name,c]+=y+(y*y*t.denominator<t.numerator)
    assert count==836
    for c in classes:
        vals=[total[n,c] for n in ("H","P")]
        print("836-edge subpanel",c,"upper numerators / 2^64",vals,
              "strict 12-place ceilings",[(y*10**12)//Q+1 for y in vals])


def hidden_history():
    """On the legal 19,271 history find a fixed nonzero test for incorrect hidden-digit mixing.
    Search lexicographically on the bounded panel; the first witness suffices.
    """
    c=(0,0)
    xs=list(xy(3,3))
    qs=fibres(211,c)
    pp=fibres(43,c)
    for z19 in range(1,19):
        old=set(native(19,c,z19))
        for z271 in range(1,271):
            future=native(271,c,z271)
            bad={(a%3,b):a%5 for a,b in future}
            w=defaultdict(int); independent=defaultdict(int)
            for x in xs:
                fine=[(a,b) for a,b in xy(9,27) if (a%3,b%3)==x]
                assert len(fine)==27
                good=[(a,b%9) not in old for a,b in fine]
                for y in range(5):
                    dens=[4 if (a%3,b) not in bad else
                          0 if bad[a%3,b]==y else 5 for a,b in fine]
                    w[x,y]=27*sum(v*g for v,g in zip(dens,good))
                    independent[x,y]=sum(good)*sum(dens)
            if w==independent: continue
            for zp in range(1,43):
                P=Counter((a%3,b%3) for a,b in pp[zp])
                for zq in range(1,211):
                    Q=Counter((a%3,a%5) for a,b in qs[zq])
                    def joint(T):
                        num=sum(P[x]*Q[x[0],y]*T[x,y] for x in xs for y in range(5))
                        # X,Y become uniform on 9*25 lower atoms; Q has summed b5.
                        return F(81*num, (81-len(old))*4*27**2*225*49**2)
                    j=joint(w); wrong=joint(independent)
                    if j!=wrong:
                        _,true,*_=actual({19:z19,271:z271},c,{43:zp,211:zq},7,{})
                        assert j==true
                        print("private-digit mixture witness",z19,z271,zp,zq,
                              "true",j,"Haar mix on hidden parents",wrong)
                        return
    raise ValueError("no witness")


def mixed_named():
    for p,q,c in [(127,43,(1,0)),(883,43,(1,0)),(43,883,(1,0)),
                  (1471,43,(1,1)),(211,43,(1,1)),(271,151,(1,0))]:
        ell=max(factors(prod(dims(p))))
        assert ell==max(factors(prod(dims(q))))
        u,v=sizes(p,ell),sizes(q,ell)
        ga,gb=gcd(u[0],v[0]),gcd(u[1],v[1])
        pts=native(p,c,0)
        if not pts: continue
        C={(a%ga,b%gb) for a,b in pts}
        ix=ga*gb//len(C)
        G=gamma(p,q,ell)
        hist=defaultdict(Counter); stats={}
        for z,Q in enumerate(fibres(q,c)):
            k=sum((a%ga,b%gb) in C for a,b in Q)
            stats[z]=len(Q),k
            if z and Q:
                hist[sign(z*5**c[1],q)][F(ix*k,len(Q))]+=1
        print("mixed",p,q,c,"B,Gamma",ix,G,"by sign",
              {s:{str(x):n for x,n in W.items()} for s,W in hist.items()})
        if (p,q)==(127,43): assert stats[3]==(10,5)
        if (p,q)==(883,43): assert all(set(h)=={F(9,10)} for h in hist.values())
        if (p,q)==(43,883): assert stats[1]==(6,3)
    # The non-natural order example uses last block 19.
    from array import array
    p,q=4112551,7411
    h,g=dims(q)
    assert (h,g)==(3705,1235)
    ell=19
    G=gamma(p,q,ell)
    u,v=sizes(p,ell),sizes(q,ell)
    ga,gb=gcd(u[0],v[0]),gcd(u[1],v[1])
    k0=gcd(dims(p)[0]//ga,dims(p)[1]//gb)
    B=ga*gb*k0//gcd(*dims(p))
    assert B==G==195
    # In shifted coordinates the sign can be reversed, which permutes z.
    X=[pow(9,a,q) for a in range(h)]
    Y=[pow(25,b,q) for b in range(g)]
    Y19=[pow(y,19,q) for y in Y]
    S=array("I",[0])*q; N=array("I",[0])*q
    for x in X:
        x19=pow(x,19,q)
        for y,y19 in zip(Y,Y19):
            z=(x-y)%q
            S[z]+=1; N[z]+=(x19==y19)
    ratios=[F(B*N[z],S[z]) for z in range(1,q)]
    assert max(ratios)==F(65,66) and ratios.count(F(65,66))==1235
    print("non-natural mixed aligned success",len(ratios),max(ratios),ratios.count(max(ratios)))


def bridge():
    """Check the three finite columns of the already specified six-prime panel (§4.1).
    All old labels remain fixed. No insertion of 163. Vectors differing by a positive
    scalar have the same tested ratios; multiplicities retain the denominator count.
    """
    bounds=[
        ("5206140/3386251","114535080/75039983","9273504429/6477651202"),
        ("5206140/3386251","2603070/1732121","1121712/779395"),
        ("81/41","408/229","605150567175/437483082026"),
        ("81/41","1134/577","231903/126236")]
    X=list(xy(3,3)); Y=list(xy(5,5))
    positive=0
    def normalize(v):
        d=gcd(*v) or 1
        return tuple(x//d for x in v)
    def mask(v):
        return sum(1<<j for j,x in enumerate(v) if x)
    def margvec(p,c,N):
        reps={}
        mult=Counter()
        for z,P in enumerate(fibres(p,c)):
            cnt=Counter((a%N,b%N) for a,b in P)
            f=normalize([cnt[x] for x in xy(N,N)])
            reps[f]=z
            mult[f]+=1
        return reps,mult
    for c,triple in zip(classes,bounds):
        b1,b2,b3=map(F,triple)
        prior={}
        pm=Counter()
        for z7,z19 in xy(7,19):
            E=set(fibres(19,c)[z19]); L=set(fibres(7,c)[z7])
            bad=Counter((a%3,b%3) for a,b in xy(9,9) if (a,b) in E or (a%3,b%3) in L)
            n=sum(bad.values())
            w=normalize([9-bad[x] if 4*n<=81 else 36*n-81*bad[x] for x in X])
            prior[w]=(z7,z19); pm[w]+=1
        pre151=[]
        for pts in fibres(151,c):
            by=defaultdict(Counter)
            for a,b in pts: by[b%3][a%5,b%5]+=1
            pre151.append(by)
        fz,fmult=margvec(43,c,3)
        gz,gmult=margvec(71,c,5)
        gs={g:[(j,t) for j,t in enumerate(g) if t] for g in gz}
        cols={}
        reduced={}
        mult=Counter()
        for z31,pts in enumerate(fibres(31,c)):
            lines={(a%3,b%3):a%5 for a,b in pts}
            for z151,by in enumerate(pre151):
                rows=[[0 if y[0]==lines.get(x) else 25-by[x[1]][y] for y in Y] for x in X]
                sums=[sum(row) for row in rows]
                d=lcm(*sums)
                rows=[[v*(d//n) for v in row] for row,n in zip(rows,sums)]
                for j,col in enumerate(zip(*rows)): cols[normalize(col)]=(z31,z151,j)
                for g,idx in gs.items():
                    h=normalize([sum(row[j]*t for j,t in idx) for row in rows])
                    reduced[h]=(z31,z151,gz[g])
                    mult[h]+=gmult[g]
        assert sum(mult.values())==31*151*71
        eq1=eq2=eq3=None
        attained_relaxed=False
        for col,labels in cols.items():
            sortedcol=sorted(col)
            lo=4*sum(sortedcol[:6])+3*sortedcol[6]
            hi=27*max(col)
            assert lo>0 and hi*b1.denominator<=lo*b1.numerator
            if hi*b1.denominator==lo*b1.numerator:
                eq1=labels
                attained_relaxed |= (sortedcol[6]==sortedcol[8])
        column_masks={w:[i for i in range(9) if w[i]] for w in prior}
        for w,early in prior.items():
            ws=sum(w)
            allowed=column_masks[w]
            for col,labels in cols.items():
                den=sum(a*b for a,b in zip(w,col))
                num=ws*max(col[i] for i in allowed)
                assert den>0 and num*b2.denominator<=den*b2.numerator
                if num*b2.denominator==den*b2.numerator: eq2=early+labels
        # The last inequality is linear in the normalized conditional means h
        # once the early distribution w and the trace vector f are fixed.
        reduced_masks=Counter()
        for h,n in mult.items(): reduced_masks[mask(h)]+=n
        for w,early in prior.items():
            wm=mask(w); ws=sum(w)
            for f,zp in fz.items():
                wf=[a*b for a,b in zip(w,f)]; m=sum(wf)
                if not m: continue
                positive+=pm[w]*fmult[f]*sum(n for maskh,n in reduced_masks.items() if maskh&wm)
                coefficients=[a*m*b3.numerator - b*ws*b3.denominator for a,b in zip(w,wf)]
                if min(coefficients)>0: continue
                for h,labels in reduced.items():
                    test=sum(a*b for a,b in zip(coefficients,h))
                    assert test>=0,(c,early,labels,zp)
                    if test==0 and wm&mask(h): eq3=early+labels[:2]+(zp,labels[2])
        assert all(v is not None for v in (eq1,eq2,eq3))
        assert attained_relaxed==bool(c[0])
        print("six-prime bridge class",c,"compressed prior, columns, q profiles",
              len(prior),len(cols),len(reduced),"equalities",eq1,eq2,eq3,flush=True)
    assert positive==7408618700,positive
    print("six prime positive denominators and total",positive,4*7*19*31*151*43*71,flush=True)


def fixed_rotations(c=(0,0),zs=(6,15,103)):
    """All rotations of the two nonzero target signs, at ONE specified old history.
    Exact integer polynomial products, no FFT and no optimization over old labels.
    """
    from array import array
    from sys import byteorder
    p,q=5543119,6598951
    hp,gp=dims(p); hq,gq=dims(q)
    d=3219
    slope=2296
    for i,n in [(p,hp),(q,hq)]:
        # Test the slope on the precise quotient in which it is used.
        assert pow(25,slope*(n//d),i)==pow(9,n//d,i)
    assert pow(25,4*(hp//9),p)==pow(9,hp//9,p)
    A,B,D=oldlaw(dict(zip([7,19,163],zs)),c,{})
    R=Counter()
    for (a,b),v in D.items(): R[a%9,b%9]+=F(81,A*B)*v
    delta=lcm(*(x.denominator for x in R.values()))
    Rint={(a,b):int(R[a,b]*delta) for a,b in xy(9,9)}
    rotations=[[Rint[(a+u)%9,(b+4*u)%9] for a,b in xy(9,9)] for u in range(9)]

    def readpoints(prime):
        h,g=dims(prime)
        lookup=array("i",[-1])*prime
        y=5**c[1]
        for b in range(g):
            lookup[y]=b
            y=y*25%prime
        ret={sign:[array("I") for _ in range(d)] for sign in (1,-1)}
        marginal={sign:Counter() for sign in (1,-1)}
        x=3**c[0]
        for a in range(h):
            k=a%d
            for sign in (1,-1):
                b=lookup[(sign-x)%prime]
                if b>=0:
                    w=(b-slope*a)%d
                    if prime==p:
                        ret[sign][w].append(81*k+9*(a%9)+b%9)
                        marginal[sign][a%9,b%9]+=1
                    else:
                        ret[sign][w].append(k)
                        marginal[sign][a%3,b%3]+=1
            x=9*x%prime
        return ret,marginal

    left,pm=readpoints(p); right,qm=readpoints(q)
    # Globally, every ordinary convolution coefficient is at most
    # the total number of left points * max weight * the right single-cell cap.
    # In one shared cell there are at most hq/d right hits by row injection.
    cap=max(sum(v.values()) for v in pm.values())*max(Rint.values())*(hq//d)
    word=8
    assert cap<1<<(8*word)
    assert array("Q").itemsize==word
    def packed(v):
        if byteorder=="big": v.byteswap()
        return int.from_bytes(v.tobytes(),"little")
    products={(s,t,u):0 for s,t,u in product((1,-1),(1,-1),range(9))}
    started=time.perf_counter()
    for w in range(d):
        rightpoly={}
        for t in (1,-1):
            data=array("Q",[0])*d
            for k in right[t][w]: data[-k%d]+=1
            rightpoly[t]=packed(data)
        for s in (1,-1):
            pts=left[s][w]
            for u,weight in enumerate(rotations):
                data=array("Q",[0])*d
                for code in pts:
                    k,i=divmod(code,81)
                    data[k]+=weight[i]
                leftpoly=packed(data)
                for t in (1,-1):
                    products[s,t,u]+=leftpoly*rightpoly[t]
        if (w+1)%500==0:
            print("fixed history convolution",c,zs,w+1,"/",d,
                  "elapsed",round(time.perf_counter()-started,2),flush=True)
    nat={};act={}
    for s,t in product((1,-1),repeat=2):
        bestn=(F(-1),); besta=(F(-1),)
        totalp=sum(pm[s].values()); totalq=sum(qm[t].values())
        for u in range(9):
            raw=array("Q")
            raw.frombytes(products[s,t,u].to_bytes((2*d)*word,"little"))
            if byteorder=="big": raw.byteswap()
            scaledp=sum(rotations[u][a*9+b]*n for (a,b),n in pm[s].items())
            for j in range(d):
                n=raw[j]+raw[j+d]
                scaledq=sum(Rint[a,b]*qm[t][(a-u-j)%3,(b-u-j)%3] for a,b in xy(9,9))
                candn=F(d*d*n,delta*totalp*totalq)
                if candn>bestn[0]: bestn=(candn,u,j)
                if scaledp*scaledq:
                    canda=F(9*d*d*n*delta,scaledp*scaledq)
                    if canda>besta[0]: besta=(canda,u,j)
                else: assert not n
        nat[s,t]=bestn; act[s,t]=besta
        print("fixed history",c,zs,"current signs",s,t,"maximum P/Haar marginals",bestn,
              "maximum P/true marginals",besta,flush=True)
    if c==(0,0):
        assert max(x[0] for x in nat.values())==F(638269258961649,628697448461500)
    print("fixed-history rotations",4*9*d,"labelled phase records",flush=True)


def edge_cases():
    pts=native(19,(0,0),2)
    assert len([1 for a,b in pts if a in (0,7,8) and b in (0,4,2)])==3
    assert len([1 for a,b in pts if (a%3,b%3)==(2,2)])==2
    pts=native(7,(0,1),0)
    assert set(pts)=={((1+2*b)%3,b) for b in range(3)}
    bad=set(native(31,(0,0),14))
    tab={(a,b):int((a%15,b%3) not in bad) for a,b in xy(15,15)}
    correct=chronological(tab,15,15,{5:F(4,3)})
    reversed_val=capped([F(sum(v for (a,b),v in tab.items() if a%5==i and b%5==j),9)
                         for i,j in xy(5,5)],F(4,3))
    assert correct==1 and reversed_val==F(44,45)
    for z in (4,6):
        qrows=Counter((a%15,b%5) for a,b in native(211,(0,0),z))
        assert set(qrows.values())=={1}
        distributions=[]
        for s in range(3):
            U=Counter(); P=Counter()
            for a,b in xy(15,15):
                if a%3!=s: continue
                affected=any(x%3==s and y==b%3 for x,y in bad)
                w=0 if (a,b%3) in bad else 5 if affected else 4
                v=qrows[a,b%5]
                U[v]+=4; P[v]+=w
            assert U==P
            distributions.append((P[0],P[1]))
        assert distributions==[(252,48),(240,60),(240,60)]
    print("P-proj counts 5/4/3/2; reverse order 44/45 < 1; full conditional trace marginals match")


def highlighted_bounds():
    for i,p,q,c in [(0,2558791,7676371,(0,0)),(1,2558791,7676371,(1,0)),
                    (2,1433251,4299751,(0,0)),(3,1433251,4299751,(1,0))]:
        ell=max(factors(prod(dims(p))))
        assert ell==max(factors(prod(dims(q))))
        u,v=sizes(p,ell),sizes(q,ell)
        da,db=gcd(u[0],v[0]),gcd(u[1],v[1])
        J=set(factors(u[0]*u[1]*v[0]*v[1]))
        vals=[]
        for r in p,q:
            h,g=dims(r)
            xi=sign(3**c[0]*5**c[1],r)
            C,b=nonzero_bound(h//da,g//db,xi)
            S=min(nonzero_bound(h,g,xi)[1],(r+1-4*(xi==-1))//4)
            vals.append((b,S,min(S*b,S+C)))
        (b,s,e),(v,t,f)=vals
        sq=F((da*db)**2,(min(dims(p))*min(dims(q)))**2)*min((s*v)**2,(t*b)**2,e*f,(s*t)**2)
        if i>=2: sq*=prod(F(4,3) if r<=31 else F(2) for r in J)**2
        assert sq==[F(41992991595,169),F(41991810615,169),F(5994802688000,4563),F(1998234112000,1521)][i]
        print("value of (15) at reported maximizer (squared)",p,q,c,sq)
    for p,q,G in [(811147,8922607,1519),(5543119,6598951,3219)]:
        ell=max(factors(prod(dims(p))))
        assert gamma(p,q,ell)==G
    assert F(1875*16*5764801,9*5763600)==F(144120025,43227)


def reversed_native():
    c=(0,0); delta=F(1,625)
    H,j,mp,mq,cp,base=actual({151:34},c,{43:6,1471:31},7,{5:delta})
    P=Counter((a%3,b%3) for a,b in native(43,c,6))
    Q=Counter((a%3,b%15) for a,b in native(1471,c,31))
    rows=[[P[a,b]*Q[a,(10*b+6*t)%15] for t in range(5)] for a,b in xy(3,3)]
    col=[F(sum(t),9) for t in zip(*rows)]
    K=1/(1-delta)
    scale=49*49**2
    reverse=capped(col,K)/scale
    forward=sum(capped(row,K) for row in rows)/(9*scale)
    assert reverse<j<=forward
    old=Counter(b%3 for a,b in native(151,c,34))
    print("native wrong-order test: old counts",old,"nine rows",rows,
          "reverse, actual, chronological, gap",reverse,j,forward,j-reverse)


def four_round_budget():
    """Only rounds 3,5,7,11, up to 10^7. Never constructs pairs in any other round."""
    # The lcm of the two orders is 11-smooth exactly when both bases are killed
    # by the largest 11-smooth divisor of (p-1)/2. Reduces work on all other primes.
    rounds=defaultdict(list)
    for p in kit["primes_upto"](10**7):
        if p%4!=3 or p<=3: continue
        n=(p-1)//2
        s=prod(fresh(n,r) for r in (3,5,7,11))
        if pow(9,s,p)!=1 or pow(25,s,p)!=1: continue
        ell=max(factors(lcm(*dims(p))))
        rounds[ell].append(p)
    assert {r:len(v) for r,v in rounds.items()}=={3:6,5:20,7:52,11:106}
    quantum=2**64
    def dyadic(sq):
        t=sq*quantum**2
        fl=isqrt(t.numerator//t.denominator)
        return fl+int(fl*fl*t.denominator<t.numerator)
    def params(i,c,da,db):
        h,g=dims(i)
        xi=sign(3**c[0]*5**c[1],i)
        C,b=nonzero_bound(h//da,g//db,xi)
        S=min(nonzero_bound(h,g,xi)[1],(i+1-4*(xi==-1))//4)
        return b,S,min(S*b,S+C),gcd(h,g),gcd(h//da,g//db),lcm(h,g),xi
    def mixed(a,b,G):
        _,_,_,n,k,_,xi=a
        bj,sj,ej,_,_,M,xj=b
        assert xi==-1
        R=M//G
        return min((k*sj)**2,(n*bj)**2,k*n*ej,(k*((R-1)//2 if xj==-1 else R))**2)
    def optimize(E,free):
        # E entries (00,01,10,11), with 1 denoting feasible zero.
        # Exact exhaustive optimization for the specified small/special rounds.
        def value(assignment):
            return sum(w[2*int(p in assignment)+int(q in assignment)] for (p,q),w in E.items())
        const=value(set())
        linear=[0]*len(free); W=[[0]*len(free) for _ in free]
        pos={p:i for i,p in enumerate(free)}
        for (p,q),(x,y,z,t) in E.items():
            if p in pos: linear[pos[p]]+=z-x
            if q in pos: linear[pos[q]]+=y-x
            if p in pos and q in pos:
                off=t-y-z+x
                W[pos[p]][pos[q]]=W[pos[q]][pos[p]]=off
        curr=best=const; bm=0; old=0
        gains=linear[:]
        for n in range(1,1<<len(free)):
            new=n^(n>>1); j=(old^new).bit_length()-1
            step=1 if new&(1<<j) else -1
            curr+=step*gains[j]
            for k in range(len(free)): gains[k]+=step*W[j][k]
            if curr>best: best=curr; bm=new
            old=new
        assert best==value({p for i,p in enumerate(free) if bm&(1<<i)})
        return best
    sums=Counter()
    for ell,primes in sorted(rounds.items()):
        for c in classes:
            free=[p for p in primes if sign(3**c[0]*5**c[1],p)<0]
            Es=[{},{}]
            star=[defaultdict(lambda:[0,0]) for _ in Es]
            for p,q in combinations(primes,2):
                u,v=sizes(p,ell),sizes(q,ell)
                da,db=gcd(u[0],v[0]),gcd(u[1],v[1])
                G=gamma(p,q,ell)
                a,b=params(p,c,da,db),params(q,c,da,db)
                bp,sp,ep,np,kp,mp,xi=a
                bq,sq,eq,nq,kq,mq,xj=b
                factor=F(da*db,prod(dims(p))*prod(dims(q)))**2
                nn=factor*min((sp*bq)**2,(sq*bp)**2,(sp*sq)**2,ep*eq)
                # An infeasible state is represented by the nonzero state for that endpoint.
                zn=factor*mixed(a,b,G) if xi<0 else nn
                nz=factor*mixed(b,a,G) if xj<0 else nn
                zz=F(G,mp*mq)**2 if xi==xj==-1 else (zn if xi<0 else nz)
                weights=[nn,nz,zn,zz]
                pr=(max(nn,nz),max(zn,zz))
                qr=(max(nn,zn),max(nz,zz))
                sP=pr[0]!=pr[1]; sQ=qr[0]!=qr[1]
                alloc=1 if sP==sQ else 2*int(sP)
                I=F(4,3)**len(factors(u[0]*u[1]*v[0]*v[1]))
                for j,fac in enumerate((1,I)):
                    vals=tuple(dyadic(x*fac**2) for x in weights)
                    Es[j][p,q]=vals
                    nn0,nz0,zn0,zz0=vals
                    for state,mx in enumerate([max(nn0,nz0),max(zn0,zz0)]): star[j][p][state]+=alloc*mx
                    for state,mx in enumerate([max(nn0,zn0),max(nz0,zz0)]): star[j][q][state]+=(2-alloc)*mx
            exact=(not free or len(primes)<=16 and len(free)<=8
                   or c==(0,1) and ell in (7,11) or c[0]==1 and ell==5)
            ends=[]
            for j,E in enumerate(Es):
                upper=F(sum(max(s) for s in star[j].values()),2)
                if exact:
                    head=optimize(E,free)
                    assert head<=upper
                    upper=head
                ceiling=int((upper*10**12)//quantum)+1
                ends.append(ceiling)
                sums[c,j]+=upper
            print("round/class",ell,c,"free",len(free),"exhaustive" if exact else "star",
                  "strict upper *10^12",ends,flush=True)
    for c in classes:
        print("four-round sum",c,[int((sums[c,j]*10**12)//quantum)+1 for j in (0,1)])


def mixed_abstract():
    total=success=fail=0
    for q in kit["inert_primes"](7,151):
        h,g=dims(q); M=lcm(h,g)
        pts=[(a,b,pow(9,a,q),pow(25,b,q)) for a,b in xy(h,g)]
        S=[Counter((x+sgn*y)%q for a,b,x,y in pts) for sgn in (1,-1)]
        inverse=[pow(pow(25,b,q),-1,q) for b in range(g)]
        for B in range(1,M+1):
            if M%B: continue
            units=[i for i in range(B) if gcd(i,B)==1]
            seen=set()
            for u,v in xy(B,B):
                if u*h%B or v*g%B or gcd(u,v,B)!=1 or (u,v) in seen:continue
                seen.update((t*u%B,t*v%B) for t in units)
                K=[(a,b,x,y) for a,b,x,y in pts if (u*a+v*b)%B==0]
                assert len(K)*B==len(pts)
                r=len({x*inverse[b]%q for a,b,x,y in K})
                G=M//r
                assert B%G==0 and len([1 for a,b,x,y in K if x==y])==gcd(h,g)*G//B
                for j,sgn in enumerate((1,-1)):
                    N=Counter((x+sgn*y)%q for a,b,x,y in K)
                    diffs=defaultdict(list)
                    for z in range(1,q): diffs[sign(z,q)].append(B*N[z]-S[j][z])
                    df=diffs[1]+diffs[-1]
                    if j==0: assert (max(df)<=0)==(B==1)
                    elif B>G: assert all(min(k)<0<max(k) for k in diffs.values())
                    elif h==g==(q-1)//2: assert max(df)<=0
                    elif B>1:
                        if max(df)>0:fail+=1
                        else:
                            success+=1; assert B==M
                total+=1
    print("abstract cyclic kernels incl B=1",total,"aligned non-full (failure,success)",fail,success)
    assert (total,fail,success)==(767,14,6)


def multiplicity():
    n=full=maxz=0
    for q in kit["inert_primes"](7,100000):
        h,g=dims(q)
        X=[];x=1
        for a in range(h):
            X.append(x);x=9*x%q
        Y=bytearray(q);y=1
        for b in range(g):
            Y[y]=1;y=25*y%q
        d=h*g
        for z in range(1,q):
            d=gcd(d,sum(Y[z-x] for x in X))   # negative indices give the correct residue
            if d==1:break
        assert d==1
        n+=1;full+=int(h==g==(q-1)//2);maxz=max(maxz,z)
    print("multiplicity gcd q<=100000 (primes, full, last z)",n,full,maxz)
    assert (n,full,maxz)==(4807,2832,11)


def private_rotations():
    """Three literal left labels induce identical FULL shared frequencies on the large pair."""
    from array import array
    c=(0,0);zs=(6,15,103);p,q=5543119,6598951
    hp,gp=dims(p);hq,gq=dims(q); d=3219
    def hist(prime,z):
        h,g=dims(prime)
        log=array("i",[-1])*prime
        y=1
        for b in range(g):
            log[y]=b;y=(25*y)%prime
        x=1
        for a in range(h):
            b=log[(z-x)%prime]
            if b>=0: yield a,b
            x=(9*x)%prime
    A,B,D=oldlaw(dict(zip((7,19,163),zs)),c,{})
    w=Counter()
    for (a,b),v in D.items(): w[a%9,b%9]+=v*F(81,A*B)
    right=array("H",[0])*(d*d); nq=0
    for a,b in hist(q,6514891):
        right[a%d*d+b%d]+=1; nq+=1
    start=None
    stats=[]
    for t in range(3):
        zp=5542390*pow(9,t*d,p)%p
        freqs=array("H",[0])*(d*d);groups=Counter();np=0
        for a,b in hist(p,zp):
            ix=(a%d)*d+b%d
            freqs[ix]+=1;groups[a%9,b%9]+=right[ix];np+=1
        if start is None: start=freqs
        else: assert freqs==start
        joint=F(d*d,np*nq)*sum(v*w[i] for i,v in groups.items())
        haar=F(d*d*sum(groups.values()),np*nq)
        print("p rotated by",t*d,"fixed p target, H/native, P/native:",zp,haar,joint,flush=True)
        stats.append((haar,joint))
    assert len({t[0] for t in stats})==1 and len({t[1] for t in stats})>1


def one_sign_certificate(only_table=False, c=(0,0), signs=(-1,1)):
    """A fixed sign sector from the five-prime panel.
    Direct native frequencies, exact short integer convolutions by a mod 3,
    then a packed coefficient-by-coefficient inequality for all old histories.
    """
    from array import array
    from sys import byteorder
    import hashlib
    p,q=5543119,6598951
    h,g=dims(p); hq,gq=dims(q)
    d=3219;m=d//3
    slope=2296
    assert only_table or c in ((0,0),(1,1))
    def buckets(i,z,left):
        hi,gi=dims(i)
        lg=array("i",[-1])*i
        y=5**c[1]
        for b in range(gi): lg[y]=b; y=25*y%i
        cols=[array("I") for _ in range(d)]
        M=Counter(); x=3**c[0]
        for a in range(hi):
            b=lg[(z-x)%i]; x=9*x%i
            if b<0: continue
            k=a%d;w=(b-slope*a)%d
            if left:
                ix=9*(a%9)+b%9
                cols[w].append(81*k+ix); M[ix]+=1
            else:
                cols[w].append(k); M[(a%3,b%3)]+=1
        return cols,M
    P,pm=buckets(p,signs[0],True)
    Q,qm=buckets(q,signs[1],False)
    sp,sq=sum(pm.values()),sum(qm.values())
    assert max(pm.values())*(hq//d)<2**32
    def pk(a):
        if byteorder=="big": a.byteswap()
        return int.from_bytes(a.tobytes(),"little")
    conv=[[0]*3 for _ in range(81)]
    for w,(L,R) in enumerate(zip(P,Q)):
        right=[array("I",[0])*m for _ in range(3)]
        for k in R: right[k%3][-(k//3)%m]+=1
        qr=[pk(a) for a in right]
        left={}
        for code in L:
            k,i=divmod(code,81)
            if i not in left: left[i]=array("I",[0])*m
            left[i][k//3]+=1
        for i,raw in left.items():
            v=pk(raw)
            for s in range(3): conv[i][s]+=v*qr[s]
        if (w+1)%1000==0: print("single sector directions",w+1,"/",d,flush=True)
    C=[[0]*d for _ in range(81)]
    for i,row in enumerate(C):
        a0=(i//9)%3
        for s in range(3):
            t=array("I");t.frombytes(conv[i][s].to_bytes(2*m*4,"little"))
            if byteorder=="big": t.byteswap()
            for k in range(m): row[(a0-s+3*k)%d]=t[k]+t[k+m]
    total=[sum(col) for col in zip(*C)]
    assert sum(total)==sum(len(l)*len(r) for l,r in zip(P,Q))
    if only_table: return C
    bits=64; high=1<<63; wordbase=1<<bits
    assert max(total)*2187*108<high and array("I").itemsize==4
    def pack64(xs): return int.from_bytes(b"".join(v.to_bytes(8,"little") for v in xs),"little")
    cp=[pack64(row) for row in C]
    sums=pack64(total)
    ones=(wordbase**d-1)//(wordbase-1)
    third=(wordbase**d-1)//(wordbase**3-1)
    guards=high*ones
    nat,act=((F(638269258961649,628697448461500),F(10106675231995980,9951536148434273))
             if c==(0,0) else (F(16200628980618,16003196230861),F(25872030072,25574424665)))
    topo=tuple(xy(9,9))
    rot=[[9*((a+u)%9)+(b+4*u)%9 for a,b in topo] for u in range(9)]
    masks=[]
    for l in (7,19,163):
        hh,gg=dims(l)
        rows=[[0]*81 for _ in range(l)]
        for a,b in xy(81,27):
            z=(3**c[0]*pow(9,a%hh,l)+5**c[1]*pow(25,b%gg,l))%l
            rows[z][9*(a%9)+b%9]|=1<<((a//9)*3+b//9)
        masks.append(rows)
    # A raw lower state has exactly 27 fine lifts within each i.
    seen=set(); nrows=0; witness=None; found_act=None; raw_rows=0
    for z7,A in enumerate(masks[0]):
        for z19,B in enumerate(masks[1]):
            AB=[a|b for a,b in zip(A,B)]
            for z163,V in enumerate(masks[2]):
                hits=[(a|b).bit_count() for a,b in zip(AB,V)]
                K=sum(hits)
                if 4*K<=2187: aa,bb,den=27*2187,2187,27*(2187-K)
                else: aa,bb,den=108*K,2187,81*K
                for u,perm in enumerate(rot):
                    raw_rows+=1
                    bvec=bytes(hits[idx] for idx in perm)
                    if bvec in seen: continue
                    seen.add(bvec);nrows+=1
                    rr=[aa-bb*v for v in bvec]
                    assert min(rr)>=0
                    # Every product being packed has a nonnegative coefficient < 2^63.
                    actual=aa*sums - bb*sum(v*w for v,w in zip(bvec,cp) if v)
                    x=sum(a*pm[i] for i,a in enumerate(rr))
                    y=[sum(a*qm[(i//9-j)%3,(i%9-j)%3] for i,a in enumerate(rr)) for j in range(3)]
                    Hnum=nat.numerator*den*sp*sq
                    Hden=nat.denominator*d*d
                    Ln=Hnum//Hden
                    aval=[act.numerator*x*t for t in y]
                    aden=act.denominator*9*d*d*den
                    La=[z//aden for z in aval]
                    limits=[min(Ln,z,high-1) for z in La]
                    ub=third*(limits[0]+(limits[1]<<64)+(limits[2]<<128))
                    assert ((guards+ub-actual)&guards)==guards,(z7,z19,z163,u)
                    if witness is None and Hnum%Hden==0:
                        tested=(guards+(Ln-1)*ones-actual)&guards
                        if tested!=guards:
                            missing=guards^tested
                            j=((missing&-missing).bit_length()-1)//64
                            witness=(z7,z19,z163,u,j)
                    if found_act is None and all(t>0 for t in y) and x:
                        for k in range(3):
                            if aval[k]%aden: continue
                            tested=(guards+(La[k]-1)*ones-actual)&(high*third<<(64*k))
                            pattern=high*third<<(64*k)
                            if tested!=pattern:
                                missing=pattern^tested
                                j=((missing&-missing).bit_length()-1)//64
                                found_act=(z7,z19,z163,u,j); break
        print("single sign sector completed z7",z7,"unique old profiles",nrows,flush=True)
    assert raw_rows==7*19*163*9
    if c==(0,0) and signs==(-1,1):assert witness is not None and found_act is not None
    # Use a portable digest, little-endian uint32, rows i then ascending phases j.
    digest=hashlib.sha256()
    for row in C: digest.update(b"".join(x.to_bytes(4,"little") for x in row))
    print("one-sign certificate",c,signs,sp,sq,"rows",nrows,"phase histories",raw_rows*d,
          "native equality witness",witness,"actual equality witness",found_act,
          "table sha256",digest.hexdigest(),flush=True)
    return witness,found_act


def class11_sectors():
    results=[]
    for signs in product((1,-1),repeat=2):
        results.append(one_sign_certificate(c=(1,1),signs=signs))
    assert any(a is not None for a,b in results) and any(b is not None for a,b in results)


def conditional_laws():
    """Exact joint-law audit at saturation on the 31,43,211 torus.
    The conditional joint distribution is affine until saturation and the
    left conditional law is constant, so equality of laws is decided for all t>0.
    """
    totals=Counter();examples={}
    for c in classes:
        xs=list(xy(3,3)); ys=list(xy(5,5))
        fgroups=Counter();fz={}
        for tag,pts in enumerate(fibres(43,c)):
            k=Counter((a%3,b%3) for a,b in pts)
            profile=tuple(k[x] for x in xs)
            fgroups[profile]+=1; fz[profile]=tag
        qgroups=Counter();qz={}
        for tag,pts in enumerate(fibres(211,c)):
            k=Counter((a%15,b%5) for a,b in pts)
            profile=tuple(k[(10*a+6*i)%15,j] for a,b in xs for i,j in ys)
            qgroups[profile]+=1; qz[profile]=tag
        for oldtag,oldpts in enumerate(fibres(31,c)):
            active={(a%3,b%3):a%5 for a,b in oldpts}
            weights=[[0 if x in active and active[x]==i else 5 if x in active else 4
                      for i,j in ys] for x in xs]
            for flat,mq in qgroups.items():
                qr=[flat[i:i+25] for i in range(0,225,25)]
                qa=[Counter() for _ in xs]; qu=[Counter() for _ in xs]
                for i in range(9):
                    for v,w in zip(qr[i],weights[i]):
                        qa[i][v]+=w; qu[i][v]+=4
                for left,mf in fgroups.items():
                    marginalsame=independent=cell_uncorrelated=True
                    cv=[];dependent_atom=None
                    for s in range(3):
                        joint=Counter(); L=Counter(); R=Counter(); U=Counter()
                        for i in range(3*s,3*s+3):
                            x=left[i]; L[x]+=100
                            for y,n in qa[i].items():
                                joint[x,y]+=n; R[y]+=n
                            U.update(qu[i])
                        N=300
                        assert sum(joint.values())==N
                        # (Counter normalizes zero entries for equality on Python >=3.10.)
                        marginalsame &= all(U[y]==R[y] for y in U.keys()|R.keys())
                        independent &= all(N*joint[x,y]==a*b for x,a in L.items() for y,b in R.items())
                        sx=sum(x*n for x,n in L.items());sy=sum(y*n for y,n in R.items())
                        cov=N*sum(x*y*n for (x,y),n in joint.items())-sx*sy
                        cv.append(cov)
                        if dependent_atom is None:
                            for x,a in L.items():
                                for y,b in R.items():
                                    if N*joint[x,y]!=a*b:
                                        dependent_atom=(s,x,y,joint[x,y],a,b)
                                        break
                                if dependent_atom:break
                        dx=N*sum(x*x*n for x,n in L.items())-sx*sx
                        dy=N*sum(y*y*n for y,n in R.items())-sy*sy
                        cell_uncorrelated &= cov==0
                        assert cov**2<=dx*dy
                        if cov:
                            chi2=sum(F(n*n,L[x]*R[y]) for (x,y),n in joint.items() if n)-1
                            assert cov**2<=chi2*dx*dy
                    if oldtag and fz[left] and qz[flat]:
                        pin=(c,oldtag,fz[left],qz[flat],tuple(cv),dependent_atom)
                        if cell_uncorrelated and not independent:
                            examples.setdefault("zero cov in every cell, dependence",pin)
                        if sum(cv)==0 and not cell_uncorrelated:
                            examples.setdefault("cancelling cell covariances",pin)
                    mult=mf*mq
                    totals["all"]+=mult
                    if marginalsame: totals["identical full conditional marginals"]+=mult
                    if independent: totals["conditional independence"]+=mult
                    if cell_uncorrelated: totals["all conditional covariances zero"]+=mult
                    if marginalsame and not independent: totals["same marginals yet dependent"]+=mult
                    if marginalsame and not cell_uncorrelated: totals["same marginals yet nonzero cell covariance"]+=mult
    assert totals["all"]==4*31*43*211
    print("full law audit, 31,43,211",dict(totals),examples)


def local_cost(p,q,r,c,old):
    """Exact projected joint zero subgroup and pure old union, in original exponents."""
    A=lcm(*(dims(i)[0] for i in old)); B=lcm(*(dims(i)[1] for i in old))
    rows=sorted((line(i,r) for i in (p,q) if lcm(*dims(i))%r==0),
                key=lambda row:-row[2])
    if not rows or (A,B)==(1,1): return F(1)
    swap=rows[0][0]%r==0
    if swap: rows=[(v,u,n) for u,v,n in rows]
    u,v,m=rows[0]; lm=(-v*pow(u,-1,m))%m
    h=1
    if len(rows)==2:
        u,v,n=rows[1]
        h=n//gcd(n,u*lm+v)
    gen=[(m,0),(lm*h,h)]
    if swap: gen=[(y,x) for x,y in gen]
    ax=(-c[0]*pow(2,-1,A))%A if A>1 else 0
    by=(-c[1]*pow(2,-1,B))%B if B>1 else 0
    C={(ax,by)};todo=[(ax,by)]
    while todo:
        x,y=todo.pop()
        for a,b in gen:
            t=((x+a)%A,(y+b)%B)
            if t not in C: C.add(t);todo.append(t)
    bits=sum(1<<(a*B+b) for a,b in C)
    return A,B,bits


@lru_cache(None)
def menu_bits(t,c):
    A=lcm(*(dims(i)[0] for i in t));B=lcm(*(dims(i)[1] for i in t))
    groups=[]
    for p in t:
        arr=[0]*p
        for a,b in xy(A,B):
            z=(3**c[0]*pow(9,a,p)+5**c[1]*pow(25,b,p))%p
            arr[z]|=1<<(a*B+b)
        groups.append(tuple(arr))
    return groups


@lru_cache(None)
def best_menu(t,c,A,B,C):
    N=A*B; L=C.bit_count(); groups=menu_bits(t,c)
    # Suppress repeated sets (including zero/not selected), retain a genuine label or omission.
    items=[{m:z for z,m in enumerate(G)} | {0:-1} for G in groups]
    best=F(1); labels=(-1,)*len(t)
    for options in product(*(d.items() for d in items)):
        bits=0
        for val,z in options: bits|=val
        n=bits.bit_count(); h=(bits&C).bit_count()
        if n*4<=N: a,b=(L-h)*N, L*(N-n)
        else: a,b=4*n*L-h*N,3*n*L
        if a*best.denominator>b*best.numerator:
            best=F(a,b); labels=tuple(z for val,z in options)
    return best,labels


def last_block_cert():
    """Recover short lower certificates, confined to the published nine-element R.
    No search for an optimal order, no full all-pair replay."""
    R={3,5,7,11,13,17,19,29,37}
    opts=defaultdict(list)
    for p in kit["primes_upto"](10**7):
        if p<=3 or p%4!=3: continue
        n=(p-1)//2
        k=prod(fresh(n,r) for r in R)
        if k<810 or pow(9,k,p)!=1 or pow(25,k,p)!=1:continue
        M=lcm(*dims(p))
        if M>=810:opts[p]=factors(M)
    def signature(p,d):
        out=[]
        for s,a in factors(d).items():
            u,v,_=line(p,s);n=s**a
            if u%s: out.append((1,(v*pow(u,-1,n))%n))
            else: out.append(((u*pow(v,-1,n))%n,1))
        return tuple(out)
    def divisors(Fs):
        ds=[1]
        for s,a in Fs.items(): ds=[d*s**j for d in ds for j in range(a+1)]
        return ds
    menu={3:(7,19,163),5:(11,251),11:(23,67)}
    achieved={}
    threshold=F(24523296875,12778944)
    for r in sorted(R-{29}):
        buckets=defaultdict(list)
        for p,fs in opts.items():
            if r not in fs:continue
            for d in divisors({s:a for s,a in fs.items() if s!=r}):
                if d>=810 and d//min(factors(d))<810:
                    buckets[d,signature(p,d)].append(p)
        candidates=set()
        for group in buckets.values():
            if len(group)>1: candidates.update(combinations(group,2))
        ranked=[]
        for p,q in candidates:
            G=gamma(p,q,r)
            commonlast=(set(opts[p])|set(opts[q]))-{r}
            potential=G*F(4,3)**len(commonlast&menu.keys())
            if potential>=threshold:
                ranked.append((G,potential,p,q))
        ranked.sort(reverse=True)
        for G,potential,p,q in ranked:
            for c in classes:
                if any(sign(3**c[0]*5**c[1],i)!=-1 for i in (p,q)):continue
                val=G;used=[]
                for s,t in menu.items():
                    if val>=threshold: break
                    if s==r or (s not in opts[p] and s not in opts[q]):continue
                    A,B,C=local_cost(p,q,s,c,t)
                    gain,zs=best_menu(t,c,A,B,C)
                    val*=gain
                    used.extend((i,z) for i,z in zip(t,zs) if z>=0)
                if val>=threshold:
                    achieved[r]=(p,q,c,G,used,val)
                    print("restricted-R lower witness",r,achieved[r],flush=True)
                    break
            if r in achieved:break
        assert r in achieved,r
    # The ninth row uses the supplied, directly checked r=29 bottleneck.
    pure_history()
    print("all nine lower rows certified for (19) and (20)")


def grouped_d1(limit=10**7):
    """Contribution of D=1 edges to the edgewise envelope, by support expansion.
    Integer inclusion-exclusion on grouped endpoint masses. No full-pool pair loop.
    """
    from array import array
    primes=kit["primes_upto"](limit)
    spf=array("H",[0])*(limit//2+1)
    for r in primes:
        if r*r>limit//2: break
        for k in range(r*r,limit//2+1,r):
            if not spf[k]: spf[k]=r
    rounds=defaultdict(list)
    Q=2**96; scale=2**14
    for p in primes:
        if p<=3 or p%4!=3:continue
        n=(p-1)//2; fs=[]
        while n>1:
            r=spf[n] or n;fs.append(r)
            while n%r==0:n//=r
        h=g=(p-1)//2
        for r in fs:
            while h%r==0 and pow(9,h//r,p)==1:h//=r
            while g%r==0 and pow(25,g//r,p)==1:g//=r
        labels=tuple((r,int(h%r==0)+2*int(g%r==0)) for r in fs if h%r==0 or g%r==0)
        ell=labels[-1][0]; labels=labels[:-1]
        rounds[ell].append((p,h,g,labels))
    grand=[0]*9
    direct=[0]*9
    for ell,pr in rounds.items():
        if len(pr)<2:continue
        sums=defaultdict(dict)
        local=[0]*9; records=[]
        for p,h,g,lab in pr:
            assert len(lab)<=7
            ii=prod(4 if r<=31 else 2 for r,mask in lab)
            ij=prod(3 if r<=31 else 1 for r,mask in lab)
            assert ii<=128*ij
            volume=h*g
            c3,c5=sign(3,p),sign(5,p)
            def ceiling(a,b):return (a+b-1)//b
            caps={}
            for xi in (-1,1):
                s=min(nonzero_bound(h,g,xi)[1],(p+1-4*(xi==-1))//4)
                caps[xi]=max(s,gcd(h,g) if xi==-1 else 0)
            ss=[caps[xi] for xi in (1,c5,c3,c3*c5)]
            w=[1]+[ceiling(Q*s,volume) for s in ss]+[ceiling(Q*s*ii,volume*ij) for s in ss]
            if limit<=5000:records.append((dict(lab),w))
            if not lab:
                for i,x in enumerate(w):local[i]-=scale*x*x
            for k in range(len(lab)+1):
                for chunk in combinations(lab,k):
                    support=tuple(j for j,_ in chunk)
                    key=tuple(mask for _,mask in chunk)
                    bucket=sums[support]
                    V=bucket.get(key)
                    if V is None: bucket[key]=w[:]
                    else:
                        for i,x in enumerate(w):V[i]+=x
        for support,patterns in sums.items():
            signum=(-1)**len(support)
            items=list(patterns.items())
            for i,(a,u) in enumerate(items):
                for j in range(i+1):
                    b,v=items[j]; exponent=0
                    for r,x,y in zip(support,a,b):
                        if x&y==0:exponent+=2 if r<=31 else 1
                    coeff=(1 if i==j else 2)*signum
                    if exponent==0:
                        for k in range(5):local[k]+=coeff*scale*u[k]*v[k]
                    weighted=coeff*(scale>>exponent)
                    for k in range(5,9):local[k]+=weighted*u[k]*v[k]
        for i in range(9):
            assert local[i]%2==0
            grand[i]+=local[i]//2
        if limit<=5000:
            for (a,u),(b,v) in combinations(records,2):
                overlap=a.keys()&b.keys()
                if any(a[r]&b[r] for r in overlap):continue
                for k in range(5):direct[k]+=scale*u[k]*v[k]
                coef=scale
                for r in overlap:coef=coef//4*3 if r<=31 else coef//2
                for k in range(5,9):direct[k]+=coef*u[k]*v[k]
    if limit<=5000: assert grand==direct
    assert grand[0]%scale==0
    count=grand[0]//scale
    if limit==10**7:assert count==14365031
    # Rigorous outward endpoints for the sum of the exact envelope, not the true sum.
    denom=scale*Q**2
    error=F(count*(256*Q+1),Q**2)
    for mode,start in [("Haar",1),("actual envelope",5)]:
        pairs=[]
        for k in range(start,start+4):
            upper=F(grand[k],denom); lower=upper-error
            pairs.append((int((lower*10**15)//1),int((upper*10**15)//1+1)))
        print("D=1 grouped budget",limit,count,mode,"15-place envelope bins",pairs,flush=True)


def zero_features(limit=10**7, swap=False, rank=None):
    """Grouped zero/zero contribution and Gamma histogram; no all-pair traversal.
    Presence and projective-direction features are expanded separately for each r.
    """
    from array import array
    primes=kit["primes_upto"](limit)
    spf=array("H",[0])*(limit//2+1)
    for r in primes:
        if r*r>limit//2: break
        for x in range(r*r,limit//2+1,r):
            if not spf[x]: spf[x]=r
    def factor_spf(n):
        res={}
        while n>1:
            r=spf[n] or n;a=0
            while n%r==0:n//=r;a+=1
            res[r]=a
        return res
    pool=defaultdict(list)
    for p in primes:
        if p<=3 or p%4!=3: continue
        c3,c5=sign(3,p),sign(5,p)
        parity=[i for i,s in enumerate((c5,c3,c3*c5)) if s==-1]
        if not parity:continue
        M=(p-1)//2
        for r in factor_spf(M):
            while M%r==0 and pow(9,M//r,p)==pow(25,M//r,p)==1:M//=r
        fs=factor_spf(M)
        ell=max(fs,key=lambda r: (41 if r==37 else 37 if r==41 else r)) if swap else max(fs)
        if rank is not None:ell=max(fs,key=rank.__getitem__)
        del fs[ell]
        pool[ell].append((p,M,fs,parity))
    Q=2**112;scale=2**14
    A=[0]*3;H=[0]*3;counts=defaultdict(lambda:[0]*3)
    directH=[0]*3;directA=[0]*3
    terms=0
    for ell,records in pool.items():
        if len(records)<2:continue
        groups={};raw=[]
        for p,M,fs,parity in records:
            ii=prod(4 if r<=31 else 2 for r in fs)
            ij=prod(3 if r<=31 else 1 for r in fs)
            ah=(Q+M-1)//M;den=M*ij
            aa=(Q*ii+den-1)//den
            assert aa<=Q and len(fs)<=7
            if limit<=883:raw.append((p,fs,parity,ah,aa))
            # A feature stores (signature, d, Haar coefficient, actual numerator,
            # binary denominator exponent); the latter choices depend only on the signature.
            features=[((),1,1,1,0)]
            for r,a in fs.items():
                exp=2 if r<=31 else 1; denr=1<<exp
                n=r**a
                u,v=pow(9,M//n,p),pow(25,M//n,p)
                selfx=pow(u,n//r,p)!=1
                lg=log_in_group(u,v,p,n) if selfx else log_in_group(v,u,p,n)
                save=features[:]
                features.extend((t+((r,0,0,0),),d,0,-ac,e+exp) for t,d,hc,ac,e in save)
                nr=1
                for j in range(1,a+1):
                    phi=nr*(r-1);nr*=r
                    lab=(r,j,int(selfx),(-lg)%nr)
                    features.extend((t+(lab,),d*nr,hc*phi,ac*phi*(denr-1),e+exp)
                                    for t,d,hc,ac,e in save)
            terms+=len(features)
            for key,d,hc,ac,e in features:
                state=groups.get(key)
                if state is None:
                    state=[0]*9;groups[key]=state
                wgt=ac*(scale>>e)
                for k in parity:
                    if hc:
                        H[k]+=hc*ah*state[k]
                        counts[d][k]+=state[k+6]
                        state[k]+=ah;state[k+6]+=1
                    A[k]+=wgt*aa*state[k+3]
                    state[k+3]+=aa
        if limit<=883:
            for l,r in combinations(raw,2):
                G=gamma(l[0],r[0],ell);cf=scale
                for s in l[1].keys()&r[1].keys():cf=cf//4*3 if s<=31 else cf//2
                for i in set(l[2])&set(r[2]):
                    directH[i]+=G*l[3]*r[3]
                    directA[i]+=cf*G*l[4]*r[4]
    if limit<=883: assert H==directH and A==directA
    both=counts[1][:]
    for d in sorted(counts,reverse=True):
        if d==1:continue
        if not any(counts[d]):continue
        fs=factor_spf(d);lower=[1]
        for r,a in fs.items(): lower=[u*r**j for u in lower for j in range(a+1)]
        for m in lower:
            if m<d:
                for k,v in enumerate(counts[d]):counts[m][k]-=v
    peaks=[max(d for d,ns in counts.items() if ns[k]>0) for k in range(3)]
    ampl=[both[k]-counts[1][k] for k in range(3)]
    uniq=[counts[d][k] for k,d in enumerate(peaks)]
    print("projective features",limit,"swap",swap,terms,"eligible pairs",both,"Gamma>1",ampl,"peaks",peaks,"multiplicity",uniq)
    if limit==10**7 and swap: assert peaks==[1519,2635,2635]
    if limit==10**7 and not swap and rank is None:
        assert both==[5218984,9339301,6862560] and ampl==[458697,2262890,855346]
        assert peaks==[1519,3219,3219] and uniq==[1,1,1]
    for mode,vals,denom in [("H",H,Q*Q),("IH",A,scale*Q*Q)]:
        bins=[]
        for i,v in enumerate(vals):
            upper=F(v,denom)
            # Pair kernel <= Gamma <= limit/2, endpoint values <=1.
            lower=upper-F(both[i]*(limit//2)*(2*Q+1),Q*Q)
            bins.append((int((lower*10**15)//1),int((upper*10**15)//1+1)))
        print("zero/zero",mode,"15-place bins",bins,flush=True)


def singular_cells():
    # C has 81 elements. Any two one-cell supports attain 1/P(C=u).
    single={}
    for p in (5167,19927):
        h,g=dims(p)
        sets=[set() for _ in range(p)]
        X=[pow(9,a,p) for a in range(h)]
        Y=[pow(25,b,p) for b in range(g)]
        for a,x in enumerate(X):
            for b,y in enumerate(Y):sets[(x+y)%p].add((a%9,b%9))
        s={next(iter(row)):z for z,row in enumerate(sets) if z>0 and len(row)==1}
        single[p]=s
        print("one-cell fixed nonzero targets, prime, number of labels, cells",p,
              sum(len(S)==1 for S in sets[1:]),len(s))
    common=single[5167].keys()&single[19927].keys()
    print("common singleton-support cells",len(common))
    assert len(common)==81
    # A fixed schedule can be treated without division at zero-mass bad cells.
    for z7 in range(7):
        bad=set(native(7,(0,0),z7)); alpha=F(len(bad),9)
        for d in (F(1,5),F(2,9),F(1,4)):
            P={(a,b):kweight(alpha,d,(a%3,b%3) in bad)/81 for a,b in common}
            u=min((x for x in common if P[x]),key=lambda t:P[t])
            assert 1/P[u]>=1
            if z7==5:
                print("z7=5, delta, maximum positive-marginal ratio, cell, labels",
                      d,1/P[u],u,single[5167][u],single[19927][u])


def sharp_candidates():
    """Global extremum of (15), by large-gcd collision buckets, without all-pair traversal."""
    from array import array
    limit=10**7
    primes=kit["primes_upto"](limit)
    spf=array("H",[0])*(limit//2+1)
    for r in primes:
        if r*r>limit//2: break
        for x in range(r*r,limit//2+1,r):
            if not spf[x]:spf[x]=r
    def fs(n):
        ff={}
        while n>1:
            r=spf[n] or n;a=0
            while n%r==0:n//=r;a+=1
            ff[r]=a
        return ff
    rounds=defaultdict(list)
    for p in primes:
        if p<=3 or p%4!=3:continue
        M=(p-1)//2; fac=fs(M); h=g=M
        for r in fac:
            while h%r==0 and pow(9,h//r,p)==1: h//=r
            while g%r==0 and pow(25,g//r,p)==1: g//=r
        support=tuple(r for r in fac if h%r==0 or g%r==0)
        e=support[-1];J=support[:-1];I=prod(F(4,3) if r<=31 else F(2) for r in J)
        rounds[e].append((p,h,g,h//fresh(h,e),g//fresh(g,e),J,I))
    seedsH=[F(41992991595,169)]*2+[F(41991810615,169)]*2
    seedsP=[F(5994802688000,4563)]*2+[F(1998234112000,1521)]*2
    seenH=[set() for _ in classes]; seenP=[set() for _ in classes]
    count=0; survivors=0
    for ell,arr in rounds.items():
        if len(arr)<2:continue
        hi=sorted((s[-1] for s in arr),reverse=True)
        lower=min(min(seedsH),min(seedsP)/(hi[0]*hi[1])**2)
        # Include an extra integer below the threshold, so ties cannot be missed.
        cutoff=max(1,isqrt(lower.numerator//lower.denominator))
        buckets=defaultdict(list);pairs=set()
        for i,(p,h,g,m,n,J,I) in enumerate(arr):
            for axis,ax in enumerate((m,n)):
                if ax<cutoff:continue
                fac=fs(ax);divs=[(1,ax+1)]
                for r,a in fac.items():
                    divs += [(d*r**j,min(lo,r)) for d,lo in divs for j in range(1,a+1)]
                for d,lo in divs:
                    if d>=cutoff and (d==1 or d//lo<cutoff):
                        key=axis,d
                        pairs.update((j,i) for j in buckets[key]);buckets[key].append(i)
        count+=len(pairs)
        for i,j in pairs:
            p,h,g,m,n,J,I=arr[i]
            q,hq,gq,mq,nq,K,II=arr[j]
            da,db=gcd(m,mq),gcd(n,nq)
            cap=prod(F(4,3) if r<=31 else F(2) for r in set(J)|set(K))
            raw=max(da,db)
            if raw**2<min(seedsH) and (raw*cap)**2<min(seedsP):continue
            survivors+=1
            def local(r,h,g,c):
                xi=sign(3**c[0]*5**c[1],r)
                C,b=nonzero_bound(h//da,g//db,xi)
                s=min(nonzero_bound(h,g,xi)[1],(r+1-4*(xi==-1))//4)
                return b,s,min(s*b,s+C)
            for ix,c in enumerate(classes):
                b,s,E=local(p,h,g,c); bq,sq,Eq=local(q,hq,gq,c)
                val=F(da*db,min(h,g)*min(hq,gq))**2*min((s*bq)**2,(sq*b)**2,E*Eq,(s*sq)**2)
                assert val<=seedsH[ix] and val*cap**2<=seedsP[ix]
                if val==seedsH[ix]:seenH[ix].add((p,q))
                if val*cap**2==seedsP[ix]:seenP[ix].add((p,q))
    assert seenH==[{(2558791,7676371)}]*4 and seenP==[{(1433251,4299751)}]*4
    print("(15) threshold audit candidate pairs, refined pairs, extrema",count,survivors,seenH,seenP)


def mixed_stress_lines():
    """All old tags for mixed and zero-zero columns only; use a line contraction.
    Curved/curved stress optimization is outside this routine.
    """
    from array import array
    p,q=5543119,6598951
    hp,_=dims(p);hq,_=dims(q);d=3219;lam=2296
    ix=list(xy(9,9))
    expected=[
        (F(901113984,750630335),F(96831812,88572805),F(7039953,1820),F(65564,11),3),
        (F(2197504,1649737),F(146400120,128931139),F(4292),F(9657),804)]
    for c,ref in zip(((1,0),(1,1)),expected):
        def scan(i):
            n=dims(i)[0];lg=array("i",[-1])*i;y=5**c[1]
            for b in range(n):lg[y]=b;y=25*y%i
            off=lg[(-3**c[0])%i];assert off>=0
            w0=off%d
            vec={t:Counter() for t in (-1,0,1)}
            good={t:Counter() for t in vec}
            x=3**c[0]
            for a in range(n):
                for t in vec:
                    b=lg[(t-x)%i]
                    if b<0:continue
                    k=(a%9,b%9) if i==p else (a%3,b%3)
                    vec[t][k]+=1
                    if (b-lam*a)%d==w0:good[t][k]+=1
                x=9*x%i
            assert vec[0]==good[0]
            return vec,good,off
        P,PG,po=scan(p);Q,QG,qo=scan(q)
        assert po%d==qo%d and (hp//d)%3==0
        candidates=[]
        # Store each linear form over w only once, retaining integer coefficients.
        forms=[];lookup={}
        def form(v):
            key=tuple(v)
            if key not in lookup:lookup[key]=len(forms);forms.append(key)
            return lookup[key]
        for s,t in [(0,0),(-1,0),(1,0),(0,-1),(0,1)]:
            for u in range(9 if s else 1):
                for v in range(3 if t else 1):
                    fp=form([P[s][(a-u)%9,(b-4*u)%9] for a,b in ix])
                    fq=form([Q[t][(a-v)%3,(b-v)%3] for a,b in ix])
                    if not t:
                        j=form([(hq//d)*PG[s][(a-u)%9,(b-4*u)%9] for a,b in ix])
                    else:
                        Qrow=Counter()
                        for (e,f),num in QG[t].items():Qrow[(e+v)%3]+=num
                        j=form([hp//(3*d)*Qrow[a%3] if (b-4*a-po)%9==0 else 0 for a,b in ix])
                    sz=sum(P[s].values())*sum(Q[t].values())
                    candidates.append((s,t,u,v,fp,fq,j,sz))
        bits=[]
        for R in (7,19,163):
            masks=[[0]*81 for _ in range(R)]
            for a,b in xy(81,27):
                z=(3**c[0]*pow(9,a,R)+5**c[1]*pow(25,b,R))%R
                masks[z][a%9*9+b%9]|=1<<((a//9)*3+b//9)
            bits.append(masks)
        Fsum=[sum(row) for row in forms]
        seen={};maxima=[(0,1,None) for i in range(4)];nzero=0
        for z7,b7 in enumerate(bits[0]):
            for z19,b19 in enumerate(bits[1]):
                both=[x|y for x,y in zip(b7,b19)]
                for z163,b163 in enumerate(bits[2]):
                    b=bytes((x|y).bit_count() for x,y in zip(both,b163))
                    if b in seen:
                        if seen[b]:nzero+=1
                        continue
                    K=sum(b)
                    if 4*K<=2187: aa,den=27*2187,27*(2187-K)
                    else:aa,den=108*K,81*K
                    vals=[aa*sm-2187*sum(x*y for x,y in zip(b,row)) for row,sm in zip(forms,Fsum)]
                    zeq=False
                    for s,t,u,v,ifp,ifq,ij,sz in candidates:
                        x=vals[ifp];y=vals[ifq];n=vals[ij]
                        assert min(n,x,y)>=0
                        offset=2*int(s==t==0)
                        pairs=[(d*d*n,den*sz),(9*d*d*den*n,x*y)]
                        for k,(nn,dd) in enumerate(pairs,offset):
                            if dd==0:
                                assert nn==0;continue
                            assert nn*ref[k].denominator<=dd*ref[k].numerator
                            best=maxima[k]
                            if nn*best[1]>best[0]*dd:
                                maxima[k]=(nn,dd,(z7,z19,z163,s,t,u,v))
                        if offset==2:zeq=(pairs[0][0]*ref[2].denominator==pairs[0][1]*ref[2].numerator)
                    seen[b]=zeq;nzero+=zeq
        results=[F(n,k) for n,k,w in maxima]
        assert tuple(results)==ref[:4] and nzero==ref[4],(results,nzero,ref)
        print("line-contracted all mixed/00",c,results,"attaining old zero histories",nzero,
              "witnesses",[w for n,k,w in maxima],flush=True)


def prefix_ancestry():
    """Four published prefix cutoffs, grouped by lower support; count disjointness combinatorially."""
    from array import array
    limit=10**7
    primes=kit["primes_upto"](limit)
    spf=array("H",[0])*(limit//2+1)
    for r in primes:
        if r*r>limit//2:break
        for x in range(r*r,limit//2+1,r):
            if not spf[x]:spf[x]=r
    groups=defaultdict(Counter);parents=defaultdict(set)
    for p in primes:
        if p<=3 or p%4!=3:continue
        n=(p-1)//2;M=n;sup=[]
        while n>1:
            r=spf[n] or n
            while n%r==0:n//=r
            while M%r==0 and pow(9,M//r,p)==pow(25,M//r,p)==1:M//=r
            if M%r==0:sup.append(r)
        ell=sup[-1];J=tuple(sup[:-1])
        groups[ell][J]+=1;parents[ell].update(J)
    vertices=sorted(set(parents).union(*(v for v in parents.values())))
    wanted={0:(63830,0,13864730,12768154),7:(2966897,0,21011240,2718577),
            31:(14578458,0,11597480,520776),97:(23305538,0,3315436,75740)}
    choose=lambda n:n*(n-1)//2
    for b,expected in wanted.items():
        src={}
        for v in vertices:
            if v<=b:continue
            incoming=[src[a] for a in parents[v] if a>b]
            src[v]=frozenset().union(*incoming) if incoming else frozenset([v])
        ans=[0]*4
        for ell,rows in groups.items():
            n=sum(rows.values())
            if n<2:continue
            sources=Counter();bins=Counter();nr=0
            for J,mul in rows.items():
                rest=tuple(r for r in J if r>b)
                if not rest: continue
                nr+=mul
                sources[frozenset().union(*(src[r] for r in rest))]+=mul
                for d in range(len(rest)+1):
                    for S in combinations(rest,d):bins[S]+=mul
            disj=sum((-1)**len(S)*choose(mul) for S,mul in bins.items())
            # Distinct source signatures only; identical nonempty signatures always intersect.
            srcdis=0
            keys=list(sources)
            if keys and not frozenset.intersection(*keys):
                srcdis=sum(sources[x]*sources[y] for i,x in enumerate(keys) for y in keys[:i] if x.isdisjoint(y))
            for i,v in enumerate((choose(n)-choose(nr),srcdis,disj-srcdis,choose(nr)-disj)):ans[i]+=v
        assert tuple(ans)==expected,(b,ans)
        print("ancestry after prefix",b,"four categories",ans,flush=True)


def direct_phase_audit():
    """All 3,219 relative phases of the winning sign sector against literal unrotated
    q power tables. Three *literal* p labels share exactly the same K_p. NumPy is
    used only for integer indexing and summation; no FFT or floating arithmetic.
    """
    import numpy as np
    from array import array
    p,q=5543119,6598951;d=3219;step=d+1
    hp,_=dims(p);hq,_=dims(q)
    c=(0,0);zs=(6,15,103)
    C=one_sign_certificate(only_table=True)
    A,B,D=oldlaw(dict(zip((7,19,163),zs)),c,{})
    w=Counter()
    for (a,b),v in D.items():w[a%9,b%9]+=v*F(81,A*B)
    den=lcm(*(v.denominator for v in w.values()))
    w={k:int(x*den) for k,x in w.items()}
    assert max(w.values())*(hp//d)<2**31
    # Each grid has a dedicated zero-valued sentinel at the start of EVERY row.
    # Non-residues have lookup value 0 and therefore contribute zero to every grid.
    grids=np.zeros((4,d*step),dtype=np.int32)
    log=array("i",[-1])*p;y=1
    for b in range(hp):log[y]=b;y=25*y%p
    totals=[]
    for t in range(3):
        z=5542390*pow(9,t*d,p)%p;npnt=0;x=1
        freq=np.zeros(d*step,dtype=np.int32)
        for a in range(hp):
            b=log[(z-x)%p];x=9*x%p
            if b<0:continue
            slot=(a%d)*step+(b%d)+1
            freq[slot]+=1;grids[1+t,slot]+=w[a%9,b%9];npnt+=1
        if t==0:grids[0]=freq
        else:assert np.array_equal(freq,grids[0])
        totals.append(npnt)
    del log,freq
    assert len(set(totals))==1
    xs=np.empty(hq,dtype=np.int32);x=1
    for a in range(hq):xs[a]=x;x=9*x%q
    qlog=np.zeros(q,dtype=np.int32);y=1
    for b in range(hq):qlog[y]=b%d+1;y=25*y%q
    rowbase=(np.arange(hq,dtype=np.int32)%d)*step
    expected=[[sum(w[(a+3+t*d)%9,(b+4*(3+t*d))%9]*C[a*9+b][j] for a,b in xy(9,9))
               for j in range(d)] for t in range(3)]
    raw=[sum(v) for v in zip(*C)]
    shape=np.empty((len(xs),),dtype=np.int32); indices=np.empty_like(shape)
    yy=1;samed=0;alldiff=0;best=(-1,None);start=time.perf_counter()
    for j in range(d):
        # Negative subscript implements reduction modulo q exactly because -q<yy-x<q.
        np.subtract(yy,xs,out=shape)
        indices[:]=qlog[shape]
        np.add(rowbase,indices,out=indices)
        got=tuple(int(row[indices].sum(dtype=np.int64)) for row in grids)
        k=(j-3)%d
        assert got==(raw[k],*(e[k] for e in expected)),(j,yy,got,k)
        delta=max(got[1:])-min(got[1:])
        samed+=int(delta==0);alldiff+=int(len(set(got[1:]))==3)
        if delta>best[0]:best=(delta,(j,yy,got))
        yy=9*yy%q
        if (j+1)%400==0:
            print("literal all-phase crosscheck",j+1,"/",d,"elapsed",round(time.perf_counter()-start,2),flush=True)
    print("literal independent comparisons",d,3*d,"max private difference / scaled unit",best,
          "density denominator",den,"equal / all-distinct",samed,alldiff,flush=True)


def more_mixed_and_zero():
    ps=kit["inert_primes"](7,5000); qs=[q for q in ps if q<=503]
    bins=Counter(); examples=[]
    for q in qs:
        h,g=dims(q)
        if h==g==(q-1)//2:continue
        ell=max(factors(h*g)); v=sizes(q,ell)
        for p in ps:
            if p==q or max(factors(prod(dims(p))))!=ell: continue
            c=next((c for c in classes if all(sign(3**c[0]*5**c[1],r)==-1 for r in (p,q))),None)
            if c is None:continue
            u=sizes(p,ell); da,db=gcd(u[0],v[0]),gcd(u[1],v[1])
            k=gcd(dims(p)[0]//da,dims(p)[1]//db)
            B=da*db*k//gcd(*dims(p))
            if B==1:continue
            G=gamma(p,q,ell)
            C={(a%da,b%db) for a,b in native(p,c,0)}
            sets=fibres(q,c)
            diffs=[B*sum((a%da,b%db) in C for a,b in pts)-len(pts) for pts in sets[1:]]
            assert max(diffs)>0
            detect=sum(len(pts)%B for pts in sets[1:])>gcd(h,g)*(G-1)
            if not detect:examples.append((p,q))
            bins["all"]+=1;bins["separated"]+=int(B>G);bins["detected"]+=detect
    print("bounded non-full mixed scan",dict(bins),"unflagged by combined residues",examples)
    assert (bins["all"],bins["separated"],bins["detected"])==(52,36,49)
    npairs=0
    for p,q in combinations([p for p in ps if p<=883],2):
        ell=max(factors(prod(dims(p))))
        if max(factors(prod(dims(q))))!=ell:continue
        u,v=sizes(p,ell),sizes(q,ell)
        ga,gb=gcd(u[0],v[0]),gcd(u[1],v[1])
        G=gamma(p,q,ell)
        for c in classes:
            P=Counter((a%ga,b%gb) for a,b in native(p,c,0))
            Q=Counter((a%ga,b%gb) for a,b in native(q,c,0))
            assert ga*gb*sum(n*Q[i] for i,n in P.items())==G*sum(P.values())*sum(Q.values())
            npairs+=1
    assert npairs==404
    old=[7,19,163,487,1459,39367]
    current=(151,271);c=(1,0);r=3
    def density(primes):
        if not primes:return F(1)
        rows=sorted((line(i,r) for i in primes),key=lambda t:-t[2])
        if rows[0][0]%r==0:rows=[(v,u,n) for u,v,n in rows]
        u,v,m=rows[0]; l=-v*pow(u,-1,m)%m
        h=lcm(*(n//gcd(n,u*l+v) for u,v,n in rows[1:]))
        return F(1,m*h)
    C=density(current)
    for delta in (F(1,4),F(1,2)):
        peak=(F(0),())
        for n in range(64):
            subset=[p for j,p in enumerate(old) if n&(1<<j)]
            alpha=F(0); beta=F(0)
            for k in range(1,len(subset)+1):
                for S in combinations(subset,k):
                    s=(-1)**(k+1);alpha+=s*density(S);beta+=s*density(current+S)/C
            ratio=(1-beta)/(1-alpha) if alpha<=delta else (1-delta*beta/alpha)/(1-delta)
            if ratio>peak[0]:peak=(ratio,tuple(subset))
        print("zero 64 subsets, current 151/271, c10, delta and max",delta,peak)
        if delta==F(1,2):assert peak[0]==F(19683,17144)


def mixed_full_class():
    """Full-square right-prime census, grouped first-disagreement test for B=Gamma."""
    from array import array
    limit=10**7
    primes=kit["primes_upto"](limit);spf=array("H",[0])*(limit//2+1)
    for r in primes:
        if r*r>limit//2: break
        for v in range(r*r,limit//2+1,r):
            if not spf[v]:spf[v]=r
    def factors1(n):
        out={}
        while n>1:
            r=spf[n] or n;a=0
            while n%r==0:n//=r;a+=1
            out[r]=a
        return out
    rounds=defaultdict(list)
    for p in primes:
        if p<=3 or p%4!=3:continue
        n=(p-1)//2
        h=g=n
        for r in factors1(n):
            while h%r==0 and pow(9,h//r,p)==1:h//=r
            while g%r==0 and pow(25,g//r,p)==1:g//=r
        M=lcm(h,g); fs=factors1(M);ell=max(fs);del fs[ell]
        c3,c5=sign(3,p),sign(5,p)
        rounds[ell].append((p,M,fs,(c5,c3,c3*c5),h==g==n))
    outcome=[[0]*4 for _ in range(3)]
    for ell,arr in rounds.items():
        if len(arr)<2 or not any(row[-1] for row in arr):continue
        per=[[0]*7 for _ in range(3)]
        bins={};pres=defaultdict(lambda:[[0,0,0] for _ in range(3)])
        for p,M,fs,sgn,full in arr:
            # Record left and right endpoint counts. Exclude identical endpoints later.
            # First-order presence signatures yield B=1.
            codes=[((),1)]
            for r in fs:
                codes += [(t+(r,),-s) for t,s in codes]
            for t,s in codes:
                cell=pres[t]
                for k in range(3):
                    cell[k][0]+=sgn[k]==-1
                    cell[k][1]+=full and sgn[k]==-1
                    cell[k][2]+=full and sgn[k]==1
            for k in range(3):
                if sgn[k]==-1 and full:
                    per[k][4]+=1   # all self
                    per[k][5]+=not fs # self with B=1
            align=[((),1)]
            for r,a in fs.items():
                n=r**a;u,v=pow(9,M//n,p),pow(25,M//n,p)
                ax=pow(u,n//r,p)!=1
                lg=log_in_group(u,v,p,n) if ax else log_in_group(v,u,p,n)
                old=align[:];prev=1
                for j in range(1,a+1):
                    nr=prev*r
                    # Alignment at level zero is vacuous, even with different unit axes.
                    neg=(r,j,0,0,0) if j==1 else (r,j,0,int(ax),(-lg)%prev)
                    pos=(r,j,1,int(ax),(-lg)%nr)
                    align.extend((t+(neg,),-sg) for t,sg in old)
                    align.extend((t+(pos,),sg) for t,sg in old)
                    prev=nr
            for t,s in align:
                if t not in bins:bins[t]=[s,0,0,0,0,0,0]
                v=bins[t]
                for k in range(3):
                    if sgn[k]==-1:
                        v[1+k]+=1;v[4+k]+=full
        base=pres[()]
        for t,cell in pres.items():
            s=(-1)**len(t)
            for k,(l,rr,ss) in enumerate(cell):
                per[k][0]+=s*l*rr;per[k][1]+=s*l*ss
        for s,*v in bins.values():
            for k in range(3):per[k][2]+=s*v[k]*v[k+3]
        for k,(zopp,zsame,aligned,_,allself,emptyself,_) in enumerate(per):
            l,op,sa=base[k]
            a=zopp-emptyself
            eq=aligned-allself-a
            un=l*op-allself-eq-a
            same=l*sa-zsame
            for j,x in enumerate((a,eq,un,same)):outcome[k][j]+=x
    print("mixed full-square directed counts [B=1, B=Gamma>1, B>Gamma, same sign B>1]",outcome)
    assert outcome==[[3969490,283382,1598323,1899080],
                     [325273,1016681,4724244,1930389],
                     [4296440,280707,2013331,2923881]]


def three_old_rounds():
    """Exactly three nonempty old blocks. Verify the chronological inequality on
    the entire schedule box by multiaffine endpoint checks. Current labels fixed."""
    c=(0,1); p,q=19531,519499
    pp=native(p,c,8720);qq=native(q,c,307087)
    assert pp==[(10,6)]
    h,g=dims(p);hq,gq=dims(q); da,db=21,7
    comp=[(a,b) for a,b in qq if a%da==10%da and b%db==6]
    assert comp==[(10,6),(41653,20)]
    # For a compatible pair, a5 is pinned by p, all read 3- and 7-digits used by
    # the EARLIER primes can be obtained from q. The unused higher digits lift uniformly.
    def atom(a,b):
        return ((a%3,b%3),10%5,(a%7,b%7))
    jointatoms=[atom(a,b) for a,b in comp]
    # A parent kernel density is piecewise affine in kappa. Use delta only to index knots.
    def knots(alphas):
        return sorted({F(0),F(1,2)}|{v for v in alphas if v<=F(1,2)})
    def old7(z):
        pts=set(fibres(7,c)[z]);alpha=F(len(pts),9)
        return alpha,pts
    def old31(z):
        pts=fibres(31,c)[z]
        return {(a%3,b%3):a%5 for a,b in pts}
    def old43(z):
        cells=defaultdict(set)
        for a,b in fibres(43,c)[z]:cells[a%3,b%3].add((a%7,b%7))
        return cells
    def kernel3(params,a):
        alpha,pts=params
        return alpha,a[0] in pts
    def kernel5(params,a):
        x,y,t=a
        return (F(1,5),params[x]==y) if x in params else (F(0),False)
    def kernel7(params,a):
        x,y,t=a;hit=params[x]
        return F(len(hit),49),t in hit
    def samples(kern,params,states):
        pairs=[kern(params,a) for a in states]
        return [(d,tuple(kweight(alpha,d,bad) for alpha,bad in pairs))
                for d in knots([alpha for alpha,bad in pairs])]
    ks3=[samples(kernel3,old7(z),jointatoms) for z in range(7)]
    ks5=[samples(kernel5,old31(z),jointatoms) for z in range(31)]
    ks7=[samples(kernel7,old43(z),jointatoms) for z in range(43)]
    nvertices=0; best=(F(0),())
    # Only the two fixed joint atoms affect the absolute joint; branches of probability
    # zero can harmlessly be evaluated at their specified kernel.
    for z3,ss3 in enumerate(ks3):
        for z5,ss5 in enumerate(ks5):
            for z7,ss7 in enumerate(ks7):
                for d3,w3 in ss3:
                    for d5,w5 in ss5:
                        a,b=w3[0]*w5[0],w3[1]*w5[1]
                        cap=2/((1-d3)*(1-d5))
                        for d7,w7 in ss7:
                            actual=(a*w7[0]+b*w7[1])
                            assert actual<=cap/(1-d7)
                            nvertices+=1
                            if actual>best[0]:best=(actual,(z3,z5,z7,d3,d5,d7))
    print("full three-stage schedule box",7*31*43,"fixed old triples, vertices",nvertices,
          "maximum absolute joint/H over closed box",best[0]/2,best[1])
    # Separate positive-denominator audit of the fixed schedule C.
    d=F(1,4);bestm=(F(0),());bestj=(F(0),());npositive=0
    # Conditional old density for p must average over the 3 values of b mod3.
    PA=[((10%3,b),10%5,(10%7,6%7)) for b in range(3)]
    # Conditioning on q leaves the 5-block free, hence its normalized kernel sums to 1.
    QA=[atom(a,b) for a,b in qq]
    def fixed(kern,params,atoms):
        return [kweight(x,d,y) for x,y in (kern(params,a) for a in atoms)]
    def make(kern,params):
        return tuple(fixed(kern,params,atoms) for atoms in (jointatoms,PA,QA))
    f3=[make(kernel3,old7(z)) for z in range(7)]
    f5=[make(kernel5,old31(z)) for z in range(31)]
    f7=[make(kernel7,old43(z)) for z in range(43)]
    for i,(a,aa,aq) in enumerate(f3):
        for j,(b,bb,bq) in enumerate(f5):
            J=[x*y for x,y in zip(a,b)];P=[x*y for x,y in zip(aa,bb)]
            for k,(t,tt,tq) in enumerate(f7):
                ma=sum(x*y for x,y in zip(P,tt))/3
                mb=sum(x*y for x,y in zip(aq,tq))
                joint=sum(x*y for x,y in zip(J,t))
                if ma and mb:
                    val=da*db*joint/(ma*mb)
                    if val>bestm[0]:bestm=val,(i,j,k)
                    npositive+=1
                else:assert joint==0
                if joint/2>bestj[0]:bestj=joint/2,(i,j,k)
    print("three stages schedule C, positive denominators, P/marginals max, P/H max",npositive,bestm,bestj)


def order_details():
    p,q=10099,27919;c=(1,1)
    g11=gamma(p,q,11);g3=gamma(p,q,3)
    dims7=local_cost(p,q,3,c,(7,))
    _,_,C=dims7; N=9;L=C.bit_count()
    bad=menu_bits((7,),c)[0][1]; alpha=F(bad.bit_count(),N); beta=F((bad&C).bit_count(),L)
    assert alpha<=F(1,4)
    assert (g11,g11*(1-beta)/(1-alpha),g3)==(9,F(81,7),11)
    print("order inversion",g11,g11*(1-beta)/(1-alpha),g3)
    p,q=948091,5907331
    rows=set(factors(lcm(*dims(p)))); assert rows==set(factors(lcm(*dims(q))))
    assert min(gamma(p,q,r) for r in rows)==165
    # For the two old-block kernels in chi-square example X and Y are scaled binary indicators.
    pa=F(1,3); pb=F(17,450); pab=F(7,450)
    cov=pab-pa*pb
    variance=pa*(1-pa)*pb*(1-pb)
    assert cov**2/variance==F(8,7361)
    assert variance/7**4==F(7361,2187911250)
    # Correctly distinguish a common fresh hit and product of two fresh traces.
    p,q=31,271;c=(1,0)
    for i in (p,q):
        h,g=dims(i);a=(-pow(2,-1,h))%h
        cnt,e,f=kit["slice_count"](i,c,0,5,a,0)
        assert F(cnt,5**(e+f))==F(1,5)
    # Zero fibre in shifted exponents requires A_5=0 on both sides.
    assert all(dims(i)[0]%5==0 and dims(i)[1]%5!=0 for i in (p,q))
    print("same-fresh intersection 1/5, product of traces 1/25")
    block7=[]; roundcount=Counter()
    for p in kit["primes_upto"](10**7):
        if p<=3 or p%4!=3:continue
        n=(p-1)//2
        s=fresh(n,7)
        if s>1 and pow(9,s,p)==pow(25,s,p)==1:block7.append(p)
        # Only old natural rounds 37/41 can change under their adjacent transposition.
        s37=fresh(n,37);s41=fresh(n,41)
        if max(s37,s41)==1: continue
        s=prod(fresh(n,r) for r in (3,5,7,11,13,17,19,23,29,31,37,41))
        if pow(9,s,p)!=1 or pow(25,s,p)!=1:continue
        has37=(s37>1 and (pow(9,s//s37,p)!=1 or pow(25,s//s37,p)!=1))
        has41=(s41>1 and (pow(9,s//s41,p)!=1 or pow(25,s//s41,p)!=1))
        if has37 or has41: roundcount[has37,has41]+=1
    a=roundcount[True,False];b=roundcount[False,True];k=roundcount[True,True]
    assert 26696714+(a-b)*k==26700562
    assert block7==[14407] and dims(14407)==(2401,2401)
    val=nonzero_bound(2401,2401,sign(15,14407))[1]
    assert val==1201
    assert F(2401**2,2401**2-val)==F(5764801,5763600)
    print("adjacent swap counts",a,b,k,"new total",26696714+(a-b)*k,
          "only pure-7 earlier prime, nonzero cell count cap",block7,val)


def direct_left_phase_audit():
    """Parity 11: change the literal left label in all d shared phases, holding the
    right label fixed. Test two different old laws, both marginals and both ratios."""
    import numpy as np
    from array import array
    p,q=5543119,6598951
    d=3219
    c=(1,1)
    v=1087
    oldtags=[(4,5,35),(1,0,0)]
    # The short convolution uses unshifted, literal parity 11 base targets -1,-1.
    C=one_sign_certificate(only_table=True,c=c,signs=(-1,-1))
    base_haar=[sum(col) for col in zip(*C)]
    weights=[]
    for zs in oldtags:
        A,B,D=oldlaw(dict(zip((7,19,163),zs)),c,{})
        w=Counter()
        for (a,b),value in D.items():
            w[a%9,b%9]+=value*F(81,A*B)
        den=lcm(*(a.denominator for a in w.values()))
        weights.append((den,[int(w[a,b]*den) for a,b in xy(9,9)]))
    h,g=dims(p)
    hq,gq=dims(q)
    # Native input for both the fixed right target and its base representative.
    rz=-pow(9,v,q)%q
    lg=array("i",[-1])*q
    y=5
    for b in range(gq):
        lg[y]=b
        y=y*25%q
    qcounts=np.zeros(d*(d+1),dtype=np.int16)
    qm=Counter()
    qm0=Counter()
    x=3
    for a in range(hq):
        b=lg[(rz-x)%q]
        if b>=0:
            qcounts[(a%d)*(d+1)+b%d+1]+=1
            qm[a%3,b%3]+=1
        t=lg[(-1-x)%q]
        if t>=0:
            qm0[a%3,t%3]+=1
        x=x*9%q
    assert qm==Counter({((a+v)%3,(b+v)%3):t for (a,b),t in qm0.items()})
    assert hq//d<2**15
    del lg
    # Encode logarithms twice with a zero sentinel, one for each needed quotient.
    xs=np.empty(h,dtype=np.int32)
    lshared=np.zeros(p,dtype=np.uint16)
    lprivate=np.zeros(p,dtype=np.uint8)
    x=3
    y=5
    for b in range(g):
        xs[b]=x
        x=x*9%p
        lshared[y]=b%d+1
        lprivate[y]=b%9+1
        y=y*25%p
    rowbase=(np.arange(h,dtype=np.int32)%d)*(d+1)
    smallbase=(np.arange(h,dtype=np.int32)%9).astype(np.uint8)*10
    # Independently count native base p marginals, preserving all 81 private cells.
    pm=Counter()
    for a,x in enumerate(xs.tolist()):
        bm=int(lprivate[(-1-x)%p])
        if bm:
            pm[a%9,bm-1]+=1
    sp=sum(pm.values())
    sq=sum(qm.values())
    prep=[]
    for den,R in weights:
        wlookup=np.zeros(90,dtype=np.int32)
        for a,b in xy(9,9):
            wlookup[10*a+b+1]=R[9*a+b]
        # yq carries a factor nine since q reads only the mod-3 quotient.
        yq=sum(R[9*a+b]*qm[a%3,b%3] for a,b in xy(9,9))
        assert yq and max(R)*(hq//d)<2**31
        prep.append((den,R,wlookup,yq))
    shape=np.empty(h,dtype=np.int32)
    leftslot=np.empty(h,dtype=np.int32)
    small=np.empty(h,dtype=np.uint8)
    bestn=[(F(-1),None) for _ in oldtags]
    besta=bestn.copy()
    extremes=[set() for _ in oldtags]
    zero=-1
    start=time.perf_counter()
    for u in range(d):
        j=(v-u)%d
        np.subtract(zero,xs,out=shape)
        np.add(rowbase,lshared[shape],out=leftslot)
        np.add(smallbase,lprivate[shape],out=small)
        hits=qcounts[leftslot]
        assert int(hits.sum(dtype=np.int64))==base_haar[j]
        for tag,(den,R,look,yq) in enumerate(prep):
            w=look[small]
            xp=int(w.sum(dtype=np.int64))
            n=int((hits*w).sum(dtype=np.int64))
            ro=[R[9*((a+u)%9)+(b+4*u)%9] for a,b in xy(9,9)]
            assert xp==sum(pm[a,b]*ro[9*a+b] for a,b in xy(9,9))
            assert n==sum(row[j]*ro[i] for i,row in enumerate(C))
            assert yq==sum(ro[9*a+b]*qm0[(a-j)%3,(b-j)%3] for a,b in xy(9,9))
            nat=F(d*d*n,den*sp*sq)
            act=F(9*d*d*den*n,xp*yq)
            extremes[tag].add(xp)
            if nat>bestn[tag][0]:bestn[tag]=(nat,(u,j))
            if act>besta[tag][0]:besta[tag]=(act,(u,j))
        zero=zero*9%p
        if (u+1)%500==0:
            print("literal private-side sweep",u+1,"/",d,"elapsed",round(time.perf_counter()-start,2),flush=True)
    print("literal private-side sweep",c,rz,oldtags,"old-profile peaks",bestn,besta,
          "distinct literal p marginals",*[len(s) for s in extremes],flush=True)


def order_minimax(weighted=False, pure=False, tradeoff=False, initial_caps=False, anchor_limit=0):
    """All-order common-last constraints for Haar or the ordinary schedule-C cost.
    For each qualifying pair a threshold-crossing divisor of its alignment must
    match at both ends. Prices use actual periods and a shared last digit.
    The optional pure menu prices each candidate through literal subgroup masks.
    """
    from array import array
    from heapq import heapify, heappush, heappop
    assert not (pure and (weighted or initial_caps))
    if initial_caps:weighted=True
    prefix=(7,19,29,59,199,127,71,167,239,113,67,89,251,131)
    pos={s:i for i,s in enumerate(prefix)}
    prefix_primes=defaultdict(list)
    target_caps=(F(55526563232,17290803),F(57648010000,17290803),F(144120025,43227))
    menu={3:(7,19,163),5:(11,251),11:(23,67),23:(47,)}
    menulim=F(359840009375,187871088)
    cutoff=int(menulim/F(4,3)**4) if pure else 846
    limit=10**7
    scale=3**10 if weighted else 1
    optima=(F(730112,243),F(171520,27),F(4736),F(171520,27)) if weighted else (847,1311,1305,1311)
    lower=(cutoff if pure else int(min(optima)*scale)-1)
    def weight(S):
        if not weighted:return 1
        small=sum(r<=31 for r in S)
        return (scale//3**small)*4**small*2**(len(S)-small)
    primes=kit["primes_upto"](limit)
    spf=array("H",[0])*(limit//2+1)
    for r in primes:
        if r*r>limit//2:break
        for n in range(r*r,limit//2+1,r):
            if not spf[n]:spf[n]=r
    def fac(n):
        out={}
        while n>1:
            r=spf[n] or n;a=0
            while n%r==0:n//=r;a+=1
            out[r]=a
        return out
    bare=defaultdict(list);records={}
    allsupports=Counter()
    for p in primes:
        if p<=3 or p%4!=3:continue
        a,b=sign(3,p),sign(5,p)
        cm=sum(1<<i for i,s in enumerate((b,a,a*b)) if s==-1)
        if not cm and not (tradeoff or initial_caps):continue
        M=(p-1)//2
        for r in fac(M):
            while M%r==0 and pow(9,M//r,p)==pow(25,M//r,p)==1:M//=r
        fs=fac(M)
        if initial_caps and fs.keys()<=pos.keys():prefix_primes[max(fs,key=pos.__getitem__)].append(p)
        if tradeoff or initial_caps:allsupports[tuple(fs)]+=1
        if not cm or M<=(1 if weighted else cutoff):continue
        if len(fs)<2:continue
        records[p]=(M,fs,cm,weight(fs))
    maxw=max(row[-1] for row in records.values())
    K=lower*16*scale if weighted else lower
    if weighted:assert 9*maxw**2<K
    for p,(M,fs,cm,w) in records.items():
        divs=[(1,M+1)]
        for r,n in fs.items():
            divs += [(d*r**j,min(r,m)) for d,m in divs for j in range(1,n+1)]
        for d,m in divs:
            if weighted:
                if d*9*w*maxw>K and d//m<=lower//scale:
                    bare[d].append(p)
            elif d>cutoff and d//m<=cutoff:
                bare[d].append(p)
    @lru_cache(None)
    def direction(p,r):
        M,fs,_,_=records[p];n=r**fs[r]
        x,y=pow(9,M//n,p),pow(25,M//n,p)
        ax=pow(x,n//r,p)!=1
        lg=log_in_group(x,y,p,n) if ax else log_in_group(y,x,p,n)
        return (1,-lg) if ax else (lg,-1)
    edges=set()
    for d,group in bare.items():
        if len(group)<2:continue
        ds=[(r,r**a) for r,a in fac(d).items()]
        sigs=defaultdict(list)
        lo=min(r for r,n in ds)
        top=max(records[p][-1] for p in group)
        for p in group:
            if weighted and d*9*records[p][-1]*top<=K:continue
            sig=[]
            for r,n in ds:
                x,y=direction(p,r)
                if x%r:sig.append((1,y*pow(x,-1,n)%n))
                else:sig.append((0,x*pow(y,-1,n)%n))
            local=sigs[tuple(sig)]
            for q in local:
                if weighted:
                    cap=9*records[p][-1]*records[q][-1]
                    if not (d*cap>K>=(d//lo)*cap):continue
                if len(records[p][1].keys()&records[q][1].keys())>=2:
                    edges.add((q,p))
            local.append(p)
    early={}
    anchor_counts=[0,0]
    @lru_cache(None)
    def anchor_caps(p,r,n,m):
        h,g=dims(p)
        X=[pow(9,(h//n)*j,p) for j in range(1,n)]
        Y=[pow(25,(g//m)*j,p) for j in range(1,m)]
        counts=Counter()
        inverses={}
        for u in X:
            for v in Y:
                if u==v:continue
                d=(u-v)%p
                inv=inverses.get(d)
                if inv is None:inv=inverses[d]=pow(d,-1,p)
                counts[(1-v)*inv%p]+=1
        out={1:1,-1:1}
        for x,t in counts.items():
            sig=sign(x*(1-x),p)
            out[sig]=max(out[sig],1+t)
        anchor_counts[0]+=1
        anchor_counts[1]+=sum(counts.values())
        return out
    if initial_caps:
        for k,cpar in enumerate(classes[1:]):
            for r in prefix:
                delta=F(1,4) if r<=31 else F(1,2)
                fees=[]
                for p in prefix_primes[r]:
                    _,_,n,m=sizes(p,r)
                    feas=sign(3**cpar[0]*5**cpar[1],p)==-1
                    sig=-1 if feas else 1
                    nz=nonzero_bound(n,m,sig)[1]
                    if anchor_limit and (n-1)*(m-1)<=anchor_limit and n>1 and m>1:
                        nz=min(nz,anchor_caps(p,r,n,m)[sig])
                    fees.append((F(nz,n*m),F(1,max(n,m)),feas))
                cap=F(1)
                for v in {F(0)}|{a for u,a,feas in fees if feas}:
                    A=min(F(1),sum((a if feas and a<=v else u for u,a,feas in fees),F(0)))
                    gain=(1-v)/(1-A) if A<=delta else (1-delta*v/A)/(1-delta)
                    cap=max(gain,cap)
                early[k,r]=cap
            print("prefix upper class",k+1,[(r,len(prefix_primes[r]),str(early[k,r])) for r in prefix],flush=True)
        print("anchor levels, enumerated relative multipliers",anchor_counts,flush=True)
    costs={}
    for p,q in edges:
        _,P,c,_=records[p];_,Q,b,_=records[q]
        com=P.keys()&Q.keys()
        gs={}
        for r in com:
            u,v=direction(p,r);x,y=direction(q,r)
            gs[r]=gcd(r**min(P[r],Q[r]),u*y-v*x)
        G=prod(gs.values())
        U=tuple(sorted(P.keys()|Q.keys()))
        for r,g in gs.items():
            prior=set(U)-{r}
            val=(G//g)*weight(prior)
            if val<=lower:continue
            if pure and val*F(4,3)**len(prior&menu.keys())<=menulim:continue
            key=U,r
            if key not in costs:costs[key]=[0]*3
            for k in range(3):
                if not c&b&(1<<k):continue
                cert=val
                if initial_caps:
                    cert=F(val,scale)
                    for s in prior&pos.keys():
                        cert*=early[k,s]*(F(3,4) if s<=31 else F(1,2))
                if pure:
                    for s,opts in menu.items():
                        if s not in prior:continue
                        A,B,mask=local_cost(p,q,s,classes[k+1],opts)
                        gain,_=best_menu(opts,classes[k+1],A,B,mask)
                        cert*=gain
                costs[key][k]=max(costs[key][k],cert)
    def peel(k,threshold,allcoords=False,emit_order=False,database=None):
        current=costs if database is None else database
        bad=[(U,r) for (U,r),vals in current.items() if (max(vals) if k==3 else vals[k])>threshold]
        coords={v for U,r in bad for v in U}
        if allcoords:coords.update(x for S in allsupports for x in S)
        participate=defaultdict(list);block=Counter();active=[True]*len(bad)
        for i,(U,r) in enumerate(bad):
            block[r]+=1
            for s in U:participate[s].append(i)
        ready=[-s for s in coords if not block[s]];heapify(ready)
        order=[]
        while ready:
            s=-heappop(ready);order.append(s)
            for i in participate[s]:
                if not active[i]:continue
                active[i]=False
                r=bad[i][1];block[r]-=1
                if not block[r]:heappush(ready,-r)
        leftover=coords-set(order)
        if leftover:
            assert all(any(active[i] and bad[i][1]==v and set(bad[i][0])<=leftover
                           for i in participate[v]) for v in leftover)
        else:
            rank={r:i for i,r in enumerate(reversed(order))}
            assert all(max(U,key=rank.get)!=r for U,r in bad)
        if allcoords or emit_order:return list(reversed(order))
        return len(bad),len(order),tuple(sorted(leftover))
    print("threshold graph weighted, candidates, constraints",weighted,len(edges),len(costs),flush=True)
    if initial_caps:
        def feasible(thresh):
            # Freeze the full given prefix before all non-prefix vertices.
            # A constraint with a non-prefix last candidate only reads the remaining
            # non-prefix vertices of U after substituting this fixed placement.
            reduced={}
            conflict=None
            for (U,r),vals in costs.items():
                if not any(x>y for x,y in zip(vals,thresh)):continue
                tail=tuple(x for x in U if x not in pos)
                if r in pos:
                    if not tail and max(U,key=pos.__getitem__)==r:conflict=U,r,vals
                    continue
                reduced[tail,r]=[1,1,1]
            if conflict:return False,conflict,None
            res=peel(3,0,database=reduced)
            order=None if res[2] else peel(3,0,emit_order=True,database=reduced)
            return not res[2],res,order
        ok,stats,seq=feasible(target_caps)
        print("documented 14-block prefix / all other generic caps: target thresholds",ok,stats,flush=True)
        if ok:
            # Insert unconstrained non-prefix vertices before this active suffix.
            # Every expensive pair appears in costs; evaluate its actual last coordinate.
            all_coordinates={s for U in allsupports for s in U}
            between=sorted(all_coordinates-set(prefix)-set(seq))
            rank={s:i for i,s in enumerate(list(prefix)+between+seq)}
            best=[F(0)]*3
            refined=[F(0)]*3
            # 14407 is the only possible earlier prime on the first block.
            # Its two native multiplicative subgroups coincide and have index six.
            assert prefix_primes[7]==[14407]
            p0=14407;h0,g0=dims(p0)
            units={pow(9,j,p0) for j in range(h0)}
            assert units=={pow(25,j,p0) for j in range(g0)}
            unseen=set(range(1,p0));reps=[]
            while unseen:
                z=min(unseen);reps.append(z)
                unseen.difference_update(z*a%p0 for a in units)
            corrections=[]
            for k,cpar in enumerate(classes[1:]):
                ns=[len(native(p0,cpar,z)) for z in reps]
                assert h0*sum(ns)+len(native(p0,cpar,0))==h0*g0
                cap=F(h0*g0,h0*g0-max(ns))
                assert cap<=early[k,7]
                corrections.append(cap/early[k,7])
                print("exact first-block cosets",cpar,reps,ns,cap,flush=True)
            for (U,r),vv in costs.items():
                if rank[r]!=max(rank[s] for s in U):continue
                for k,w in enumerate(vv):
                    best[k]=max(best[k],w)
                    if r!=7 and 7 in U:w*=corrections[k]
                    refined[k]=max(refined[k],w)
            assert all(x<=t for x,t in zip(best,target_caps))
            assert min(refined)>F(lower,scale)
            ns=Counter()
            for U,mult in allsupports.items():ns[max(U,key=rank.__getitem__)]+=mult
            print("constructed upper envelope peaks",best,"refined first-block peaks",refined,flush=True)
            print("independently constructed order suffix, rounds, total pairs",len(seq),len(ns),
                  sum(n*(n-1)//2 for n in ns.values()),flush=True)
            # Enumerate individual pairs only in key/last groups that could cross
            # the tested threshold. The raw G for a pair may fall below its group max.
            base=(F(9632,3),F(10000,3),F(10000,3))
            upper=list(base);tighten=[0]*3;found=[None]*3
            flagged={}
            for (U,r),vs in costs.items():
                if rank[r]!=max(rank[s] for s in U):continue
                active=[k for k,x in enumerate(vs) if
                        x*(corrections[k] if 7 in U and r!=7 else 1)>base[k]]
                if active:flagged[U,r]=active
            for p,q in edges:
                _,P,mask,_=records[p];_,Q,cm,_=records[q]
                U=tuple(sorted(P.keys()|Q.keys()));r=max(U,key=rank.__getitem__)
                keys=flagged.get((U,r),())
                if not keys or r not in P or r not in Q:continue
                G=gamma(p,q,r)
                for k in keys:
                    if not mask&cm&(1<<k):continue
                    cert=G
                    for s0 in U:
                        if s0==r:continue
                        cert*=early[k,s0] if s0 in pos else (F(4,3) if s0<=31 else F(2))
                    if 7 in U and r!=7:
                        if cert*corrections[k]<=base[k]:continue
                        gain,*_=first_block_pair(p,q,classes[k+1])
                        cert*=max(F(1),gain)/early[k,7]
                    tighten[k]+=1
                    if cert>upper[k]:upper[k]=cert;found[k]=(p,q,r)
            assert all(a<=b for a,b in zip(upper,refined))
            print("exact first-block conditional repricing: threshold-crossing evaluations,",
                  "certified upper, witnesses",tighten,upper,found,flush=True)
            # Independently screen after fixing the order: remove the actual last
            # block first and use a single coarse cap for the entire resulting round.
            rounds=defaultdict(list)
            for pp,(M,fs,cm,w) in records.items():
                last=max(fs,key=rank.__getitem__)
                rounds[last].append(pp)
            fixed_best=[F(3000)]*3
            screened=0
            for last,pool in rounds.items():
                if len(pool)<2:continue
                w1,w2=sorted((records[pp][-1] for pp in pool),reverse=True)[:2]
                kr=F(4,3) if last<=31 else F(2)
                lim=F(3000*scale**2,w1*w2)*kr**2
                buckets=defaultdict(list)
                for pp in pool:
                    M,fs,cm,w=records[pp]
                    earlier=M//(last**fs[last])
                    if earlier<=lim:continue
                    tags=[(1,earlier+1,())]
                    for r,a in fs.items():
                        if r==last:continue
                        tags += [(d*r**j,min(lo,r),sg+((r,r**j),))
                                 for d,lo,sg in tags for j in range(1,a+1)]
                    for d,lo,sg in tags:
                        if d>lim>=d//lo:buckets[sg].append(pp)
                finalists=set()
                for sg,points in buckets.items():
                    if len(points)<2:continue
                    dirs=defaultdict(list)
                    for pp in points:
                        labels=[]
                        for s0,nn in sg:
                            x,y=direction(pp,s0)
                            labels.append((1,y*pow(x,-1,nn)%nn) if x%s0 else
                                          (0,x*pow(y,-1,nn)%nn))
                        group=dirs[tuple(labels)]
                        finalists.update((qq,pp) for qq in group);group.append(pp)
                screened+=len(finalists)
                for pp,qq in finalists:
                    _,f1,c1,_=records[pp];_,f2,c2,_=records[qq]
                    prior=(f1.keys()|f2.keys())-{last}
                    G=gamma(pp,qq,last)
                    for k in range(3):
                        if not (c1&c2&(1<<k)):continue
                        w=G
                        for s0 in prior:
                            w*=early[k,s0] if s0 in pos else (F(4,3) if s0<=31 else F(2))
                        if 7 in prior:
                            w*=corrections[k]
                            if w>base[k]:
                                h=first_block_pair(pp,qq,classes[k+1])[0]
                                w*=max(F(1),h)/(early[k,7]*corrections[k])
                        fixed_best[k]=max(fixed_best[k],w)
            assert fixed_best==upper,(fixed_best,upper)
            print("fixed-order second screening candidate count, peaks",screened,fixed_best,flush=True)
            return
        values=sorted({v for vs in costs.values() for v in vs if v>=min(target_caps)})
        low=0;high=len(values)-1
        while low<high:
            mid=(low+high)//2
            if feasible([values[mid]]*3)[0]:high=mid
            else:low=mid+1
        B=values[low];ok,stat,seq=feasible([B]*3)
        assert ok and (low==0 or not feasible([values[low-1]]*3)[0])
        print("independent actual common-order upper bound with only first 14 caps refined",
              B,"constraints / deleted",stat[:2],flush=True)
        return
    if pure:
        hi=peel(3,menulim)
        assert not hi[2],hi
        print("restricted pure menu (19) upper via an independently synthesized order",menulim,
              "constraints, vertices",hi[:2],flush=True)
        return
    for k,opt in enumerate(optima):
        bound=int(opt*scale)
        lo=peel(k,bound-1);hi=peel(k,bound)
        assert lo[2] and not hi[2],(k,lo,hi)
        print("order minimax",weighted,k,opt,"strict-failure lower residual",lo,
              "upper constraints and deleted vertices",hi[:2],flush=True)
    if tradeoff:
        assert not weighted
        order=peel(3,1311,True)
        rank={x:i for i,x in enumerate(order)}
        ns=Counter()
        for support,m in allsupports.items():ns[max(support,key=rank.__getitem__)]+=m
        diff=[i for i,j in zip(order,sorted(order)) if i!=j]
        print("greedy natural-priority order, total pairs, moved positions, largest moved coordinate",
              sum(n*(n-1)//2 for n in ns.values()),len(diff),max(diff,default=0),flush=True)
        zero_features(rank=rank)
        core=peel(3,1311,emit_order=True)
        lead=sorted(rank.keys()-set(core))
        forced={x:i for i,x in enumerate(lead+core)}
        nums=Counter()
        for support,m in allsupports.items():nums[max(support,key=forced.__getitem__)]+=m
        print("all non-constraint vertices first, common Haar optimum 1311, number of pairs",
              sum(n*(n-1)//2 for n in nums.values()),"constrained vertices",len(core),flush=True)


def base_panel_suprema():
    """Exact extrema over the whole continuous delta_5 interval on two small
    native panels. The left trace is fixed by the first (Haar) block, so its
    marginal is constant. The remaining ratio is linear fractional in t."""
    for q in (71,211):
        m,n,_,_=sizes(q,7)
        for c in classes:
            xs=list(xy(3,3));ys=list(xy(5,5))
            left={}
            for z,pts in enumerate(fibres(43,c)):
                freq=Counter((a%3,b%3) for a,b in pts)
                v=tuple(freq[x] for x in xs)
                left[v,z!=0]=z
            right={}
            for z,pts in enumerate(fibres(q,c)):
                k=Counter((a%m,b%n) for a,b in pts)
                grid=tuple(tuple(k[(10*x+6*i)%15%m,(10*y+6*j)%15%n] for i,j in ys) for x,y in xs)
                right[grid,z!=0]=z
            result={name:[0,1,()] for name in ("all","all nonzero")}
            def offer(name,N,D,pins):
                prev=result[name]
                if N*prev[1]>prev[0]*D:result[name]=[N,D,pins]
            for zz,pts in enumerate(fibres(31,c)):
                line={};assert len(pts)==len({(a%3,b%3) for a,b in pts})
                for a,b in pts:line[a%3,b%3]=a%5
                for (grid,qnon),zq in right.items():
                    base=tuple(4*sum(row) for row in grid)
                    # t=1 exact densities are 0 and 5/4 in active rows, 1 elsewhere.
                    last=tuple(b if x not in line else 5*(b//4-sum(row[5*line[x]:5*line[x]+5]))
                               for x,row,b in zip(xs,grid,base))
                    for (v,pnon),zp in left.items():
                        sv=sum(v)
                        for t,Q in ((0,base),(1,last)):
                            den=sv*sum(Q)
                            num=9*sum(j*k for j,k in zip(v,Q))
                            if not den:
                                assert not num
                                continue
                            pins=zz,zp,zq,t
                            offer("all",num,den,pins)
                            if zz and qnon and pnon:offer("all nonzero",num,den,pins)
            print("continuous-schedule native marginal supremum",43,q,c,
                  {k:(F(a,b),w) for k,(a,b,w) in result.items()},flush=True)


@lru_cache(None)
def first_block_native(c):
    old=14407
    N=2401
    X=[3**c[0]*pow(9,u,old)%old for u in range(N)]
    Y=[5**c[1]*pow(25,v,old)%old for v in range(N)]
    subgroup={pow(9,i,old) for i in range(N)}
    unseen=set(range(1,old))
    full=[0]*old
    full[0]=len(native(old,c,0))
    while unseen:
        z=min(unseen);orbit={z*x%old for x in subgroup}
        hits=len(native(old,c,z))
        for u in orbit:full[u]=hits
        unseen-=orbit
    assert sum(full)==N*N and max(full)*4<=N*N
    return X,Y,full


@lru_cache(None)
def first_block_projected(c,swap,slope,xstep,ystep):
    old=14407;N=2401
    X,Y,full=first_block_native(c)
    cx,cy=(c[::-1] if swap else c)
    sx=cx*pow(2,-1,N)%N;sy=cy*pow(2,-1,N)%N
    counts=[0]*old;nC=0
    for y in range(-sy%ystep,N,ystep):
        x0=(slope*(y+sy)-sx)%xstep
        for x in range(x0,N,xstep):
            a,b=(y,x) if swap else (x,y)
            counts[(X[a]+Y[b])%old]+=1;nC+=1
    assert nC==(N//xstep)*(N//ystep)
    gains=[F((nC-hit)*N*N,(N*N-total)*nC) for hit,total in zip(counts,full)]
    hi=max(gains);ix=gains.index(hi)
    return hi,ix,full[ix],counts[ix],nC,gains.count(hi),min(gains)


def first_block_pair(p,q,c):
    N=2401
    rr=sorted((line(i,7) for i in (p,q) if lcm(*dims(i))%7==0),key=lambda row:-row[2])
    swap=rr[0][0]%7==0
    if swap:rr=[(b,a,m) for a,b,m in rr]
    a,b,n=rr[0];slope=(-b*pow(a,-1,n))%n
    t=1
    if len(rr)>1:
        a,b,m=rr[1];t=m//gcd(m,a*slope+b)
    xstep,ystep=gcd(n,N),gcd(t,N)
    return first_block_projected(c,swap,slope%xstep,xstep,ystep)


def first_block_bottleneck():
    """Exact first-block factor on the named source (22) bottleneck, all old labels."""
    p,q=3071251,3656251
    assert gamma(p,q,13)==1875 and dims(14407)==(2401,2401)
    for c in classes[1:]:
        if any(sign(3**c[0]*5**c[1],i)!=-1 for i in (p,q)):continue
        ans=first_block_pair(p,q,c)
        print("first-block exact local bottleneck",c,"gain, old label, full hits, subgroup hits,",
              "support size, number of maximizers, minimum",ans,flush=True)


def literal_optimum_pins():
    """Direct unshifted field equations at four reported equality cases.
    No orbit compression: coordinate log inverse, shared grid, old kernel."""
    from array import array
    p,q=5543119,6598951;d=3219
    hp,_=dims(p);hq,_=dims(q)
    cases=[
        ((0,0),(6,15,103),(-1,1),3,933,"native",F(638269258961649,628697448461500)),
        ((0,0),(6,8,0),(-1,1),0,933,"actual",F(10106675231995980,9951536148434273)),
        ((1,1),(2,5,0),(1,1),5,1079,"native",F(16200628980618,16003196230861)),
        ((1,1),(2,4,0),(1,1),8,1079,"actual",F(25872030072,25574424665)),
    ]
    for c,old,sg,u,j,which,bound in cases:
        zp=sg[0]*pow(9,u,p)%p;zq=sg[1]*pow(9,u+j,q)%q
        A,B,D=oldlaw(dict(zip((7,19,163),old)),c,{})
        wr=Counter();wc=Counter()
        for (a,b),val in D.items():
            wr[a%9,b%9]+=val*F(81,A*B)
            wc[a%3,b%3]+=val*F(9,A*B)
        def points(i,z):
            h,g=dims(i)
            log=array("i",[-1])*i
            y=5**c[1]
            for bb in range(g):
                log[y]=bb;y=25*y%i
            x=3**c[0]
            for aa in range(h):
                bb=log[(z-x)%i];x=9*x%i
                if bb>=0:yield aa,bb
        grid=array("H",[0])*(d*d)
        right=Counter()
        for a,b in points(q,zq):
            grid[(a%d)*d+b%d]+=1
            right[a%3,b%3]+=1
        assert hq//d<=65535
        left=Counter();joint=Counter()
        for a,b in points(p,zp):
            ix=a%9,b%9
            left[ix]+=1
            joint[ix]+=grid[(a%d)*d+b%d]
        x=sum(v*wr[i] for i,v in left.items())
        y=sum(v*wc[i] for i,v in right.items())
        n=sum(v*wr[i] for i,v in joint.items())
        jointp=F(d*d,hp**2*hq**2)*n
        mu_p=x/hp**2;mu_q=y/hq**2
        nat=d*d*n/(sum(left.values())*sum(right.values()))
        act=jointp/(mu_p*mu_q)
        assert (nat if which=="native" else act)==bound
        print("literal equality",c,old,zp,zq,which,"joint, marginals",jointp,mu_p,mu_q,
              "both ratios",nat,act,flush=True)


def direct_first_block_controls():
    """Complete 2401-square sum for each of the three exceptional upper-bound pairs.
    Membership in the lower zero support uses the field powers themselves."""
    old=14407;N=2401
    for c,p,q in [((0,1),8494823,8742847),((1,0),3071251,3656251),((1,1),3071251,3656251)]:
        constraints=[]
        for i in (p,q):
            M=lcm(*dims(i))
            if M%7==0:
                assert M%49!=0
                constraints.append((i,M//7))
        good=[[all(pow(9,(2*a+c[0])*m,i)==pow(25,(2*b+c[1])*m,i)
                   for i,m in constraints) for b in range(7)] for a in range(7)]
        XX=[3**c[0]*pow(9,a,old)%old for a in range(N)]
        YY=[5**c[1]*pow(25,b,old)%old for b in range(N)]
        full=[0]*old;part=[0]*old
        for a,x in enumerate(XX):
            ok=good[a%7]
            for b,y in enumerate(YY):
                z=x+y
                if z>=old:z-=old
                full[z]+=1
                if ok[b%7]:part[z]+=1
        nC=sum(part)
        ratios=[F((nC-v)*N*N,(N*N-h)*nC) for h,v in zip(full,part)]
        best=max(ratios);z=ratios.index(best)
        expect=(best,z,full[z],part[z],nC,ratios.count(best),min(ratios))
        assert expect==first_block_pair(p,q,c)
        print("literal full first-block grid",p,q,c,expect,flush=True)


def label_consistency():
    """Literal three-edge all-nonzero Haar optimization, versus summing edge maxima.
    Each prime in a triple has the same last block. The old law is Haar."""
    for ps in [(31,151,271),(43,71,211)]:
        top=max(factors(prod(dims(ps[0]))))
        assert all(max(factors(prod(dims(i))))==top for i in ps)
        for c in classes:
            a,b,e=ps
            scale=prod(prod(dims(p)) for p in ps)
            def table(p,q):
                s,t=sizes(p,top),sizes(q,top)
                m,n=gcd(s[0],t[0]),gcd(s[1],t[1])
                weights=[]
                for i in (p,q):
                    vals=[]
                    for pts in fibres(i,c)[1:]:
                        arr=[0]*(m*n)
                        for x,y in pts:arr[(x%m)*n+y%n]+=1
                        vals.append(tuple(arr))
                    weights.append(vals)
                # Reduce repeated native frequency rows; retain label 1..p-1 mapping.
                u,v=weights
                fac=m*n*(scale//(prod(dims(p))*prod(dims(q))))
                cache={(x,y):fac*sum(i*j for i,j in zip(x,y)) for x in set(u) for y in set(v)}
                return [[cache[x,y] for y in v] for x in u]
            A=table(a,b);B=table(a,e);C=table(b,e)
            ub=sum(max(map(max,t)) for t in (A,B,C))
            best=(-1,None)
            for i,(row,left) in enumerate(zip(A,B)):
                for j,(v,right) in enumerate(zip(row,C)):
                    values=[v+l+r for l,r in zip(left,right)]
                    cand=max(values)
                    if cand>best[0]:best=(cand,(i+1,j+1,values.index(cand)+1))
            assert best[0]<=ub
            if ps==(31,151,271) and c==(1,0):
                nets=[max(map(max,t)) for t in (A,B,C)]
                AB={i+1 for i,v in enumerate(A) if max(v)==nets[0]}
                AC={i+1 for i,v in enumerate(B) if max(v)==nets[1]}
                BC={j+1 for j,v in enumerate(C) if max(v)==nets[2]}
                print("three true edge maxima",*[F(t,scale) for t in nets],
                      "left labels at first two edges",sorted(AB),sorted(AC),
                      "last edge admissible middle labels",sorted(BC),flush=True)
                assert (F(ub,scale),F(best[0],scale))==(F(671,253125),F(668,253125))
            print("consistent nonzero labels",ps,c,"edgewise, joint-label max, labels",
                  F(ub,scale),F(best[0],scale),best[1],flush=True)


def event_cap_checks():
    """All contingency tables on at most 25 equal-weight points, observed cell nonempty."""
    tables=checks=0
    for size in range(1,26):
        for cell in range(1,size+1):
            for both in range(cell+1):
                for outside in range(size-cell+1):
                    tables+=1
                    alpha=F(both+outside,size);beta=F(both,cell)
                    O=F(outside,size)
                    samples={F(1,7),F(1,4),F(1,2)}
                    if 0<alpha<=F(1,2):samples.add(alpha)
                    for delta in samples:
                        # Scalar sums of the raw good/bad weights in the observed cell.
                        w=beta*kweight(alpha,delta,True)+(1-beta)*kweight(alpha,delta,False)
                        assert (w<=1)==(beta>=alpha)
                        assert w<=1/(1-min(O,delta))
                        checks+=1
    print("complete finite event tables and tested parameter cases",tables,checks,flush=True)


def main():
    from datetime import datetime, timezone
    jobs={
        "quick": (witnesses,edge_cases,reversed_native,singular_cells,hidden_history,event_cap_checks),
        "bounded": (smallpairs,strong_shared_test,conditional_laws,base_panel_suprema,
                    mixed_abstract,mixed_named,more_mixed_and_zero,multiplicity,three_old_rounds,label_consistency),
        "budget": (budget5000,four_round_budget,census,prefix_ancestry),
        "grouped": (lambda:grouped_d1(5000),grouped_d1,lambda:zero_features(883),zero_features,
                    mixed_full_class,sharp_candidates),
        "orders": (orders_and_pins,highlighted_bounds,order_details,lambda:zero_features(swap=True),
                   lambda:order_minimax(tradeoff=True),lambda:order_minimax(weighted=True),
                   last_block_cert,lambda:order_minimax(pure=True)),
        "prefix": (lambda:order_minimax(initial_caps=True,anchor_limit=90000),first_block_bottleneck,direct_first_block_controls),
        "bridge": (bridge,),
        "large": (stated_big_witness,private_rotations,mixed_stress_lines,literal_optimum_pins),
        "sector": (one_sign_certificate,),
        "sector11": (class11_sectors,),
        "other00": (lambda:one_sign_certificate(signs=(1,1)),lambda:one_sign_certificate(signs=(1,-1)),
                    lambda:one_sign_certificate(signs=(-1,-1))),
        "rot00": (fixed_rotations,),
        "rot11a": (lambda:fixed_rotations((1,1),(4,5,35)),),
        "rot11b": (lambda:fixed_rotations((1,1),(1,0,0)),),
        "literal-right": (direct_phase_audit,),
        "literal-left": (direct_left_phase_audit,),
    }
    requested=args.modes or ["quick"]
    unknown=[key for key in requested if key not in jobs]
    if unknown:
        parser.error("unknown mode "+", ".join(unknown)+"; available: "+", ".join(jobs))
    for key in requested:
        start=time.perf_counter()
        cpu=time.process_time()
        print("START",key,datetime.now(timezone.utc).isoformat(),flush=True)
        for job in jobs[key]:
            job()
        print("PASS",key,"wall seconds",round(time.perf_counter()-start,3),
              "CPU seconds",round(time.process_time()-cpu,3),flush=True)


if __name__=="__main__":
    main()
