#!/usr/bin/env python3
"""Exact finite and formal controls for a CONDITIONAL rank-one theorem.

This verifier does not prove rank(E0/H)=1. With that separate certificate,
the proof in prym_rank_one_gate.md excludes every nontrivial original B+
candidate. This is the new H-Prym, not Sol's original Q-quartic map.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt
zero=(F(0),F(0));one=(F(1),F(0))
def add(x,y):return x[0]+y[0],x[1]+y[1]
def scale(x,k):return k*x[0],k*x[1]
def sub(x,y):return add(x,scale(y,-1))
def mul(x,y):
    a,b=x;c,d=y
    return a*c-3*b*d,a*d+b*c+b*d
def norm(x):a,b=x;return a*a+a*b+3*b*b
def div(x,y):
    a,b=y
    return scale(mul(x,(a+b,-b)),1/F(norm(y)))
def mod(x,p):return tuple(F(a).numerator*pow(F(a).denominator,-1,p)%p for a in x)
def squareq(x):
    x=F(x)
    return x>=0 and isqrt(x.numerator)**2==x.numerator and isqrt(x.denominator)**2==x.denominator

s=(-1,2);beta=(2,-1);D=(-26,74);a=(-34,-20)
a0=(F(248,25),F(-122,25))
R=((-10,5),(5,0));T=(zero,zero)
P=(a0,(F(614,125),F(4,125)))
assert mul(mul(beta,beta),mul(beta,beta))==(-26,3)
assert mul(D,mul(mul(beta,beta),mul(beta,beta)))==(10,-1780)
assert div(a,mul(beta,beta))==a0
assert norm(D)==15180 and not squareq(norm(D))

def ea(Q,R,p=None):
    if Q is None:return R
    if R is None:return Q
    xx,y=Q;u,v=R
    reduce=lambda z:mod(z,p) if p else z
    if xx==u and reduce(add(y,v))==zero:return None
    def quot(a,b):
        if p:return mod(scale(mul(a,(b[0]+b[1],-b[1])),pow(int(norm(b)),-1,p)),p)
        return div(a,b)
    slope=quot(add(scale(mul(xx,xx),3),D),scale(y,2)) if xx==u else quot(sub(v,y),sub(u,xx))
    x=reduce(sub(sub(mul(slope,slope),xx),u))
    return x,reduce(sub(mul(slope,sub(xx,x)),y))

def em(n,Q,p=None):
    out=None
    for bit in bin(n)[2:]:
        out=ea(out,out,p)
        if bit=='1':out=ea(out,Q,p)
    return out

def all_points(p):
    assert pow(-11%p,(p-1)//2,p)==p-1
    elems=list(product(range(p),repeat=2))
    squares={x:[] for x in elems}
    for y in elems:squares[mod(mul(y,y),p)].append(y)
    return [None]+[(x,y) for x in elems for y in squares[mod(mul(x,add(mul(x,x),D)),p)]]

for Q in (P,R):assert mul(Q[1],Q[1])==mul(Q[0],add(mul(Q[0],Q[0]),D))
assert ea(R,T)==P
assert norm(R[0])==125 and norm(P[0])==F(3036,25)
assert not squareq(norm(R[0])) and not squareq(norm(P[0]))
points7=all_points(7);points13=all_points(13)
assert len(points7)==36 and len(points13)==160
assert all(em(6,Q,7) is None for Q in points7)
rr=tuple(mod(x,7) for x in R);pp=tuple(mod(x,7) for x in P)
assert em(6,rr,7) is None and em(3,rr,7) is not None and em(2,rr,7) is not None
three={em(3,Q,7) for Q in points7}
assert len(three)==4 and rr not in three
cyclic={em(k,rr,7) for k in range(6)}
assert T not in cyclic
subgroup=cyclic|{ea(Q,T,7) for Q in cyclic}
assert len(subgroup)==12
ap=mod(a0,7)
targets={None,T}|{Q for Q in subgroup-{None,T} if mod(div(Q[0],ap),7)[1]==0}
assert targets=={None,T,pp,(pp[0],mod(scale(pp[1],-1),7))}
print('PASS: groups36,160; exponent6 at7; R not3-divisible; subgroup12,index3; only O,T,+P,-P disks')

Q=em(6,R)
t=div(scale(Q[0],-1),Q[1])
assert mod(t,7)==zero
direction=mod(scale(t,F(1,7)),7)
assert direction==(6,5)
leadO=mod(div(one,mul(ap,mul(direction,direction))),7)
leadT=mod(div(mul(D,mul(direction,direction)),ap),7)
leadP=mod(mul(div(scale(pp[1],2),ap),direction),7)
assert (leadO,leadT,leadP)==((6,6),(4,3),(2,5))
assert all(z[1] for z in (leadO,leadT,leadP))
assert div(P[0],a0)==one and div(R[0],a0)[1]!=0
print('PASS: t(6R)/7=(6,5); O/T/P leading coefficients (6,6),(4,3),(2,5), all nonrational')

# Surviving m=1 quartic points retain the original signed theta test.
alpha=(-218,80);A=(-216,80);B=(-220,80)
for theta,c,V,ratio in ((one,zero,one,F(1,11)),
    ((F(4359,4401),F(80,4401)),(F(-178,4401),F(0)),
     (F(-841,4401),F(-7120,4401)),F(400,4401))):
    gotc=scale(sub(sub(scale(alpha,2),mul(A,theta)),div(B,theta)),F(1,4))
    gotV=scale(sub(mul(A,theta),div(B,theta)),F(1,4))
    assert gotc==c and gotV==V
    assert norm(theta)==1
    X=theta[0]+theta[1]/2
    assert (X+1)/22==ratio and not squareq(ratio)
print('PASS: both m=1 signed pullbacks fail theta/11 square; ratios1/11 and400/4401')
print('CONDITIONAL ONLY: rank(E0/H)=1 is not proved by this replay.')
