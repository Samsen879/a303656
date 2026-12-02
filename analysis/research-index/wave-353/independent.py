"""Independent arithmetic for the projected lattice and the full third-moment controls."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import gcd, isqrt, prod


def dot(w,z):
    return w[0]*z[0]+w[1]*z[1]


def det(w,z):
    return w[0]*z[1]-w[1]*z[0]


def norm(z):
    return dot(z,z)


def lattice():
    panel=0
    for wx,wy in product(range(-4,5),repeat=2):
        A=wx*wx+wy*wy
        if gcd(wx,wy)!=1:
            continue
        w=(wx,wy)
        q=next(z for z in product(range(-5,6),repeat=2) if det(w,z)==1)
        C=dot(w,q)
        assert (C*C+1)%A==0
        for X,Y in product(range(-9,10),repeat=2):
            # Invert the two coordinates by the adjugate, without a companion.
            numerator=(wx*X-wy*Y,wy*X+wx*Y)
            integral=all(k%A==0 for k in numerator)
            assert integral==((X-C*Y)%A==0)==((Y+C*X)%A==0)
            if integral:
                z=tuple(k//A for k in numerator)
                assert (dot(w,z),det(w,z))==(X,Y) and X*X+Y*Y==A*norm(z)
                for i in (-3,0,5):
                    q2=q[0]+i*wx,q[1]+i*wy
                    B=dot(w,q2)
                    quotient=(X-B*Y)//A
                    assert z==(quotient*wx+Y*q2[0],quotient*wy+Y*q2[1])
            panel+=1

    w,q,v,m,s=(5,3),(3,2),(0,4),(5,7),(0,10)
    A,C=norm(w),dot(w,q)
    X,Y=dot(w,s),det(w,s)
    u,rho=dot(w,v),det(w,v)
    b=Y-rho
    a=(X-u-C*b)//A
    assert (X,Y,u,rho,a,b)==(30,50,12,20,-18,30)
    assert norm(v)+86==norm(m)+28==norm(s)+2==102
    dx,dy=s[0]-v[0],s[1]-v[1]
    for i in (-3,0,5):
        q2=q[0]+i*w[0],q[1]+i*w[1]
        a2=a-i*b
        assert (dx,dy)==(a2*w[0]+b*q2[0],a2*w[1]+b*q2[1])
        assert 84-norm((dx,dy))-2*a2*u==2*b*dot(v,q2)
    xnegative,ynegative=(30,-50)
    assert xnegative*xnegative+ynegative*ynegative==3400
    assert (xnegative-C*ynegative)%A!=0 and (xnegative-u)**2+(ynegative-rho)**2<4*A*100
    assert [y for y in range(-24,25) if (y+C*u)%A==0 and u*u+y*y==A*16]==[20]
    assert 3**1+5**2==3**3+5**0==28
    print(f"Projection: {panel} signed adjugate panels, basis changes, and the 30,+/-50 native controls passed.")


def powers(p,stop):
    x=1
    while x<=stop:
        yield x
        x*=p


def chi4(p):
    return 0 if p==2 else 1 if p%4==1 else -1


def divisor_weight(k):
    return sum(0 if d%2==0 else 1 if d%4==1 else -1 for d in range(1,k+1) if k%d==0)


def progression_forms(shifts,lo,hi,q,j):
    points=[n for n in range(max(lo,max(shifts))+1,hi+1) if n%q==j]
    if not points:
        return None
    d=[gcd(q,j-s) for s in shifts]
    if 3 in d:
        return None
    M=(hi-lo+q-1)//q+1
    first=points[0]
    assert points==[first+q*k for k in range(len(points))] and len(points)<=M
    form=[(q//di,(first-s-q*(M+1))//di) for s,di in zip(shifts,d)]
    assert all(gcd(a,b)==1 for a,b in form)
    for r in range(M):
        values=[a*(M+r+1)+b for a,b in form]
        assert [di*k for di,k in zip(d,values)]==[first+q*r-s for s in shifts]
        assert all(k>0 for k in values)
    return form


def corrected_density(p,forms,es):
    e=max(es)
    modulus=p**(e+1)
    if e==0:
        return Fraction(1)
    count=0
    for k in range(modulus):
        values=[a*k+b for a,b in forms]
        included=all(v%p**power==0 for v,power in zip(values,es))
        excluded=all(power>0 or v%p!=0 for v,power in zip(values,es))
        count+=included and excluded
    return Fraction(count,modulus)


def prime_forms():
    for k in range(1,350):
        assert divisor_weight(9*k)==divisor_weight(k)
    panels=0
    for shifts in ((2,4,6),(2,10,28),(8,26,28),(2,28,86)):
        for q in (1,9):
            for j in range(q):
                forms=progression_forms(shifts,70,102,q,j)
                assert (forms is None)==any(gcd(q,j-s)==3 for s in shifts)
                if forms is None:
                    continue
                gaps=prod(t-s for s,t in combinations(shifts,2))
                for p in (2,3,5,7,13):
                    root_sets=[{z for z in range(p) if (a*z+b)%p==0} for a,b in forms]
                    assert all(len(r)<=1 for r in root_sets)
                    if q==1 and shifts==(2,4,6):
                        if p==3:
                            assert set.union(*root_sets)=={0,1,2}
                        if p==2:
                            assert len(set.union(*root_sets))==1
                    if (q*gaps)%p:
                        assert len(set.union(*root_sets))==3
                    for es in product(range(3),repeat=3):
                        mass = corrected_density(p,forms,es)
                        e = max(es)
                        assert mass in (0,Fraction(1,p**e))
                        if (q*gaps)%p and sum(x>0 for x in es)>1:
                            assert mass==0
                        panels+=1
    for p in (5,7,13,19):
        f=1+chi4(p)
        assert (1-Fraction(3,p))*(1+Fraction(3*f,p))==1+Fraction(3*chi4(p),p)-Fraction(9*f,p*p)
    print(f"Primitive linears: {panels} exact corrected densities, fixed prime 3 and good-prime cancellation passed.")


@cache
def reps(n):
    if n<0:
        return ()
    return tuple((x,y) for x in range(isqrt(n//2)+1)
                 if (y:=isqrt(n-x*x))**2+x*x==n)


def ordinary_cubes():
    phase_counts=tuple(sum(gcd(9,j-(3**c+5**d))!=3 for c in range(2,8) for d in range(6)) for j in range(9))
    assert phase_counts==(36,24,24,36,24,24,36,24,24)
    cuts=((0,26),(26,53))
    all_classes=((24,48,12,24,24,30,54,6,30),(384,204,120,234,108,78,462,276,300))
    for (lo,hi),expect in zip(cuts,all_classes,strict=True):
        classes=[0]*9
        labels=[a+b for a,b in product(powers(3,hi),powers(5,hi)) if a+b<=hi]
        for n in range(lo+1,hi+1):
            witnesses=[(s,r) for s in labels for r in reps(n-s)]
            assert all(gcd(9,n-s)!=3 for s,_ in witnesses)
            classes[n%9]+=sum(len({a[0],b[0],c[0]})==3 for a,b,c in product(witnesses,repeat=3))
        assert tuple(classes)==expect
    assert (1,1) in reps(28-26) and (2,4) in reps(28-8) and reps(0)==((0,0),)
    distinct_atom_total=2*6*len(reps(20))*len(reps(2))*len(reps(0))
    assert distinct_atom_total==12 and 27<28<=28 and not 28<28<=29
    print("Original ordered cube classes, mod-9 label phases, and the doubled zero atom at n=28 passed.")


if __name__=="__main__":
    assert __debug__
    lattice()
    prime_forms()
    ordinary_cubes()
