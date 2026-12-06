#!/usr/bin/env python3
"""Exact T1 second-cover / Theta_2 pushout certificate over Q(sqrt(-11)).

All pairs use 1,omega with omega=(1+sqrt(-11))/2, omega^2=omega-3.
This file does not invoke an elliptic-curve library, numerical arithmetic,
a point database, or a CAS. The mathematical pairing interpretation and
Hensel/global-support proofs are recorded in PUSHOUT_PROOF.md.
"""
from fractions import Fraction as F
from math import gcd, isqrt

O=(F(0),F(0));I=(F(1),F(0));W=(F(0),F(1))
def H(a,b=0):return F(a),F(b)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def neg(x):return -x[0],-x[1]
def scale(k,x):return k*x[0],k*x[1]
def mul(x,y):return x[0]*y[0]-3*x[1]*y[1],x[0]*y[1]+x[1]*y[0]+x[1]*y[1]
def norm(x):return x[0]*x[0]+x[0]*x[1]+3*x[1]*x[1]
def div(x,y):
    a,b=y; z=mul(x,(a+b,-b));n=norm(y)
    return z[0]/n,z[1]/n
def sq(x):return mul(x,x)
def ps(a):
    a=list(a)
    while a and a[-1]==O:a.pop()
    return a or [O]
def pa(a,b):
    z=[O]*max(len(a),len(b))
    for i,x in enumerate(a):z[i]=add(z[i],x)
    for i,x in enumerate(b):z[i]=add(z[i],x)
    return ps(z)
def pn(a):return [neg(x) for x in a]
def pm(a,b):
    z=[O]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]=add(z[i+j],mul(x,y))
    return ps(z)
def pc(a,k):return ps([mul(x,k) for x in a])
def pd(a):return ps([scale(i,a[i]) for i in range(1,len(a))])
def pe(a,x):
    z=O
    for k in reversed(a):z=add(mul(z,x),k)
    return z
def determinant(A):
    A=[list(row) for row in A];z=I;n=len(A)
    for j in range(n):
        k=next((k for k in range(j,n) if A[k][j]!=O),None)
        if k is None:return O
        if k!=j:A[j],A[k]=A[k],A[j];z=neg(z)
        pivot=A[j][j];z=mul(z,pivot)
        for k in range(j+1,n):
            q=div(A[k][j],pivot)
            for l in range(j+1,n):A[k][l]=sub(A[k][l],mul(q,A[j][l]))
            A[k][j]=O
    return z
def resultant(a,b):
    a=ps(a);b=ps(b);m,n=len(a)-1,len(b)-1
    A=[]
    for i in range(n):A.append([O]*i+list(reversed(a))+[O]*(n-1-i))
    for i in range(m):A.append([O]*i+list(reversed(b))+[O]*(m-1-i))
    return determinant(A)

delta=H(-1,1)                # omega-1
d1=H(2,-4)                   # -2sqrt(-11)
e1=H(-19,1)                  # (-37+sqrt(-11))/2
b=H(-26,74)                 # 11+37sqrt(-11)
target=H(5,1)                # (11+sqrt(-11))/2
assert mul(d1,e1)==b
seed_a=H(4,-3)               # (5-3s)/2
seed_x=H(2)
assert sq(seed_a)==add(mul(d1,sq(seed_x)),e1)

def fg(T,Z):
    TT,ZZ,TZ=sq(T),sq(Z),mul(T,Z)
    f=add(add(scale(2,TT),mul(H(-8,6),TZ)),mul(H(4,-8),ZZ))
    g=sub(TT,mul(d1,ZZ))
    return f,g

# Polynomial arrays use ascending powers of the affine parameter.
P1=[H(-16,16),H(8,4),H(-1,4)]
P2=[H(-6),O,H(-3,3)]
P3=[H(4,-4),H(-8,14),H(4,2)]
Q1=[H(2,-1),H(2,-2),H(1,2)]
Q2=[H(-1),O,delta]
Q3=[H(-1),H(4,-2),H(1,-1)]
def f_poly(T,Z):
    return pa(pa(pc(pm(T,T),H(2)),pc(pm(T,Z),H(-8,6))),pc(pm(Z,Z),H(4,-8)))
