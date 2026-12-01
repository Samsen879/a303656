from fractions import Fraction as F
from functools import cache
from math import gcd, isqrt, prod
from prune import Candidate, factor_pairs, gap_label, label, local_mask, phase_numerators, square_local

E = (20748,45220,13260,184756,15708,20020,12540)
MARKS = (73,1181,29,5501,53,956353,5301533)
INERT = (7,11,19,23,31,101399)


def div(n,d):
    v,r=divmod(n,d)
    assert r==0
    return v


@cache
def phi(n):
    ds={q for k in range(1,isqrt(n)+1) if n%k==0 for q in (k,n//k)}
    return div(3**n-1,prod(phi(q) for q in sorted(ds-{n})))


def aur(n):
    return gcd(phi(n),3**(n//6)+1+3**((n//6+1)//2))


def old():
    js=(3,6,17,19,24,36,72,108,114,153,228,306,459,646,684,1224,
        2907,3672,3876,4104,7752,8721,11628,23256,69768,4,8,18,54,76,323,342)
    a=8*div(prod(map(phi,js))*aur(918)*aur(1026),
       4*19*19441*25480398173*647*806238245474547206594600647)
    d=div(3**13*23676985187207678801*prod(map(phi,(272,304,816,2448,2736,8208,139536))),
       1155979998277555969873265235621575441*5641553)
    return a,d


def crt(values,ms):
    N=prod(ms)
    return sum(v*(N//m)*pow(N//m,-1,m) for v,m in zip(values,ms))%N


def expected(i,j):
    return (i&j).bit_count()%2


a,d0=old()
B,C=3**92378,3**22610
A,S=div(B-C,2),div(B+C,2)
x,d=307*a,div(d0,577)
K,t=div(A,x),div(S,d)
P,Q=(13*x)**2+t*t,(13*d)**2+K*K
M,I,T=P*Q,2*(K*t-169*x*d),13*x*d

W=7*B//5
assert B<W<=isqrt(2*B*B+25) and (13*B)**2<M<=(13*W)**2
assert (P%73,Q%73,M%73,M%5329,P%5329)==(69,46,35,1130,288)
marks73=[(pow(3,e,73**2),expected(1,j)) for j,e in enumerate(E,1)]
keep=list(local_mask(P,Q,73,marks73,with_ratio=False))
assert len(keep)==276
assert sorted({r%73 for r,_ in keep})==[21,26,47,52]
assert [(P*r)%73 for r in (21,26,47,52)]==[62,42,31,11]
assert list(local_mask(P,Q,73,marks73))==[]
assert not list(factor_pairs(x,13*d,K,t,
    [(73,H,k) for H,k in marks73],preflight=(73,)))

# One common CRT triple for every phase, head, and shell condition, with
# square-root compatibility at every checked modulus except 73².
rows=[
    (64896,1153,32829,1307,27283),
    (73**2,2602,2753,1,None),
    (1181**2,117572,1277215,1,680179),
    (29**2,481,386,1,90),
    (5501**2,4725592,25535435,1,559595),
    (53**2,1755,1080,1,1170),
    (956353**2,63482398154,851128662481,1,204435051768),
    (5301533**2,12092915198846,16013336951269,1,634298535706),
    (7**2,1,48,0,16),
    (11**2,1,79,31,6),
    (19**2,1,310,248,101),
    (23**2,1,112,513,62),
    (31**2,1,854,883,294),
    (101399**2,1,9922636875,1963448680,4696339578),
]
ms=[m for m,*_ in rows]
N=prod(ms)
assert all(gcd(m,n)==1 for i,m in enumerate(ms) for n in ms[:i])
for m,r,s,u,z in rows:
    assert (r*s-M)%m==(r+s-26*u)%m==0
    if z is not None:
        assert (z*z-P*r)%m==0 and gcd(z,m)==1
        wz=(M*pow(z,-1,m))%m
        assert (wz*wz-Q*s)%m==0
X,Y,U=(crt([v[i] for v in rows],ms) for i in (1,2,3))
assert (X*Y-M)%N==(X+Y-26*U)%N==0
assert (U%64,U%3)==(27,2) and T%13==0
assert all(v%338==0 for pair in phase_numerators(X,Y,I,T) for v in pair)
for i,p in enumerate(MARKS,1):
    assert [label(U*U-pow(3,e,p*p),p) for e in E]==[expected(i,j) for j in range(1,8)]
for p in INERT:
    assert all(label(U*U-pow(3,e,p*p),p)==0 for e in E)

# In an older allocation the actual nonunit 53 local branch passes all
# shells. P*X has exact 53-valuation one there.
xo=div(a*31621,75961)
Ko,to=div(A,xo),div(S,d0)
Po,Qo=(13*xo)**2+to*to,(13*d0)**2+Ko*Ko
mo=Po*Qo
assert (Po%53**3,Qo%53**3,mo%53**3)==(96573,1643,115434)
assert (72504*556-mo)%53**3==(72504+556-26*2810)%53**3==0
assert [label(2810**2-pow(3,e,53**2),53) for e in E]==[expected(5,j) for j in range(1,8)]
assert label(Po*72504,53)==1 and not square_local(Po*72504,53)

# Independent exhaustive local comparison also hits unit, one nonunit,
# and both-nonunit product fibres.
def brute(P,Q,p,tests):
    q=p*p
    square={v*v%q for v in range(q)}
    return {(r,s) for r in range(q) for s in range(q)
            if (r*s-P*Q)%q==0 and P*r%q in square and Q*s%q in square
            and all(label(((r+s)*pow(26,-1,q))**2-H,p)==k for H,k in tests)}

for P0,Q0 in ((1,1),(7,1),(7,7),(49,1)):
    for H,k in ((1,0),(1,1),(0,2)):
        assert set(local_mask(P0,Q0,7,((H,k),)))==brute(P0,Q0,7,((H,k),))

def independent_outputs(a,s,d,t):
    cx=(3*s+2*t-13*(3*a+2*d))/26
    cy=(-2*s+3*t-13*(-2*a+3*d))/26
    X=(cx,cy)
    Z=(cx+3*a+2*d,cy-2*a+3*d)
    L=(cx+3*a,cy-2*a)
    R=(cx+2*d,cy+3*d)
    def prod2(V,W):
        return (2*(V[0]*W[0]-V[1]*W[1]),2*(V[0]*W[1]+V[1]*W[0]))
    return prod2(X,Z),prod2(L,R)

rat=list(factor_pairs(4,897,846,99,((7,10215**2,0),(7,3447**2,0)),(7,)))
assert rat==[Candidate(312625,60813,14363,1,5,(-1090,10038),(5534,12798))]
assert (rat[0].minus,rat[0].plus)==independent_outputs(F(20),F(846,5),F(69,5),F(495))
assert phase_numerators(60813,312625,74220,3588)[0][0]%338==20

genuine=list(factor_pairs(7,312,129,294,((7,7959**2,0),(7,6153**2,0)),(7,)))
want=Candidate(94717,113985,8027,1,1,(962,-402),(4994,1278))
assert genuine==[want]
assert (want.minus,want.plus)==independent_outputs(*map(F,(7,129,24,294)))
assert want.X%49==0 and square_local(want.X**2,7)

# The already-established literal tag is a genuine divisor pair, distinct
# from the positive CRT controls for the newly rejected allocation.
K0,t0=div(A,a),div(S,d0)
P0,Q0=(13*a)**2+t0*t0,(13*d0)**2+K0*K0
M0,U0=P0*Q0,div(P0+Q0,26)
I0,T0=2*(K0*t0-169*a*d0),13*a*d0
assert U0%2**32==3368738971 and (U0%64,U0%3)==(27,2)
assert B<U0<=isqrt(2*B*B+25) and P0%73==35
G=tuple(tuple(div(v,338) for v in pair) for pair in phase_numerators(P0,Q0,I0,T0))
assert G==independent_outputs(*map(F,(a,K0,d0,t0)))
assert [sum(v*v for v in out) for out in G]==[U0*U0-B*B,U0*U0-C*C]
for i,p in enumerate(MARKS,1):
    assert square_local(P0*P0,p)
    want_row=[expected(i,j) if i<=5 else 0 for j in range(1,8)]
    assert [gap_label(M0,P0,Q0,pow(3,e,p*p),p) for e in E]==want_row
assert all(gap_label(M0,P0,Q0,pow(3,e,p*p),p)==0 for p in INERT for e in E)

print("PASS: 73 keeps 276 exact shell residue pairs and rejects all after the square-product check")
print("PASS: one CRT triple meets phase, heads, all shells, and all other square-product masks")
print("PASS: 53 nonunit opposition; exact local lift vs brute grids; signed unit/nonunit Gaussian controls")
print("PASS: literal tag 3368738971 retains both signed outputs and its exact five-row signature")
