#!/usr/bin/env python3
"""Offline O5 H91 certificates, Python standard library only.

Checks both compact guards, the COMPLETE actual order domain <=1000,
the original two-trace false positive, exact depth countercontrols, and
an ordinary passing AP for two specified primes. No global tenth term
or complete fixed-factor exclusion is asserted.

The small-order canonical seed has the size of the old resultant; this
replay does NOT claim an asymptotic improvement for the full B.
"""
from math import gcd, isqrt
from hashlib import sha256
import json, time

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g=gcd(E,S);B=S//g;G=(39480499,2496966)
assert g==600836544 and B%2 and E%128==S%128==64

def pmul(x,y,M):
    a,b=x;c,d=y
    return ((a*c+250*b*d)%M,(a*d+b*c)%M)

def pell(n,M):
    negative=n<0;n=abs(n);r=(1%M,0);a=G
    while n:
        if n&1:r=pmul(r,a,M)
        a=pmul(a,a,M);n//=2
    return (r[0],-r[1]%M) if negative else r

def W(z,M):return (100*pow(z,4,M)+36*z*z+5)%M

def rmul(x,y,M=None):
    a,b=x;c,d=y;z=b*d
    u,v=a*c-49284*z,a*d+b*c-356*z
    return (u,v) if M is None else (u%M,v%M)

def rsub(x,y,M=None):
    a,b=x[0]-y[0],x[1]-y[1]
    return (a,b) if M is None else (a%M,b%M)

def dickson(n,M=None):
    a,b=(2,0),(0,1)
    for bit in bin(abs(n))[2:]:
        ev=rsub(rmul(a,a,M),(2,0),M)
        od=rsub(rmul(a,b,M),(0,1),M)
        a,b=(od,rsub(rmul(b,b,M),(2,0),M)) if bit=='1' else (ev,od)
    return a

def relation(a,b,M):return rsub(dickson(a,M),(2*pell(2*b,M)[0],0),M)

def index(m,basis=None):
    assert m>0 and B%m==0
    n=g*m
    u=(m,0);v=(pow(E//g,-1,m) if m>1 else 0,g)
    if basis is not None:u,v=basis
    assert abs(u[0]*v[1]-u[1]*v[0])==n
    assert all((a*E-b)%n==0 for a,b in (u,v))
    # A certified member of the same ideal supplies the modular seed.
    A,C=rsub(dickson(m),(2,0))
    M=(A-178*C)**2+17600*C*C
    assert M>0
    columns=[]
    for a,b in (u,v,(u[0]+v[0],u[1]+v[1])):
        x,y=relation(a,b,M)
        columns.extend(((x,y),(-49284*y%M,(x-356*y)%M)))
    answer=M
    for i in range(6):
        for j in range(i):
            a,b=columns[i];c,d=columns[j]
            answer=gcd(answer,a*d-b*c)
    return answer

def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def omul(x,y,M):
    a,b=x;c,d=y
    return ((a*c-3*b*d)%M,(a*d+b*c+b*d)%M)

def run():
    begin=time.monotonic()
    assert gcd(W(pell(E,S)[1],S),S)==1
    assert S//gcd(S,pell(S,S)[1])==30361==97*313
    assert prime(97) and prime(313) and 97%4==313%4==1
    print('PASS compact original-step guards',flush=True)

    domain=[m for m in range(1,1001) if B%m==0]
    maxima=[m for m in domain if not any(n>m and n%m==0 for n in domain)]
    assert len(domain)==240 and len(maxima)==141
    assert all(any(n%m==0 for n in maxima) for m in domain)
    for m in maxima:
        assert index(m)==2000*(5 if m%5==0 else 1),m
    assert all(B%m for m in (1001,1002)) and B%1003==0
    print('PASS all-prime fixed-origin order exclusion: r>=1003; 240 orders, 141 maximal columns',flush=True)

    p=466079;N=233039;r=32355
    assert prime(p) and prime(397) and prime(587) and N==397*587
    assert pell(N,p)==(1,0) and all(pell(d,p)!=(1,0) for d in (397,587))
    assert (E+89*S)%N==r and gcd(2*r,N)==1 and S%397 and S%587==0
    assert W(pell(E+89*S,p*p)[1],p*p)==5281*p
    u=(1,-67380213390336);v=(191949,-12933564932752656192)
    n=g*587
    assert u[0]*v[1]-u[1]*v[0]==-n
    assert all((a*E-b)%n==0 for a,b in (u,v))
    T=2*pell(2*(E+89*S),p)[0]%p
    assert T==316830 and (T*T+356*T+49284)%p==0
    rows=[]
    for a,b in (u,v,(u[0]+v[0],u[1]+v[1])):
        A,C=dickson(a,p)
        rows.append(((A+C*T)%p,2*pell(2*b,p)[0]%p))
    assert rows==[(316830,316830),(420448,420448),(446396,54454)]
    assert index(587,(u,v))==2000
    assert pell(2*n,p)==(106633,227047)
    print('PASS original full-basis two-trace ghost; third trace removes it',flush=True)

    p=66587
    assert prime(p)
    z=pell(E+1725*S,p)[1]
    a,b=(2*z*z-1)%p,-(6*z*z+1)%p
    assert z==41859 and (a+b*19600)%p==0
    assert 265*265-265*17+3*17*17==p
    assert (265-17*19600)%p==0
    columns=[(p,0),(0,p),(a,b),(-3*b,a+b)]
    ideal_norm=0
    for i in range(4):
        for j in range(i):
            x,y=columns[i];u,v=columns[j]
            ideal_norm=gcd(ideal_norm,x*v-y*u)
    assert ideal_norm==p
    assert omul((25,63),(33,2),80)==(47,15)
    print('PASS actual principal nonunit ideal in the maximal quadratic order',flush=True)
    assert W(pell(E+5448698435670*S,p**4)[1],p**4)==63538*p**3
    assert W(pell(E+11355151512922*S,p**3)[1],p**3)==62763*p**2
    step=170529307*S
    assert pell(step,p**2)[1]==0 and pell(step,p**3)[1]!=0
    assert 11355151512922==5448698435670+170529307*34636
    print('PASS true-subfamily depth-3 origin repaired to finite even valuation2',flush=True)

    p=1439;q=1169443643;t0=318248790538645;M=604977169601261
    assert all(prime(x) for x in (p,q,719,406339))
    assert M==719*p*p*406339
    assert t0%719==205 and t0%(p*p)==1010400 and t0%406339==0
    for ell,modulus,want in ((p,p**3,757*p*p),(q,q,241169895)):
        assert W(pell(E+S*t0,modulus)[1],modulus)==want
        x,z=pell(S*M,modulus)
        assert z==0 and x*x%modulus==1
    assert (10*W(pell(E+S*t0,4259**2)[1],4259**2)+23)%4259**2==4259*4017
    print('PASS ordinary AP: t=318248790538645+604977169601261*u; v1439=2, v1169443643=0',flush=True)
    print(json.dumps({'status':'PASS','seconds':time.monotonic()-begin,
                      'scope':'fixed-order bound and specified finite-prime certificates; tenth term UNKNOWN'}))

if __name__=='__main__':run()