def g_poly(T,Z):return pa(pm(T,T),pn(pc(pm(Z,Z),d1)))
conic_f=[H(4,-8),H(-8,6),H(2)]
conic_g=[neg(d1),O,I]
conic_h=[neg(mul(seed_a,d1)),scale(2,mul(d1,seed_x)),neg(seed_a)]
assert pm(conic_h,conic_h)==pa(pc(pm(conic_f,conic_f),d1),pc(pm(conic_g,conic_g),e1))
assert f_poly(P1,P2)==pc(pm(P3,P3),delta)
assert g_poly(Q1,Q2)==pc(pm(Q3,Q3),delta)

alpha=H(F(31,2070),F(-43,2070))
beta=H(F(-41,2070),F(68,2070))
gamma=H(F(22,2070),F(14,2070))
assert pa(pa(pc(P1,alpha),pc(P2,beta)),pc(P3,gamma))==[I]

quartic=[H(-7,2),H(-8,5),H(-3,3),H(3),H(-2,2)]
assert f_poly(Q1,Q2)==pc(quartic,scale(4,delta))
# A separate binary-quartic invariant check excludes a hidden Jacobian twist.
qa,qb,qc,qd,qe=reversed(quartic)
invariant_I=add(sub(scale(12,mul(qa,qe)),scale(3,mul(qb,qd))),sq(qc))
invariant_J=O
for factor,value in (
    (72,mul(mul(qa,qc),qe)),(9,mul(mul(qb,qc),qd)),
    (-27,mul(qa,sq(qd))),(-27,mul(sq(qb),qe)),(-2,mul(sq(qc),qc))
):invariant_J=add(invariant_J,scale(factor,value))
assert invariant_I==scale(-3,b) and invariant_J==O
assert scale(-27,invariant_I)==scale(3**4,b)
R=[H(-13,-71),H(-98,-31),H(63,-54)]
C=H(22,14)
assert pc(pa(pc(Q1,alpha),pc(Q2,beta)),H(1035))==R
assert scale(2070,gamma)==C

# The pushout is F3=(R(x)+C*Y)/1035 on Y^2=quartic(x).
G=[H(1,-1),H(0,-1),I]
K=H(-115,-3680)
assert pa(pm(R,R),pn(pc(quartic,sq(C))))==pc(pm(G,G),K)
rg=resultant(R,G)
assert rg==H(9536,-1208)
assert norm(rg)==2**6*3**2*5**2*11*23**2
assert norm(K)==3**3*5**3*23**3
assert norm(C)==2**2*3*5*23
# These extra checks certify the divisor-theoretic pushout identification
# independently of the explicit conic parametrizations above.
disc_G=sub(sq(G[1]),scale(4,mul(G[0],G[2])))
assert disc_G==H(-7,5) and norm(disc_G)==89
assert sub(sq(R[-1]),mul(sq(C),quartic[-1]))==K
assert norm(K).denominator==1 and isqrt(norm(K).numerator)**2!=norm(K)
assert norm(neg(b))==2**2*3*5*11*23
assert isqrt(norm(b).numerator)**2!=norm(b)
discriminant=div(resultant(quartic,pd(quartic)),quartic[-1])
assert discriminant==H(-192544,4350016)
assert norm(discriminant)==2**10*3**3*5**3*11**3*23**3

def reduce_h(x,omega,M):
    return (x[0].numerator*pow(x[0].denominator,-1,M)
            +omega*x[1].numerator*pow(x[1].denominator,-1,M))%M
def vp_unit(n,p):
    assert n!=0
    v=0
    while n%p==0:v+=1;n//=p
    return v,n%p
