"""Independent exact arithmetic controls for the weighted progression and boundary rows."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm
from pathlib import Path
import sys

SRC=Path(__file__).resolve().parent/'sources'
sys.path[:0]=[str(SRC/'2839'),str(SRC/'2843')]
import totient_stage as ts
import boundary as bd


def phi(n):
    return sum(gcd(k,n)==1 for k in range(n))


def prime_factors(n):
    return [p for p in range(2,n+1) if n%p==0 and all(p%d for d in range(2,isqrt(p)+1))]


def density(scale,m,a):
    factors=set(prime_factors(scale))|set(prime_factors(m))
    ans=F(phi(scale),m)
    for p in sorted(factors):
        ans*=F(p*p,p*p-1)
        if scale%p and a%p==0:
            ans*=1-F(1,p)
    return ans


def progression_test():
    # Directed inverse-zeta interval from positive sums and the integral test.
    J=256
    s=sum((F(1,i*i) for i in range(1,J+1)),F())
    lo,hi=1/(s+F(1,J)),1/(s+F(1,J+1))
    count=0
    for scale,m in ((1,1),(2,60),(12,60),(15,18),(42,12),(7,15),(28,49)):
        vals=[0]+[phi(scale*n) for n in range(1,77)]
        for a in sorted({0,1,2,m//3,m//2,m-1}):
            A=density(scale,m,a)
            assert ts.density_factor(scale,m,a)==A
            for Z in (F(0),F(2,3),F(1),F(39,4),F(16),F(119,4),F(76)):
                prefix=sum(vals[i] for i in range(1,int(Z)+1) if (i-a)%m==0)
                assert prefix==ts.totient_prefix(scale,m,a,Z)
                bound=phi(scale)*Z*(1+2*sum((F(1,i) for i in range(1,int(Z)+1)),F()))
                assert max(abs(prefix-A*c*Z*Z/2) for c in (lo,hi))<=bound
                count+=1
    for scale,m,b in product((0,2,5,7,18,30),(1,4,12,15,18,60),range(-1,33)):
        roots={x for x in range(m) if (scale*x-b)%m==0}
        reduced=ts.reduce_pin(scale,b,m)
        assert roots==({x for x in range(m) if (x-reduced[0])%reduced[1]==0} if reduced else set())
    for a in range(15):
        d=gcd(a,15)
        e=15//d
        for scale,want in ((1,F(1,2880)),(2,F(4,3*2880))):
            assert density(scale,15,a)/(e*e*d*phi(d))==want
        assert all(density(2,60,x)==density(2,15,a)/4 for x in range(a,60,15))
    # Independent signed BV profile, using rational interval endpoints and an isolated atom.
    L,U=F(4),F(34)
    def f(n):
        return -2 if n==L else 3 if n==16 else -1 if n<16 else F(1,3) if n<U else F(4,3)
    integ=-F(16**2-L**2,2)+F(U**2-16**2,6)
    variation=1+4+F(8,3)+1
    A=density(2,6,4)
    B=phi(2)*U*(1+2*sum((F(1,i) for i in range(1,int(U)+1)),F()))
    cut={}
    for lc,rc in product((False,True),repeat=2):
        got=sum(phi(2*n)*f(n) for n in range(int(L),int(U)+1)
                if n%6==4 and (n>L or lc) and (n<U or rc))
        assert max(abs(got-A*integ*q) for q in (lo,hi))<=B*(abs(f(L))+abs(f(U))+variation)
        cut[lc,rc]=got
    assert cut[True,True]-cut[False,True]==phi(8)*f(L)
    assert cut[True,True]-cut[True,False]==phi(68)*f(U)
    # Physical class and actual fixed part, including the unit substitution countercontrol.
    assert ts.reduce_pin(5,80,60)==(4,12)
    assert [x for x in range(60) if x%12==4 and x%15==1]==[16]
    assert ts.merge_pins((4,12),(1,15))==(16,60) and ts.reduce_pin(5,81,60) is None
    assert (density(2,60,20),density(2,60,16))==(F(1,48),F(5,192))
    assert phi(2*20)==16 and phi(20)==8
    print(f'PASS #2839 {count} direct-gcd prefixes with directed harmonic bounds; nonunit pins, all 60 lifts, signed singleton and density mutation')


def matrix(u,v):
    x,y=u[0]-v[0],u[1]-v[1]
    X,Y=u[0]+v[0],u[1]+v[1]
    if x%2!=y%2:
        raise AssertionError('odd gap in even-gap chart')
    if x%2:
        return 'O',((x+y)//2,(x-y)//2,(Y-X)//2,(X+Y)//2)
    return 'E',(x//2,y//2,-Y//2,X//2)


def norm(v):
    return sum(x*x for x in v)


def physical_cuts(n):
    x=F(n)+F(3,4)
    y=F(n,2)+F(1,4)
    bounds=((0,int(x)),(int(x),int(2*x)),(int(y),int(2*y)))
    assert [l<n<=u for l,u in bounds]==[True,False,True]
    return bounds


def literal_totient_charts():
    for s,t,n,u,v,want in (
        (2,10,308,(9,15),(3,17),('E',2,8,4)),
        (4,14,248,(10,12),(3,15),('O',1,20,16)),
        (2,652,2828,(15,51),(24,40),('O',13,5,4)),
        (2,652,3548,(39,45),(36,40),('O',5,16,16)),
    ):
        assert norm(u)==n-s and norm(v)==n-t and n%60==8
        chart,(a,b,c,d)=matrix(u,v)
        det=a*d-b*c
        if chart=='E':
            assert det==(t-s)//4 and -c>max(abs(a),abs(b),abs(d))
            g,pivot=gcd(c,d),-c
        else:
            assert det==(t-s)//2 and d>max(abs(a),abs(b),abs(c))
            g,pivot=gcd(c,d),d
        A=pivot//g
        scale=1 if chart=='E' else 2
        M=60 if (t-s)%4==2 else 15
        assert (chart,g,A,phi(scale*A))==want
        assert ts.totient_prefix(scale,M,A,F(A))==phi(scale*A)
        assert ts.totient_prefix(scale,M,A,F(A)-F(1,100))==0
        bounds=physical_cuts(n)
        assert [h-l for l,h in bounds]==[n,n+1,n//2]
    print('PASS #2839 four authentic even/odd chart vectors, actual totient weights and exact physical denominators')


max_norm=4200
reps={}
for i in range(isqrt(max_norm)+1):
    for j in range(i,isqrt(max_norm-i*i)+1):
        reps.setdefault(i*i+j*j,[]).append((i,j))


def norm_rows(s,t,L,U,m,residue):
    for n in range(max(t,int(L//1)+1),int(U//1)+1):
        if n%m==residue%m:
            for u,v in product(reps.get(n-s,()),reps.get(n-t,())):
                yield n,u,v


def classified(s,t,L,U,m,residue):
    records=set()
    for n,u,v in norm_rows(s,t,L,U,m,residue):
        chart,entries=matrix(u,v)
        a,b,c,d=entries
        assert a*d-b*c==(t-s)//(4 if chart=='E' else 2)
        top=max(map(abs,entries))
        indices=[i for i,x in enumerate(entries) if abs(x)==top]
        if len(indices)>1:
            records.add((n,u,v,chart,'zero tie' if v==(0,0) else 'diagonal tie'))
        elif gcd(top,entries[indices[0]^1])==top:
            records.add((n,u,v,chart,'A=1'))
    return records


def boundary_controls():
    for s,t,n,chart,reason in ((4,8,8,'E','zero tie'),(6,8,8,'O','zero tie'),
        (6,128,128,'O','zero tie'),(6,86,248,'E','diagonal tie'),
        (4,32,68,'E','A=1'),(6,128,1928,'O','A=1')):
        for L,U in physical_cuts(n):
            got=classified(s,t,L,U,60,8)
            assert any(r[0]==n and r[-2:]==(chart,reason) for r in got)==(L<n<=U)
            assert got=={(r.n,r.first,r.second,r.chart,r.reason) for r in bd.boundaries(s,t,L,U)}
            if (s,t,n)==(6,128,128) and L<n<=U:
                a,b,c,d=matrix(next(r[1] for r in got if r[0]==n),(0,0))[1]
                assert a==d and b*c==-25
    gaps=range(2,130,2)
    for h in gaps:
        s,t=4,4+h
        for offset in range(4):
            j=(t+offset)%4+4*((h//2)%15)
            L,U=F(2*t-1,2),F(780)+F(1,3)
            got=classified(s,t,L,U,60,j)
            assert got=={(r.n,r.first,r.second,r.chart,r.reason) for r in bd.boundaries(s,t,L,U,60,j)}
            orig=sum(1 for _ in norm_rows(s,t,L,U,60,j))
            total=cap=0
            for sign,a,b,l,u,m,r in bd.mod60_components(s,t,L,U,j):
                exact=classified(a,b,l,u,m,r)
                assert exact=={(p.n,p.first,p.second,p.chart,p.reason) for p in bd.boundaries(a,b,l,u,m,r)}
                c=bd.boundary_cap(a,b,l,u,m,r)
                assert len(exact)<=c and b-a<=h
                total+=sign*sum(1 for _ in norm_rows(a,b,l,u,m,r))
                cap+=c
            assert total==orig and cap==bd.component_cap(s,t,L,U,j)
            assert max(0,cap-2)**2<=36*h
    a,b,c=(1,2),(3,0),(1,3)
    labels=[3**i+5**j for i,j in (a,b,c)]
    assert labels==[28,28,128] and len({a,b,c})==3
    assert sum(len(classified(s,128,127,128,60,8)) for s in labels[:2])==4
    print('PASS #2843 six authentic native boundary atoms, 256 independent signed reductions, exact widths and four repeated-label records')


if __name__=='__main__':
    assert __debug__
    progression_test()
    literal_totient_charts()
    boundary_controls()
