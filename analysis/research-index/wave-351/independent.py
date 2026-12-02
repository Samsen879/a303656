"""Additional exact controls for Frobenius swapping, quadratic bands and rank-one geometry."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parent


def det(m):
    a, b, c, d = m
    return a*d-b*c


def square_sum(v):
    return sum(x*x for x in v)


def flip(m, slot, mod):
    return tuple((n + (2 if mod == 4 else 30)) % mod if i == slot else n
                 for i, n in enumerate(m))


def frobenius():
    slots = {(1,0,0,1):1, (0,1,1,0):0}
    hist = Counter()
    for m in product(range(4), repeat=4):
        p = tuple(x % 2 for x in m)
        if p not in slots:
            continue
        for factor in (1,3,5,7):
            assert square_sum((factor*m[0],factor*m[1],*m[2:])) % 8 == square_sum(m) % 8
        slot = slots[p]
        peer = flip(m, slot, 4)
        assert flip(peer, slot, 4) == m and det(peer) % 4 == det(m) % 4
        assert tuple(x%2 for x in peer) == p
        assert square_sum(peer) % 8 == (square_sum(m)+4) % 8
        hist[p,det(m)%4,square_sum(m)%8] += 1
    assert hist == {(p,d,f):4 for p in slots for d in (1,3) for f in (2,6)}
    bad = (1,0,1,1)
    peer = flip(bad,1,4)
    assert (det(bad)%4,det(peer)%4,square_sum(bad)%8,square_sum(peer)%8) == (1,3,3,7)
    for pinned in ((3,0,0,1),(1,0,1,1),(1,3,2,7),(6,3,2,10),(5,5,1,4)):
        lifts = [range(r,60,15) for r in pinned]
        counts = Counter()
        primitive = any(pinned[i]%3 for i in (0,1)) and any(pinned[i]%5 for i in (0,1))
        for m in product(*lifts):
            p = tuple(x%2 for x in m)
            if p in slots:
                peer = flip(m,slots[p],60)
                assert flip(peer,slots[p],60) == m
                assert tuple(x%15 for x in peer) == pinned and det(peer)%60 == det(m)%60
                f = square_sum(m)%8
                assert square_sum(peer)%8 == (f+4)%8
                counts[p,det(m)%60,f,primitive] += 1
        assert len(counts) == 8 and set(counts.values()) == {4}
        assert all(d%2 and d%15 == det(pinned)%15 for _,d,_,_ in counts)
    assert not any(x%3 for x in (33,0))
    for u,v,n in (((1,1),(0,0),28),((0,2),(1,1),30)):
        x,y = (a-b for a,b in zip(u,v))
        s,t = (a+b for a,b in zip(u,v))
        m=((x+y)//2,(x-y)//2,(t-s)//2,(t+s)//2)
        assert det(m) == 1 and square_sum(m)//2-1 == n-28
    assert 3**1+5**2 == 3**3+5**0 == 28
    print("Frobenius: exhaustive mod-4 fibers, five mod-15 lift controls, native offsets and both countercontrols passed.")


def norm_fiber(n):
    if n<0:
        return []
    result=[]
    for x in range(isqrt(n//2)+1):
        y=isqrt(n-x*x)
        if x*x+y*y==n:
            result.append((x,y))
    return result


def quadratic():
    chart=runpy.run_path(str(ROOT/"sources/2797/quadratic_chart.py"))
    compressed=chart["quadratic_progressions"]
    cases=0
    for a,v,c,m in product(range(1,8),range(-6,7),range(-6,7),range(1,61)):
        progressions=compressed(a,v,c,m)
        assert all(m%p==0 and 0<=r<p for r,p in progressions)
        union=[x for r,p in progressions for x in range(r,m,p)]
        truth=[x for x in range(m) if (a*x*x+v*x+c)%m==0]
        assert sorted(union)==truth
        cases+=1
    w=(-1,1)
    q=chart["companion"](w)
    assert w[0]*q[1]-w[1]*q[0]==1
    C=-q[0]+q[1]
    assert C==1
    L,U=Fraction(20001,4),Fraction(20001,2)
    lower,upper=L.__floor__()-27,U.__floor__()-28
    dl=isqrt(2*lower-1)+1
    dh=isqrt(2*upper)
    disk_limit=8*(U.__floor__()-2)
    bands=hits=0
    obstruction=None
    for b in range(-100,101):
        if abs(b)<16:
            continue
        roots={i for i in range(abs(b)) if (2*i*i-26)%abs(b)==0}
        admissible=[]
        # A bound on |2a+bC| follows solely from the relaxed difference disk.
        # Impose the base norm range by direct squared inequalities on d.
        for a in range(-250,251):
            eta=2*a+b*C
            if eta*eta+b*b>disk_limit:
                continue
            numerator=52-b*b-eta*eta
            if not 2*abs(b)*dl<=abs(numerator)<=2*abs(b)*dh:
                continue
            admissible.append(a)
        assert all(-250<a<250 for a in admissible)
        accepted=[a for a in admissible if a%abs(b) in roots]
        bands+=len(admissible)
        hits+=len(accepted)
        if b==-79:
            obstruction=(admissible,roots,accepted)
    assert obstruction==([*range(-23,-9),*range(89,103)],{31,48},[])
    direct=[]
    for n in range(L.__floor__()+1,U.__floor__()+1):
        for v,u,s in product(*(norm_fiber(n-k) for k in (28,26,2))):
            if (u[0]-v[0],u[1]-v[1])==w:
                b=-(s[1]-v[1])-(s[0]-v[0])
                if 16<=abs(b)<=100:
                    direct.append((n,v,u,s,b))
    assert (bands,hits,len(direct))==(3936,104,3)
    assert set(direct)==set(chart["pivot_points"]((2,26,28),L,U,w,1,
               [b for b in range(-100,101) if 16<=abs(b)]))
    print(f"Quadratic chart: {cases} exhaustive small residue tests and direct 3936/104/3 native band, including b=-79 zero hits.")


def line():
    panels=0
    for wx,wy in product(range(0,6),range(-5,6)):
        if gcd(wx,wy)!=1 or wx==0 and wy<=0:
            continue
        A=wx*wx+wy*wy
        ux,uy=next((a,b) for a,b in product(range(-6,7),repeat=2) if a*wx+b*wy==1)
        parameters={(x,y):ux*y-uy*x for x,y in product(range(-7,8),repeat=2)}
        for x,y in parameters:
            q=x*wx+y*wy
            z=parameters[x,y]
            assert (x,y)==(q*ux-z*wy,q*uy+z*wx)
            assert A*(x*x+y*y)==q*q+(wx*y-wy*x)**2
            for m1,m2 in ((-1,-2),(-1,3),(3,-2),(1,2)):
                h1=(x+m1*wx)**2+(y+m1*wy)**2-x*x-y*y
                h2=(x+m2*wx)**2+(y+m2*wy)**2-x*x-y*y
                assert h1==m1*(2*q+m1*A) and h2==m2*(2*q+m2*A)
                assert m1*h2-m2*h1==m1*m2*(m2-m1)*A
            panels+=1
    for z in range(-12,31):
        v=(z,z)
        u=(z-1,z+1)
        s=(z-2,z+2)
        assert all(0<=a<=b for a,b in (v,u,s)) == (z>=2)
        assert (square_sum(u)-square_sum(v),square_sum(s)-square_sum(v))==(2,8)
    assert 10+square_sum((3,3))==28
    for t in (10,28):
        for lo,hi in ((Fraction(t*4-1,4),Fraction(t)),(Fraction(t),Fraction(t*4+1,4))):
            assert (lo<t<=hi)==(max(0,lo.__floor__()-t+1)<=0<=hi.__floor__()-t)
    print(f"Rank-one line: {panels} signed unimodular parameter controls, native ray and exact zero endpoints.")


if __name__=="__main__":
    assert __debug__
    frobenius()
    quadratic()
    line()
