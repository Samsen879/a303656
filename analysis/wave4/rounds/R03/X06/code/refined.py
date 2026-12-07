"""Separate exact checkers for the bounded R03 examples."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm, prod
import sys


def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


def top(n):
    last=1
    for q in range(2,isqrt(n)+1):
        while n%q==0:
            last=q
            n//=q
        if q*q>n:
            break
    return max(last,n)


def orbit(g,p):
    a=[1]
    while (v:=a[-1]*g%p)!=1:
        a.append(v)
    return a


def val(p,c,a,b):
    return (3**c[0]*pow(9,a,p)+5**c[1]*pow(25,b,p))%p


def fibre(p,c,z):
    right={5**c[1]*value%p:i for i,value in enumerate(orbit(25,p))}
    return [(i,right[y]) for i,x in enumerate(orbit(9,p)) if (y:=(z-3**c[0]*x)%p) in right]


def strip(n,q):
    while n%q==0:
        n//=q
    return n


def s1_witness():
    p=4051
    h,k=map(lambda a:len(orbit(a,p)),(9,25))
    assert (h,k,top(lcm(h,k)))==(405,2025,5)
    bins=Counter((a%81,b%81) for a,b in fibre(p,(0,0),6))
    assert max(bins.values())==2
    doubles={x for x in bins if bins[x]==2}
    assert doubles=={(29,26),(7,68),(74,57)}
    assert {x for x in doubles if pow(9,25*x[0],p)==pow(25,25*x[1],p)}=={(29,26)}
    assert (sum(n==1 for n in bins.values()),len(bins))==(198,201)
    assert F(sum(n*n for n in bins.values()),81**2*125**2)==F(14,6834375)
    assert F(2,(h//81)*(k//81))==F(2,125)
    candidates=[]
    progression=[q for q in range(51,p+1,100) if prime(q)]
    for q in progression:
        hh,kk=[len(orbit(a,q)) for a in (9,25)]
        if top(lcm(hh,kk))==5 and sorted([hh//strip(hh,5),kk//strip(kk,5)])==[5,25]:
            candidates.append(q)
    assert len(progression)==14 and candidates==[4051]
    cases=[]
    for c in product(range(2),repeat=2):
        for j in range(10):
            counts=Counter((a%81,b%81) for a,b in fibre(p,c,pow(10,j,p)))
            assert max(counts.values(),default=0)<=2
            same=[pow(3**c[0]*pow(9,a,p),25,p)==pow(5**c[1]*pow(25,b,p),25,p)
                  for (a,b),n in counts.items() if n==2]
            if any(same) and not all(same):
                cases.append((c,j,sum(same),len(same)-sum(same)))
    assert cases==[((0,0),2,1,2),((0,1),2,1,2)]
    assert len(orbit(10,p))==4050 and 9 in orbit(25,p) and len(orbit(9,p))==405
    print("4051: 2/125, three double cells, 14-prime threshold, 40 parity/target-orbit representatives")


def s1_cert3():
    results=[gcd(9**a-1,25**b-1) for a,b in [(3,9),(9,3),(3,27),(27,3),(9,27),(27,9)]]
    assert results==[56,56,56,56,1064,1064]
    assert [len(orbit(g,p)) for p in (7,19) for g in (9,25)]==[3,3,9,9]
    print("Six exact GCDs",results)


def s1_cert5():
    values=[]
    for i,b,j in product((1,5),range(5,25,5),range(1,25)):
        if i in (b,j):
            continue
        poly=[1]+[0]*24
        for u in range(1,25):
            if u%5==0:
                continue
            shifts=[u*k%25 for k in (j,i,i+b,b)]
            rotations=[poly[-s:]+poly[:-s] if s else poly for s in shifts]
            poly=[a-b-c+d for a,b,c,d in zip(*rotations)]
        value=poly[0]-poly[20]
        assert all(poly[t]==poly[20+t%5] for t in range(1,20))
        values.append(abs(value))
    modulus=lcm(*values)
    reduced=[gcd(modulus,pow(9,n*3**19,modulus)-1,pow(25,m*3**19,modulus)-1)
             for n,m in ((5,25),(25,5))]
    assert len(values)==161 and len(set(values))==24 and min(values)>0
    assert max(values)==503284375 and reduced==[11,11]
    print("161 cyclotomic norms; 24 distinct; maximum",max(values),"screen",reduced)


def determinant(rows):
    a=[row[:] for row in rows]
    previous=1
    sign=1
    for j in range(len(a)-1):
        k=next(k for k in range(j,len(a)) if a[k][j])
        if k!=j:
            a[k],a[j]=a[j],a[k]
            sign=-sign
        pivot=a[j][j]
        for row in a[j+1:]:
            left=row[j]
            for i in range(j+1,len(a)):
                row[i],r=divmod(row[i]*pivot-left*a[j][i],previous)
                assert not r
            row[j]=0
        previous=pivot
    return abs(sign*a[-1][-1])


def s1_cert7():
    def seq(i):
        return [(-1)**k*comb(49,k)//49 for k in range(i,49,7)]
    def multiply(a,b,k):
        return sum(x*b[k-i] for i,x in enumerate(a) if 0<=k-i<len(b))
    def minor(i):
        a,b,c=[seq(i+t) for t in range(3)]
        return [multiply(a,c,k)-multiply(b,b,k) for k in range(13)]
    results=[]
    for i in (3,4):
        columns=[([0]*k+row+[0]*(11-k)) for row in (minor(1),minor(i)) for k in range(12)]
        results.append(determinant(list(map(list,zip(*columns)))))
    assert tuple(x.bit_length() for x in results)==(1387,1377)
    assert gcd(*results)==2**26*5**13*7**144
    print("Two Sylvester determinant sizes 1387 and 1377; gcd 2^26 * 5^13 * 7^144")


def floor_sum(n,m,a,b):
    total=0
    while True:
        qa,a=divmod(a,m)
        qb,b=divmod(b,m)
        total+=qa*n*(n-1)//2+qb*n
        q,r=divmod(a*n+b,m)
        if q==0:
            return total
        n,b,m,a=q,r,a,m


def s2_orders():
    for p,k,g,d,exps,xy,entry in [
        (86093443,16,9,24212572,(16,16),(2737,-4450),45991),
        (258280327,17,25,104564853,(15,17),(3773,7596),132861),
        (411782264189299,30,9,84686327651192,(30,30),(387559,-13959020),87538746639),
    ]:
        h=3**k
        assert p==2*h+1 and gcd(pow(g,h//3,p)-1,p)==1 and pow(g,h,p)==1 and (h+1)**2>p
        for a,e in zip((9,25),exps):
            assert pow(a,3**e,p)==1 and pow(a,3**(e-1),p)!=1
        assert pow(g,d,p)==34-g and 0<=d<h
        assert pow(9,(3**exps[0]+1)//2,p)==p-3
        x,y=xy
        assert pow(9,x,p)*pow(25,y,p)%p==1
        r=max(abs(x),abs(y))-1
        count=floor_sum(r,h,d,d+r)-floor_sum(r,h,d,d-r-1)
        assert count==0 and r<h
        j=h.bit_length()-1
        cost=(j+1)*(1+j.bit_length())**2
        assert entry==h//cost+1
        assert (entry-1)*cost<=h<entry*cost and h*(p.bit_length()-1)<h*entry*cost
        assert 2**j<64*entry*(1+j.bit_length())**2
        assert 2**j<2*entry*(j+1)**2 and entry>=k and r>=1
        print(p,"orders",exps,"log",d,"shortest radius",r+1,"entry",entry)


def s2_endpoints():
    def cost(k):
        j=(3**k).bit_length()-1
        return (j+1)*(1+j.bit_length())**2
    points=[]
    for k in range(1,31):
        h=3**k
        for m in range(1,isqrt(isqrt(isqrt(h)))+1,2):
            p=1+2*m*h
            if p>10**7:
                points.append((k,m,p))
    hits=[(k,m) for k,m,p in points if all(pow(g,3**k,p)==1 for g in (9,25))
          and any(pow(g,3**(k-1),p)!=1 for g in (9,25))]
    assert (len(points),len({p for _,_,p in points}),hits)==(217,154,[(16,1),(17,1),(30,1)])
    assert 3**32//cost(32)==741504677411
    assert 3**31//(21*cost(31))==12005313824
    assert (2*3**31+1)%5==0 and 3**31<84**8
    assert all(m<=21*(1+(m.bit_length()-1)//2) for m in range(1,64,2))
    tail=sum(F(1,3**i) for i in range(31,43) if gcd(2*3**i+1,35)==1)/(1-F(1,3**12))
    assert tail==F(21529,27354695810095066140)
    print("217 pairs / 154 moduli; exact caps 741504677411 and 12005313824; tail",tail)


def trace(p,c,z,ell):
    h,k=[len(orbit(g,p)) for g in (9,25)]
    a,b=strip(h,ell),strip(k,ell)
    counts=Counter((i%a,j%b) for i,j in fibre(p,c,z))
    return lambda x,y:F(counts[x%a,y%b],(h//a)*(k//b))


def weighted(bad,delta):
    alpha=F(sum(bad),len(bad))
    bad_mass=max(F(0),(alpha-delta)/(1-delta))
    return [bad_mass/sum(bad) if hit else (1-bad_mass)/(len(bad)-sum(bad)) for hit in bad]


def s3_private():
    c=(0,0)
    f=trace(43,c,7,7)
    seen=[]
    for z,joint in [(4,193),(6,223)]:
        g=trace(211,c,z,7)
        result=0
        conditional=[]
        for a,b in product(range(3),repeat=2):
            points=list(product(range(a,15,3),range(b,15,3)))
            local=weighted([val(31,c,*x)==14 for x in points],F(1,4))
            vals=[g(*x) for x in points]
            result+=sum(w*f(*x)*v for x,w,v in zip(points,local,vals))/9
            conditional.append((a,f(a,b),sum(w*v for w,v in zip(local,vals)),sum(vals)/25))
        summary=[(sum(u for j,u,_,_ in conditional if i==j)/3,
                  sum(v for j,_,v,_ in conditional if i==j)/3,
                  sum(h for j,_,_,h in conditional if i==j)/3) for i in range(3)]
        assert all(v==h for _,v,h in summary)
        assert sum(u*v for u,v,_ in summary)/3==F(208,2160900)
        assert result==F(joint,2160900)
        seen.append(summary)
    assert seen[0]==seen[1]
    print("Equal shared conditional means; exact joints 193/2160900 and 223/2160900")


def s3_union():
    c=(1,0)
    low=[tuple(strip(len(orbit(g,p)),5) for g in (9,25)) for p in (151,271)]
    shape=[lcm(9,*axis) for axis in zip(*low)]
    points=list(product(*map(range,shape)))
    bad=[val(7,c,*x)==0 or val(19,c,*x)==1 for x in points]
    f,g=[trace(p,c,0,5) for p in (151,271)]
    products=[f(*x)*g(*x) for x in points]
    support={(a%9,b%9) for (a,b),v in zip(points,products) if v>0}
    assert F(sum(bad),len(bad))==F(29,81) and len(support)==9
    assert sum(val(7,c,*x)==0 or val(19,c,*x)==1 for x in support)==3
    haar=sum(products)/len(points)
    actual=sum(w*v for w,v in zip(weighted(bad,F(1,4)),products))
    assert (haar,actual,actual/haar)==(F(1,3375),F(89,293625),F(89,87))
    print("Whole bad union alpha=29/81 beta=1/3; actual/Haar=89/87")


def s4_removed():
    p,H=86093443,3**16
    assert p==2*H+1 and all(pow(g,H,p)==1 and gcd(pow(g,H//3,p)-1,p)==1 for g in (9,25))
    assert (H+1)**2>p and pow(9,(H+1)//2,p)==p-3
    j=H.bit_length()-1
    lam=2**31
    L=1+j.bit_length()
    T=lam*(j+1)*L**2
    assert T>H and p.bit_length()-1<T
    assert 2**j<32*lam*L**2 and F(2**j,lam*(j+1)**2)==F(1,43264)
    assert 16<=lam
    assert F(40,lam)<F(1,H)
    print("Removed budget",F(40,lam),"< singleton residual",F(1,H),"; not a whole-round bound")


def s5_witness():
    c=(0,0)
    assert [fibre(p,c,z) for p,z in [(7,2),(31,5),(271,1)]]==[[(0,0)],[(9,0)],[(9,18)]]
    f,g=trace(31,c,5,5),trace(271,c,1,5)
    points=list(product(range(3),range(27)))
    bad=[val(7,c,*x)==2 for x in points]
    assert sum(bad)==9
    assert all(hit or f(*x)==g(*x)==0 for hit,x in zip(bad,points))
    assert sum(f(*x) for x in points)==F(9,5) and sum(g(*x) for x in points)==F(1,5)
    assert sum(f(*x)*g(*x) for x in points)==F(1,25)
    for n in (2,10,1000):
        weights=weighted(bad,F(n-1,9*n))
        left,right,join=[sum(w*fn(*x) for x,w in zip(points,weights))
                         for fn in (f,g,lambda a,b:f(a,b)*g(a,b))]
        assert left*right>0 and join==F(1,225*(8*n+1)) and join/(left*right)==8*n+1
    assert all(w*f(*x)==w*g(*x)==0 for x,w in zip(points,weighted(bad,F(1,9))))
    print("7/31/271: positive denominator at n=2,10,1000; exact support implies general formula; endpoint vanishes")


def s5_minimality():
    dims={p:tuple(len(orbit(g,p)) for g in (9,25)) for p in range(7,272,4) if prime(p)}
    highest={p:top(lcm(*d)) for p,d in dims.items()}
    cases=0
    scopes=defaultdict(set)
    for r,p in product(dims,repeat=2):
        if highest[r]>=highest[p] or any(strip(n,highest[p])%m for m,n in zip(dims[r],dims[p])):
            continue
        left,right=orbit(9,p),orbit(25,p)
        for c in product(range(2),repeat=2):
            masks=[0]*p
            for i,j in product(range(len(left)),range(len(right))):
                target=(3**c[0]*left[i]+5**c[1]*right[j])%p
                masks[target]|=1<<val(r,c,i%dims[r][0],j%dims[r][1])
            cases+=p
            for mask in masks:
                if mask.bit_count()==1:
                    scopes[r,highest[p],c,mask].add(p)
    triples={(r,p,q) for (r,_,_,_),group in scopes.items() for p,q in combinations(sorted(group),2)}
    configurations=sum(highest[r]<highest[p]==highest[q] for p,q in combinations(dims,2) for r in dims)
    assert len(dims)==30 and cases==6100 and configurations==166
    assert triples=={(7,31,271)}
    print("Bounded three-prime support screen: 30 primes, 166 configurations, 6100 labels including zero; only 7/31/271")


if __name__=="__main__":
    globals()[sys.argv[1]]()
