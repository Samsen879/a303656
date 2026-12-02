"""Additional exact checks for the common-base, full-pivot and repeat-term audits."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parent


def det(v, w):
    return v[0]*w[1]-v[1]*w[0]


def dot(v, w):
    return v[0]*w[0]+v[1]*w[1]


def norm(v):
    return dot(v,v)


def subtract(a,b):
    return a[0]-b[0],a[1]-b[1]


@cache
def reps(k):
    if k<0:
        return ()
    # Enumerate by the smaller coordinate, as opposed to scanning all pairs.
    return tuple((x,y) for x in range(isqrt(k//2)+1)
                 if (y:=isqrt(k-x*x))**2+x*x==k)


def projection():
    api=runpy.run_path(str(ROOT/"sources/2800/base_projection.py"))
    comparisons=0
    for shifts in ((2,6,8),(2,28,86),(8,26,28),(1,5,19),(1,7,12)):
        for lo,hi in ((Fraction(-1,3),Fraction(143,4)),
                      (Fraction(143,4),Fraction(409,4)),
                      (Fraction(shifts[-1]-1,1),Fraction(shifts[-1],1)),
                      (Fraction(shifts[-1],1),Fraction(shifts[-1],1))):
            for a_cut,b_cut in ((1,1),(9,7),(29,24)):
                want=set()
                for n in range(lo.__floor__()+1,hi.__floor__()+1):
                    for v,m,s in product(*(reps(n-j) for j in shifts[::-1])):
                        d1,d2=subtract(m,v),subtract(s,v)
                        mult=gcd(*d1)
                        if mult==0:
                            continue
                        w=d1[0]//mult,d1[1]//mult
                        b=det(w,d2)
                        if norm(w)>=a_cut and abs(b)>=b_cut:
                            want.add((n,v,m,s,w,mult,b))
                found=list(api["large_sector"](shifts,lo,hi,a_cut,b_cut))
                assert len(found)==len(want) and set(found)==want
                comparisons+=1
    w=(5,3)
    p=(3,2)
    assert det(w,p)==1
    circle={(x,y) for x in range(-58,59) for y in range(-58,59) if x*x+y*y==3400}
    # Compare lattice points with the image of every signed pair of norm 100.
    image={(dot(w,(x,y)),det(w,(x,y))) for x in range(-10,11) for y in range(-10,11)
           if x*x+y*y==100}
    assert image=={(x,y) for x,y in circle if (x-21*y)%34==0}
    assert len(circle)==24 and len(image)==12
    assert (30,50) in image and (30,-50) in circle-image
    stats=Counter()
    results=list(api["pivot_points"]((2,28,86),Fraction(101),Fraction(102),w,1,q=p,stats=stats))
    assert (102,(0,4),(5,7),(0,10),30) in results
    assert (stats["base ordinates"],stats["third norm candidates"])==(1,2)
    alt={(n,v,m,s,b) for n,v,m,s,b in api["pivot_points"]((2,28,86),Fraction(101),Fraction(102),w,1,q=(13,8))}
    assert set(results)==alt
    print(f"Common base: {comparisons} direct signed-sector comparisons, native 24/12 circle and 1/2 lookup controls.")


def pivot():
    panels=0
    brute_box=list(product(range(-8,9),repeat=2))
    for w,q in (((-1,1),(-1,0)),((1,1),(0,1)),((3,-2),(-1,1)),((0,-1),(1,0))):
        assert det(w,q)==1
        A,C,D=norm(w),dot(w,q),norm(q)
        assert A*D-C*C==1
        for a,b,lead,h1,h2 in product(range(-3,4),(-3,-2,-1,1,2,3),(1,2),range(1,5),range(2,7)):
            d1=lead*w[0],lead*w[1]
            d2=a*w[0]+b*q[0],a*w[1]+b*q[1]
            r=h1//lead-lead*A
            v=None
            if h1%lead==0 and r%2==0:
                u=r//2
                numerator=h2-A*a*a-(2*u+2*b*C)*a-b*b*D
                if numerator%(2*abs(b))==0:
                    z=numerator//(2*b)
                    v=(u*q[1]-w[1]*z,w[0]*z-u*q[0])
                    eta=A*a+b*C
                    assert A*norm(d2)==eta*eta+b*b
                    assert 2*b*det(w,v)==A*h2+u*u-b*b-(eta+u)**2
                    assert 2*dot(v,d1)+norm(d1)==h1 and 2*dot(v,d2)+norm(d2)==h2
            brute=[u for u in brute_box
                   if 2*dot(u,d1)+norm(d1)==h1 and 2*dot(u,d2)+norm(d2)==h2]
            assert brute==([v] if v in brute_box else [])
            panels+=1
    w,q=(-1,1),(-1,0)
    for a,numerator in ((0,2),(1,4)):
        b=-2
        assert 6-2*a*a-2*b*a-b*b==numerator
        assert numerator%abs(b)==0
        assert (numerator%(2*abs(b))==0)==(a==1)
    assert 4//-4==-1
    assert reps(0)==((0,0),) and (1,1) in reps(2) and (2,4) in reps(20)
    print(f"Full pivot: {panels} signed chart panels checked against a direct box, including b=-2 parity veto.")


def chi(n):
    return 0 if n%2==0 else 1 if n%4==1 else -1


def pp(p,e):
    return sum(chi(p)**j for j in range(e+1))


def vp(n,p):
    count=0
    while n%p==0:
        count+=1
        n//=p
    return count


def euler_and_density():
    # Solve the exact erratum (0.1) congruence with the radical-enlarged
    # denominator in (0.2). This differs from counting exact valuations.
    panels=0
    for p in (2,3,5,7,13):
        for h,i,j in product((1,2,p,p*p,2*p*p),range(4),range(4)):
            pi,pj=p**i,p**j
            mod=lcm(pi*(p if i else 1),pj*(p if j else 1))
            count=sum(n%pi==0 and (n+h)%pj==0
                      and not (i==0<j and n%p==0)
                      and not (j==0<i and (n+h)%p==0)
                      for n in range(mod))
            expected=1 if i==j==0 else 0
            compatible_pair = i > 0 and j > 0 and h % p**min(i,j) == 0
            compatible_singleton = (i == 0) != (j == 0) and h % p != 0
            if compatible_pair or compatible_singleton:
                expected=Fraction(1,p**max(i,j))
            assert Fraction(count,mod)==expected
            if i==1 and j==0 and h%p==0:
                assert count==0 and any(n%p==0 for n in range(mod))
            panels+=1
        for e in range(27):
            if p==2:
                rhs=1
            elif p%4==3:
                rhs=int(e%2==0)
            else:
                rhs=sum(k*comb(e-i+3,3) for i,k in enumerate((1,4,1)) if e>=i)
            assert pp(p,e)**3==rhs
        if p>2:
            # Good-prime O(1/p) coefficient after the sieve factor.
            assert (pp(p,1)**2 + pp(p,1))-2==1+3*chi(p)
    assert pp(3,1)==0 and pp(3,0)==1  # The positive lower-weight input of New Theorem 6 fails.
    print(f"Repeat terms: diagonal Euler coefficients and {panels} exact Henriot erratum density panels passed.")


def valuations_and_windows():
    U=3**40+5**35
    fibers=defaultdict(list)
    for c,d in product(range(41),range(36)):
        s=3**c+5**d
        if s<=U:
            fibers[s].append((c,d))
    for labels in fibers.values():
        for (c,d),(cp,dp) in combinations(labels,2):
            assert d>dp and c<cp
            assert c==vp(5**(d-dp)-1,3) and dp==vp(3**(cp-c)-1,5)
            assert c==(0 if (d-dp)%2 else 1+vp((d-dp)//2,3))
            assert dp==(0 if (cp-c)%4 else 1+vp((cp-c)//4,5))
    assert fibers[28]==[(1,2),(3,0)]
    for lo,hi,want in ((Fraction(0),Fraction(107,4),(70,468,252)),
                       (Fraction(107,4),Fraction(107,2),(333,2460,2166))):
        a,b=lo.__floor__(),hi.__floor__()
        totals=Counter()
        for n in range(a+1,b+1):
            lifted=[(k,xy) for k,v in fibers.items() if k<=n for _ in v for xy in reps(n-k)]
            totals.update(len({x[0],y[0],z[0]}) for x,y,z in product(lifted,repeat=3))
        assert tuple(totals[i] for i in (1,2,3))==want
        for s in range(b+2):
            direct=sum(n>=s for n in range(a+1,b+1))
            assert direct==max(0,b-s+1)-max(0,a-s+1)
    for n in (10,28,52):
        assert Fraction(4*n-1,4)<n<=Fraction(n) and not Fraction(n)<n<=Fraction(4*n+1,4)
    assert 3*len(reps(50))**2*len(reps(0))==12
    assert 3*len(reps(50))*len(reps(0))**2==6
    print("Native labels: valuation identities, both integer-cut cube ledgers and the 12/6 zero-atom orientations passed.")


if __name__=="__main__":
    assert __debug__
    projection()
    pivot()
    euler_and_density()
    valuations_and_windows()