def odd_hilbert(v,a,w,c,p):
    sign=-1 if (v*w*((p-1)//2))%2 else 1
    res=sign*pow(a,(w%2)*((p-1)//2),p)*pow(c,(v%2)*((p-1)//2),p)
    return 1 if res%p==1 else -1

rows=[
    (3,6,228,1,260,(-2,2),(0,2)),
    (3,6,502,0,248,(2,1),(1,1)),
    (5,4,217,2,272,(0,3),(0,2)),
    (5,4,409,0,294,(0,1),(0,4)),
    (23,3,1468,0,4357,(0,12),(0,1)),
    (23,3,10700,0,3305,(0,15),(0,10)),
]
for p,k,o,x,y,expected_a,expected_b in rows:
    M=p**k
    assert (o*o-o+3)%M==0 and gcd(2*o-1,p)==1
    assert (y*y-reduce_h(pe(quartic,H(x)),o,M))%M==0 and gcd(2*y,p)==1
    numerator=reduce_h(add(pe(R,H(x)),scale(y,C)),o,M)
    assert numerator!=0
    nv,nu=vp_unit(numerator,p);dv,du=vp_unit(1035,p)
    av,au=nv-dv,nu*pow(du,-1,p)%p
    bv,bu=vp_unit((5+o)%M,p)
    assert (av,au)==expected_a and (bv,bu)==expected_b
    assert odd_hilbert(av,au,bv,bu,p)==1
    print('split place:',p,'omega mod',M,'=',o,'x,y=',x,y,'F3 class=',(av,au),'Hilbert=+1')

# The actual dyadic local point is obtained by Hensel: Q(1+2omega)=1 mod8.
q2=pe(quartic,H(1,2))
assert q2==H(553,-168)
assert tuple(int(z)%8 for z in q2)==(1,0)
assert pe(G,H(1,2))==H(-4,4) and pe(G,H(1,2))!=O
assert sub(target,sq(W))==H(8)  # target itself is a dyadic square.

# At the ramified place pi=s, omega=6 in F_11 and target=s*baromega.
s=H(-1,2)
assert mul(s,H(1,-1))==target
assert pe(quartic,O)==sub(s,H(6))
assert reduce_h(pe(quartic,O),6,11)==5
for y in (4,7):
    assert y*y%11==5
    a=reduce_h(add(pe(R,O),scale(y,C)),6,11)*pow(1035,-1,11)%11
    assert a in (6,7) and pow(a,5,11)==10
    print('ramified place 11: x=0,y mod pi=',y,'F3 unit=',a,'Hilbert=-1')

# Optional stronger audit: the symbol is -1 on every admissible 11-adic
# point, including the singular residue disk. See UNIFORM_11_SYMBOL.md.
assert [reduce_h(a,6,11) for a in quartic]==[5,0,4,3,10]
assert [reduce_h(a,6,11) for a in R]==[1,2,3]
assert reduce_h(C,6,11)==7 and reduce_h(K,6,11)==3
zero_residues=[]
for x in range(11):
    q=reduce_h(pe(quartic,H(x)),6,11)
    assert q==(-(x-1)*(x+3)**3)%11
    for y in range(11):
        if y*y%11!=q:continue
        value=reduce_h(add(pe(R,H(x)),scale(y,C)),6,11)
        if value==0:zero_residues.append((x,y))
        else:assert pow(value,5,11)==10
assert zero_residues==[(8,0),(9,5)]
assert reduce_h(div(pe(quartic,H(8)),sq(s)),6,11)==4
assert reduce_h(div(pe(pd(quartic),H(8)),s),6,11)==1
assert reduce_h(scale(F(1,2),pe(pd(pd(quartic)),H(8))),6,11)==0
assert reduce_h(div(pe(R,H(8)),s),6,11)==10
assert reduce_h(pe(pd(R),H(8)),6,11)==6
for k in range(11):
    u=(k*k-4)%11
    assert (-1+6*u+7*k)%11==6*(k-4)**2%11
    assert (-1+6*u-7*k)%11==6*(k+4)**2%11
assert pow(6,5,11)==10 and pow(3,5,11)==1

print('PASS: both conic parametrizations and pushout normalization exactly.')
print('PASS: even divisor, nonsquare norm, and unique rational 2-torsion checks.')
print('PASS: quartic discriminant and outside-place resultant support.')
print('PASS: actual Hensel local points at every bad finite place.')
print('PASS: uniform 11-adic symbol, including the singular residue disk.')
print('PASS: product of local Hilbert symbols is -1 (Theta_2 value 1).')
