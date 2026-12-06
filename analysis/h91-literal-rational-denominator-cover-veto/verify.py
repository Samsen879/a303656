#!/usr/bin/env python3
"""Small standalone exact replay for the 2026-12-01 H91 report.

Standard library only. The report proves the universal quantifiers;
this file checks their finite arithmetic certificates and strict controls.
It does not expand the enormous frozen Pell integer or claim a tenth item.
"""
from fractions import Fraction as F
from math import isqrt, lcm

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BETA=(39480499,2496966)
EPS=(19,6)

def mul(a,b,d,m):
    return ((a[0]*b[0]+d*a[1]*b[1])%m,(a[0]*b[1]+a[1]*b[0])%m)

def power(a,n,d,m):
    out=(1,0)
    while n:
        if n&1:out=mul(out,a,d,m)
        a=mul(a,a,d,m);n//=2
    return out

def cycle(a,d,m):
    out=[];b=(1,0)
    while not out or b!=(1,0):
        out.append(b);b=mul(b,a,d,m)
        assert len(out)<=m*m
    return out

assert BETA[0]**2-250*BETA[1]**2==1
assert E%104==56 and S%104==0
for modulus in (10,25):
    assert power(BETA,E,250,modulus)[1]==8
    assert power(BETA,S,250,modulus)==(1,0)

# The cover exclusion's complete parity residues and actual positive controls.
W=lambda z:100*z**4+36*z*z+5
for k in range(80):
    if k%5 not in (2,3):continue
    c=(k*k-9)//5
    if k%2:assert c%8==0 and (5-c*c)%8==5
    elif k%4==0:assert (5-c*c)%16==12
k=(25*229801425331**2-11)//1637
e=229801425331;c=(k*k-9)//5;M=(c*c-5)//4
assert M%e==0
f=M//e
assert (e+f)%(2*k)==0
z=(e+f)//(2*k)
assert k%25==22 and k%4==2 and z%10==4
assert W(z)==(10*z*z-c)**2+(f-e)**2
assert isqrt(250*z*z+1)**2!=250*z*z+1
assert W(60)==22751**2+27902**2
assert (542**2-9)//5==58751 and 542%25==17
ks={k for k in range(500) if k%4==2 and k%5 in (2,3)
    and ((k*k-9)//5)%25 in (12,18)}
assert ks=={38,82,418,462}
# Strong sharpness: a true remaining-class norm with frozen mod25 residue,
# which fails the subsequent exact Pell gate.
k,z=925661038,89522465495867681358
a=80142718284588195438901552183918752994153
y=165734916670448125272998970610
assert a*a+y*y==W(z) and z%25==8 and k%500==38
h=1415474463603884620067
assert 250*z*z+1-h*h==1274756444290241956512
assert (h+1)**2-(250*z*z+1)==1556192482917527283623
print('PASS cover: frozen residues, parity, true controls, open coefficient boundary')

# All Pell parameter indices are covered by complete periods, not a height scan.
assert EPS[0]**2-10*EPS[1]**2==1
assert all(isqrt(1+10*y*y)**2!=1+10*y*y for y in range(1,6))
for coefficient,primes in ((2,(7,53,571)),(52,(53,857))):
    rows=[]
    for p in primes:
        assert all(p%d for d in range(2,isqrt(p)+1))
        orbit=cycle(EPS,10,p)
        assert power(BETA,S,250,p)==(1,0)
        zz=power(BETA,E,250,p)[1]
        squares={j*j%p for j in range(p)}
        ok=set()
        for j,(x,_) in enumerate(orbit):
            r=coefficient*x*x
            if (11*r*r+(200*zz*zz+36)*r-16)%p in squares:ok.add(j)
        rows.append((len(orbit),ok))
    period=lcm(*(n for n,_ in rows))
    assert not any(all(j%n in ok for n,ok in rows) for j in range(period))
    print('PASS all Pell indices for R=',coefficient,'*x^2; common period',period)

# Rational E/T operations and the exact canonical decision.
def val(x,p=11):
    x=F(x);assert x
    a,b=abs(x.numerator),x.denominator;v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v
def flip(pair):
    k,r=map(F,pair)
    return k,((k*k-9)**2-125)/(100*r)
def jump(pair):
    k,r=map(F,pair);s=(25*r*r-11)/k
    rr=((4*s*s+99)**2-15125)/(12100*r)
    return (25*rr*rr-11)/s,rr
def decode(pair):
    k,r=map(F,pair);_,f=flip(pair)
    zz=(r+f)/(2*k);a=10*zz*zz-(k*k-9)/5
    assert a*a+(f-r)**2==W(zz)
    return zz
def canonical(pair):
    pair=tuple(map(F,pair));u,v=map(val,pair)
    if u>0 or 2*u*u-4*u*v+v*v+u:return None
    while (u,v)!=(0,0):
        old=-u
        if v<2*u:pair=flip(pair)
        pair=jump(pair);u,v=map(val,pair)
        assert 0<=-u<old and 2*u*u-4*u*v+v*v+u==0
    return decode(pair)
for seed,expected in (((542,18569),F(60)),((2,1),F(0)),((1,1),F(39,200))):
    assert canonical(seed)==expected
    assert canonical(jump(seed))==expected
    assert jump(jump(seed))==tuple(map(F,seed))
assert canonical((11,11)) is None
assert 948**2<250*60**2+1<949**2
assert 8*10**2+4*10+1==29**2
assert isqrt(8*204**2+4*204+1)**2!=8*204**2+4*204+1
print('PASS exact orbit decision: integer, local-only, sign-condition and Pell controls')

# Tiny exact initialization for every P^j, every subsequent E/T word.
a=1823282;b=767618913105439988410;c=42102180485820
assert b==10*(a*c-719*11**12)
assert b*b==-a**4*11**12+(100*c*c+18*11**20)*a*a+44*11**28
p=37;modulus=p**3
k=a*pow(11**4,-1,modulus)%modulus
y=b*pow(11**14,-1,modulus)%modulus
zz=c*pow(11**10,-1,modulus)%modulus
H=(pow(k,4,modulus)+44)%modulus
N=(H*H-176*y*y)%modulus
D=(H*H+4*pow(k,4,modulus)*y*y)%modulus
assert (k%p,y%p,zz%p)==(34,17,10)
assert N%p==22 and D==20*p*p
assert c%11!=0
print('PASS P-block entry: N mod37=22, D mod37^3=20*37^2, v11(Z*)=-10')
print('NO tenth H91 witness. Universal exclusions require the accompanying proofs.')
