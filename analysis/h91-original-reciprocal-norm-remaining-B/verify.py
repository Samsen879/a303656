#!/usr/bin/env python3
"""Independent residue and rank-one tangent checks for all four mixed curves."""
from fractions import Fraction as F
from itertools import product

zero=(0,0)
one=(1,0)
s=(-1,2)
D=(-2,4) # 2 sqrt(-11), first descent companion class
T=(zero,zero)

def add(v,w): return v[0]+w[0],v[1]+w[1]
def sc(k,v): return k*v[0],k*v[1]
def sub(v,w): return add(v,sc(-1,w))
def mul(v,w):
    a,b=v; c,d=w
    return a*c-3*b*d,a*d+b*c+b*d
def sq(v): return mul(v,v)
def conj(v): return v[0]+v[1],-v[1]
def norm(v): return v[0]**2+v[0]*v[1]+3*v[1]**2
def div(v,w): return sc(1/F(norm(w)),mul(v,conj(w)))
def mod(v,p): return tuple(F(k).numerator*pow(F(k).denominator,-1,p)%p for k in v)

def ea(P,Q,b,p=None):
    if P is None: return Q
    if Q is None: return P
    x,y=P; u,v=Q
    R=lambda x: mod(x,p) if p else x
    if x==u and R(add(y,v))==zero: return None
    def quotient(a,b):
        return R(sc(pow(int(norm(b)),-1,p),mul(a,conj(b)))) if p else div(a,b)
    m=quotient(add(sc(3,sq(x)),b),sc(2,y)) if x==u else quotient(sub(v,y),sub(u,x))
    w=R(sub(sub(sq(m),x),u))
    return w,R(sub(mul(m,sub(x,w)),y))

def em(n,P,b,p=None):
    R=None
    while n:
        if n&1: R=ea(R,P,b,p)
        n//=2
        if n: P=ea(P,P,b,p)
    return R

def point(d):
    b=sc(d*d,(12360,-80)); bp=sc(-4,b)
    if d==1: U,V,Z=(4,-8),(2,-1),(-4,124)
    else: U,V,Z=(16,-8),one,(-8,224)
    x=div(mul(D,sq(U)),sq(V)); y=div(mul(D,mul(U,Z)),mul(sq(V),V))
    assert sq(y)==mul(x,add(sq(x),bp))
    xp=sc(F(1,4),add(x,div(bp,x)))
    yp=sc(F(1,8),mul(y,sub(one,div(bp,sq(x)))))
    assert sq(yp)==mul(xp,add(sq(xp),b))
    return b,(xp,yp)

def line(q,p):
    u,v=q
    return v%p==0 or (2*u+v)%p==0

for d,p,group_size,order,expected,expected_dir in [
    (1,7,64,4,{None,T,((6,3),zero),((1,4),zero)},(5,1)),
    (10,17,320,40,{None,T},(3,5))
]:
    assert pow(-11%p,(p-1)//2,p)==p-1
    b,P=point(d)
    Xs=list(product(range(p),repeat=2))
    count={k:0 for k in Xs}
    for y in Xs: count[mod(sq(y),p)]+=1
    bm=mod(b,p)
    assert bm!=zero and 1+sum(count[mod(mul(x,add(sq(x),bm)),p)] for x in Xs)==group_size
    Pm=tuple(mod(v,p) for v in P)
    cyclic=[]
    Q=None
    while Q not in cyclic:
        cyclic.append(Q)
        Q=ea(Q,Pm,bm,p)
    assert Q is None and len(cyclic)==order
    subgroup=set(cyclic)|{ea(Q,T,bm,p) for Q in cyclic}
    assert group_size%len(subgroup)==0
    index=group_size//len(subgroup)
    assert index>0 and index&(index-1)==0
    survivors={None,T}
    for Q in subgroup-{None,T}:
        x,y=Q
        q=mod(sc(pow(int(norm(x))*(2*d),-1,p),mul(y,conj(x))),p)
        if line(q,p): survivors.add(Q)
    assert survivors==expected
    real=em(order,P,b)
    assert real is not None
    t=div(sc(-1,real[0]),real[1])
    assert mod(t,p)==zero and mod(sc(F(1,p),t),p)==expected_dir
    assert not line(expected_dir,p)
    for Q in survivors-{None,T}:
        x,y=Q
        assert y==zero
        tang=mod(sc(pow(d,-1,p),mul(x,expected_dir)),p)
        assert not line(tang,p)
        print('nonrational local 2-torsion disk: x, derivative t =',x,tang)
    print('d, prime, group order, subgroup index, survivor count, formal direction:',d,p,group_size,index,len(survivors),expected_dir)
print('PASS: exact rank-one directions exclude noncentral points on both lines.')
# Exact bridge and independent (1,s) conversion of the tangent data.
def sb(a,b,p): return ((a+pow(2,-1,p)*b)%p,(pow(2,-1,p)*b)%p)
assert sb(5,1,7)==(2,4)
assert sb(3,5,17)==(14,11)
assert sb(0,3,7)==(5,5) and sb(0,4,7)==(2,2)
S=-F(4401,178)
assert F(S.numerator,S.denominator)==S and S.denominator%89==0 and S.denominator%(89**2)!=0
assert 64**2-11*15**2==1621

C=9487500
def Dx(x): return x*x-6160*x+C
def RS(x,y):
    d=Dx(x)
    assert y*y==x*d and d!=x
    return (x*x-C-89*y)/(d-x),20*y/d
x,y=F(3125),F(3125)
m=(3*x*x-12320*x+C)/(2*y)
X=m*m+6160-2*x; Y=m*(x-X)-y
r1,s1=RS(X,Y)
X1,Y1=C/X,-C*Y/X**2
r2,s2=RS(X1,Y1)
assert r2==-r1 and s2==-s1 and -r1*s1/20==-r2*s2/20
assert Dx(X1)==C*Dx(X)/X**2
print("PASS: basis conversions, norm factor, exceptional denominator and native sign exchange.")
