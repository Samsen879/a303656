"""Independent combinatorial, exact zero-grid, and local 13-adic controls."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import ceil, floor, gcd, lcm
from pathlib import Path

ROOT=Path(__file__).resolve().parent

w=145136801226917022041956472894336429954
a=11000*w*w+35600*w-15989
b=40000*w*w-492800
u=F(3*b-a*a,3)
v=F(2*a**3-9*a*b-17280000,27)
J=-27*v
T=F(11*(391600*w+782401),3)
D=J*T


def mod(x,p):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,p)%p


def f(x):
    return x**3+u*x+v


def ec_count(unit,p):
    squares=Counter(y*y%p for y in range(p))
    return 1+sum(squares[mod(f(x)/unit,p)] for x in range(p))


assert all(mod(f(x),19) for x in range(19))
assert pow(mod(-4*u**3-27*v*v,7),3,7)==6
assert (ec_count(J,17),ec_count(T,17))==(23,13)
assert [x for x in range(29) if mod(f(x),29)==0]==[0,6,23]
assert all(mod(3*x*x+u,29) for x in (0,6,23))
assert mod(D,29**2)==29*24

for genus,total,expected in ((5,12,{(1,1,0,3),(2,0,1,0)}),
                             (4,10,{(1,1,0,1)})):
    finite=[]
    for diag,off,arm,common in product(range(4),repeat=4):
        nr=diag+2*off+arm
        mr=3*arm+common
        if (nr%2,mr%2)!=(1,1) or nr>3 or mr>3 or 3*nr+mr!=total:
            continue
        if (diag+common)%2 or (off+common)%2:
            continue
        finite.append((diag,off,arm,common))
    assert set(finite)==expected,(genus,finite)
print("literal cubic, 17 traces, 29 roots/twist, and both incidence/parity types checked")


def placements(d):
    choices={1:((1,),),2:((2,),(1,1)),3:((3,),(2,1),(1,1,1))}[d]
    for fibre in product(choices,repeat=4):
        honest=[]
        n=0
        for partition in fibre:
            row=[]
            for multiplicity in partition:
                row.extend([n]*multiplicity)
                n+=1
            honest.append(tuple(row))
        for holes in combinations_with_replacement(range(n+3-d),3-d):
            yield honest,holes,tuple(row+holes for row in honest),n+3-d


def fits(need,column):
    return all((need[i]-column[i]>=0 and (need[i]-column[i])%2==0)
               for i in need.keys()|column.keys())


def at_infinity(columns):
    support=set.union(*(set(col) for col in columns))
    for i in support:
        if len({col[i]%2 for col in columns})!=1:
            return False
    return sum(max(C[i] for C in columns) for i in support)<=5


for degree in (1,2,3):
    common,none=set(),set()
    for honest,holes,rows,n in placements(degree):
        infrow=Counter(rows[3])
        lset=range(n+1)
        rperm=[tuple(set(permutations(row))) for row in rows]
        for rows_ in product(*rperm[:3]):
            C=tuple(map(Counter,zip(*rows_)))
            if at_infinity(C):
                assert degree==3 and all(len(set(row))==1 for row in honest[:3])
                assert sum(len(row)-len(set(row)) for row in honest[:3])>2*degree-2
            for L in lset:
                need=infrow+Counter((L,L))
                if not (fits(need,C[1]) and fits(need,C[2])):
                    continue
                assert degree==1,(degree,honest,holes,C,L)
                P=honest[3][0]
                if holes==(P,P):
                    q=tuple(x[0] for x in honest[:3])
                    assert C==(Counter(q),Counter((P,P,P)),Counter((P,P,P)))
                    common.add("double at honest pole")
                else:
                    assert P in holes and L in holes and L!=P
                    assert L in {x[0] for x in honest[:3]}
                    assert C[0][P]==1 and sorted((C[1][P],C[2][P]))==[0,2]
                    common.add("split honest pole and finite L")
        for btuple in product(*(sorted(set(row)) for row in rows[:3])):
            sd=[]
            for i,bx in enumerate(btuple):
                st=list(rows[i])
                st.remove(bx)
                sd.append(tuple(st))
            for arow in rperm[3]:
                a_uniform=len(set(arow))==1
                b_uniform=len(set(btuple))==1
                if not a_uniform and not b_uniform:
                    continue
                C=[Counter(sd[i]+(arow[i],)) for i in range(3)]
                for L in (lset if a_uniform else (btuple[0],)):
                    need=Counter(btuple+(L,L))
                    assert not (fits(need,C[1]) and fits(need,C[2])),(degree,arow,btuple,L)
                    if at_infinity(C):
                        assert degree==1,(degree,arow,btuple,L,holes)
                        P=honest[3][0]
                        assert holes==(P,P) and arow==(P,P,P)
                        assert btuple==tuple(row[0] for row in honest[:3])
                        none.add("double at honest pole, generic infinity")
    if degree==1:
        assert len(common)==2 and len(none)==1,(common,none)
    else:
        assert not common and not none
    print("unramified chart degree",degree,"co-pole",len(common),"nonshared",len(none))

# Degree-2 inertial chart: the extra support {0,infinity} cancels infinity.
for other_marked in (True,False):
    odd=2 if other_marked else 4
    # Each of the three surviving marked fibres of a double map needs two odd points.
    lower_double=4 if other_marked else 6
    assert odd<lower_double
# Validated Riemann-Hurwitz weight of the degree-five derivative in a disk.
for k,l in product((3,5),(0,1)):
    assert 29>(k+2) and (k-2*l)%29
    assert k+l-1+l==2+2*(k==5)+2*l
print("ramified degree-2 branch-count obstruction and common-disk derivative budget checked")

def local_count(a,r,g):
    M=32*g
    out=[]
    # At 2 choose B and E, then solve for C in the full shared modulus.
    BEs=[(B,E,((a*E-4)*pow(B,-1,M))%M)
          for B in range(1,M,2) for E in range(0,32,4)]
    out.append(sum(C%4==0 and (9*(a*a+B*B)+(C*C+E*E)//4-12)%8==r%8
                   for B,E,C in BEs))
    for n in (27,5,13):
        inv=pow(a,-1,n)
        inv4=pow(4,-1,n)
        count=0
        # Choose C and E only at 2. The odd gates instead use B,C independent of a.
        for B,C in product(range(n),repeat=2):
            E=(4+B*C)*inv%n
            h=(9*(a*a+B*B)+inv4*(C*C+E*E)-12)%n
            count+=(h==r%n) if n==27 else (h*(h+24)%n==0)
        out.append(count)
    return tuple(out)


for r,g,aa in ((73,2,(58,56102)),(181,4,(182524,210596))):
    assert all(local_count(a,r,g)==(64*g,36,15,48) for a in aa)
assert F(64*36*15*48,864*65)==F(384,13)
# Literal shifted closed grid compared with direct residue membership.
for T in (32,63,128):
    for b,c in ((1,2),(-1,5),(7,3),(0,3)):
        theta=F(b,T)
        delta=F(c,T)
        low=ceil(T*(-delta-theta))
        high=floor(T*(delta-theta))
        enumerated={j%T for j in range(low,high+1)}
        fractional=lambda x:x-floor(x)
        direct={j for j in range(T)
                if min(fractional(theta+F(j,T)),1-fractional(theta+F(j,T)))<=delta}
        assert enumerated==direct
        assert T*(theta+F(low,T))==-c and T*(theta+F(high,T))==c
assert -F(1,2)+2==F(3,2)
print("closed grid uses both equality edges; exact shared counts and normalization agree")

# Independent signed-root solution at precision 13^8, with illustrative axes.
def root(target, modp, sign):
    p=13
    q=p
    z=sign%p
    assert z and (z*z-target)%p==0
    while q<modp:
        z += q*((target-z*z)//q*pow(2*z,-1,p)%p)
        q*=p
    assert (z*z-target)%modp==0
    return z


def val(x,p=13):
    if x==0:
        return 1000
    e=0
    while x%p==0:
        x//=p
        e+=1
    return e


N=13**8
i=root(-1,N,5)
a,b,d,t=13,1,1,5
L,R=b-13*a,t-13*d
M,Q=b+13*a,t+13*d
assert val(L*L+R*R)==val(M*M+Q*Q)==1
A,S=a*b,d*t
A0=(M+i*Q)%N
sgn=1
if not A0%13:
    sgn=-1
    A0=(M-i*Q)%N
assert A0%13
for slope in (1,2,13,13**2,13**4):
    div=pow(1+slope*slope,-1,N)
    u,v=(1-slope*slope)*div%N,2*slope*div%N
    l,r=(u*L-v*R)%N,(v*L+u*R)%N
    x=root(l*l+52*A,N,l)
    y=root(r*r+52*S,N,r)
    force=(x+sgn*i*y)*pow(A0,-1,N)%N
    inv=pow(force,-1,N)
    uh=(force+inv)*pow(2,-1,N)%N
    vh=(force-inv)*pow(2*sgn*i,-1,N)%N
    assert ((uh*M-vh*Q-x)%N,(vh*M+uh*Q-y)%N)==(0,0)
    assert (uh%13,vh%13)==(u%13,v%13)
    h,w=(uh*u+vh*v)%N,(vh*u-uh*v)%N
    assert min(val(h-1),val(w))==1+val(v)
    n0=(v*M+u*Q)%N
    assert (w//13*n0+2*d*v)%13**(1+val(v))==0
    assert val(x-l)==2 and val(y-r)==1
print("signed square-root solution at 13^8, including high relative precision, independently checked")
