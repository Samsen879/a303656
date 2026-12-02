"""Exact new gates for ENERGY_COMPLETE_TAIL.md. Python standard library only.

This certifies finite arithmetic; the quantified infinite proof is in the note.
"""
from fractions import Fraction as Q
from math import gcd

def lb(x, n=32):
    u=(x-1)/(x+1)
    s=2*sum((u**(2*j+1)/Q(2*j+1) for j in range(n)), Q(0))
    return s, s+2*u**(2*n+1)/(Q(2*n+1)*(1-u*u))
ln2lo,ln2hi=lb(Q(2))
def lhi(n):
    k=n.bit_length()-1;den=1<<40
    return k*ln2hi+lb(Q(-(-(n*den)//(1<<k)),den))[1]
assert lhi(3)<Q(11,10) and lhi(5)<Q(81,50)
assert lhi(40000)<11 and 15*ln2lo+lb(Q(40000,32768))[0]>Q(21,2)
assert ln2hi+lb(Q(7,5))[1]<Q(21,20)
assert lb(Q(3))[0]>1 and 5**21<3**31 and 40000**2<3**31

def atan_bounds(x,n):
    assert n%2==0
    s=sum(((-1)**j*x**(2*j+1)/Q(2*j+1) for j in range(n)),Q(0))
    return s,s+x**(2*n+1)/Q(2*n+1)
a,b=atan_bounds(Q(1,5),8);c,d=atan_bounds(Q(1,239),2)
assert 16*a-4*d>Q(333,106)>Q(157,50)>3
assert 16*b-4*c<Q(355,113)<Q(22,7)
assert Q(99,70)**2>2

phi=list(range(40001))
for p in range(2,40001):
    if phi[p]==p:
        for n in range(p,40001,p):phi[n]-=phi[n]//p
s=0
for h in range(1,40001):
    s+=phi[h]
    if h>=100:assert 100*s<31*h*h
assert Q(3)/Q(157,50)**2+Q(25,80000)+Q(1,2*40000**2)<Q(61,200)
assert Q(31,100)*Q(11,10)+Q(3,400)<Q(7,20)
assert Q(31,100)*Q(81,50)+Q(5,1600)<Q(53,100)
for base,h0,A in ((3,32,Q(7,20)),(5,20,Q(53,100))):
    v=1;worst=(Q(0),0)
    for h in range(1,100):
        n=base**h-1;v=v*n//gcd(v,n)
        if h>=h0:
            r=lhi(v)/h**2;assert r<A
            if r>worst[0]:worst=(r,h)
    print('LCM',base,'all h>=',h0,'A=',A,'finite worst h=',worst[1])

pack=Q(51,50);pi_hi=Q(22,7);sqrt2_hi=Q(99,70)
lam=Q(1000001,1000000);lam0=Q(100003,100000)
assert Q(3**31,3**31-1)<lam and Q(40000,39999)<lam0
fine=((Q(5,14),Q(463,1000),Q(28,9),Q(3,2)),
      (Q(53,98),Q(631,1000),Q(16,7),Q(4,3)))
coarse=((Q(55,49),Q(1091,1000),Q(8,3),Q(3,2)),
        (Q(81,49),Q(1459,1000),Q(8,3),Q(3,2)))
for name,rows,la,lead_cap,end_cap,pcoef,Lmin in (
    ('fine',fine,lam,12,37,Q(85,84),30),
    ('coarse',coarse,lam0,28,123,Q(1),10)):
    for D,R,c,U in rows:
        assert D**3<R**4 and c<U**3
    lead=la*pack*pi_hi*sqrt2_hi*Q(9,10)*sum((c*R for D,R,c,U in rows),Q(0))
    endpoint=la*pack*Q(54,5)*sum((c*D*U for D,R,c,U in rows),Q(0))
    pterm=la*pcoef*2*pack*(Q(6,5)+Q(8,5*Lmin))
    assert lead<lead_cap and endpoint<end_cap and pterm<3
    print(name,'coefficients <',lead_cap,end_cap,3)
assert Q(9,10)*Q(21,20)+Q(8,5)-Q(9,10)*3<0
assert Q(98,53)<Q(14,5) and 3+Q(123,10)<16
assert 32**3>9*Q(28,9)**2 and 22**3>9*Q(16,7)**2
assert 7**3>9*Q(8,3)**2
assert Q(63,50)*40000/Q(21,2)==4800
assert Q(5,4)*112+28==168 and Q(5,4)*4800+16+3==6019
assert (36*2+8*3)*Q(41,25)==Q(3936,25)
assert Q(50,9)+Q(1475,324*140)<Q(28,5)
assert Q(8,3)*101*13*Q(28,5)+Q(208,3)<20000
print('PASS: B_E(z)=12*z^(-3/4)+168*z^(-7/8)+(6019+10*log(z)+37/log(z))/z')
print('Quantifiers: every integer z>=3^31; finite-prefix bridge additionally C>=140.')
