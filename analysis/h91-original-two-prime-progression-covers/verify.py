#!/usr/bin/env python3
"""Standalone exact certificate for both infinite frozen H91 subfamily covers."""
from fractions import Fraction
from math import isqrt
import json

# Exact decimal constants from the SHA-pinned H91 fixture; no external file needed.
# Source SHA256: 5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70
E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400

def mm(a,b,m):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%m
                 for i in range(2) for j in range(2))

def state(e,m):
    a=(1,0,0,1)
    b=(39480499%m,250*2496966%m,2496966%m,39480499%m)
    while e:
        if e&1:a=mm(a,b,m)
        b=mm(b,b,m);e//=2
    assert a[0]==a[3] and a[1]==250*a[2]%m
    return a[0],a[2]

def W(z):return 100*z**4+36*z*z+5
def V(t,m):return W(state(E+S*t,m)[1])%m
def prime(p):return p>1 and all(p%d for d in range(2,isqrt(p)+1))

A=16035705152221914499;M=23960370235154910841
rows=[]
for p,parity,carry,k,roots in [
    (752383,0,482168,2939,[71,5127,5949,11005]),
    (4406527,1,4289180,2459,[1742,3484,6660,8402])]:
    assert prime(p) and p%4==3 and prime(k)
    assert state(2*S*M,p*p)==(p*p-1,0)
    values=[V(A+u*M,p*p) for u in (0,1)]
    assert values[parity]==p*carry and values[1-parity]%p!=0
    d=4*k
    assert state(S*d,p)==(1,0)
    assert state(S*(d//2),p)!=(1,0) and state(S*(d//k),p)!=(1,0)
    assert state(S*d,p*p)[1]%p==0 and state(S*d,p*p)[1]!=0
    # Exhaust the exact period, rather than an arbitrary finite index interval.
    x,z=state(E,p);gx,gz=state(S,p);found=[]
    for t in range(d):
        if W(z)%p==0:found.append(t)
        x,z=(x*gx+250*z*gz)%p,(x*gz+z*gx)%p
    assert found==roots
    rows.append({'p':p,'d':d,'roots':found,'parity':parity,'values_mod_p2':values})
p,q=752383,4406527
density=Fraction(p,(p+1)*2939)+Fraction(q,(q+1)*2459)
assert density==Fraction(8738536342591,11699417733696224)

# A different actual subfamily: one intrinsic blocker plus a regular fixed divisor.
p,q=1439,1169443643
A2=144965433896524141501;M2=341662012965690463
assert prime(p) and prime(q) and q%4==3
gp=state(S*M2,p*p);xp,zp=state(E+S*A2,p*p)
assert gp[0]==1 and gp[1]%p==0 and gp[1]!=0
assert W(zp)%(p*p)==0
slope=8*zp*(50*zp*zp+9)*gp[1]*xp%(p*p)
assert slope==10*p
# The binomial identity yields Z(u)=zp+u*gp[1]*xp mod p^2 for every integer u.
# Therefore V(A2+M2*u)=10*p*u mod p^2 for every integer u.
assert state(S*M2,q)!=(1,0)
assert state(S*M2*p,q*q)==(1,0)
zdepth=state(S*M2*p,q**3)[1]
assert zdepth%(q*q)==0 and zdepth!=0
assert V(A2,q*q)==q*664073386
assert V(A2,p**3)==p*p*861
assert V(A2+M2,q)!=0
for a in (A,A2):
    r=4259
    assert state(S,r*r)==(1,0)
    assert (10*V(a,r*r)+23)%(r*r)==r*4017

print(json.dumps({'two_parity_platforms':rows,'exact_parameter_density':str(density),
 'fixed_divisor_seed':{'p':p,'q':q,'A':A2,'M':M2,'p_linear_slope':slope,
 'q_first_carry':664073386,'p_even_control_carry':861},
 'e73':'4259*4017 mod4259^2','status':'PASS'},indent=2))
