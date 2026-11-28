"""Native repeated-root precision control for the full-AP budget theorem."""
from math import gcd

A,B=9**9,25**9
H,D,E=3*A+25*B,12*B-3*A,A+10*B
h=D-5; Delta=h*h+20*E
assert (38*38+1)%289==0 and (2928*2928+1)%4913==0
assert (Delta-100+20*(h+10)*38)%289==0
assert (Delta-100+20*(h+10)*2928)%4913==4*17**2
assert (h+10)%17!=0
for z in range(-1,18):
    y=20+170*z
    t,rem=divmod(5*y*y-h*y+5+3*h-E,10)
    assert rem==0
    P=(h-3*t,t); Q1=(P[0]+1,P[1]+3); Q2=(P[0]+3-y,P[1]-1-3*y)
    N=lambda v:v[0]*v[0]+v[1]*v[1]
    n=N(P)+H
    assert N(Q1)+9*A+B==N(Q2)+A+5*B==n
    x,w=Q1
    assert (15*x-8*w)%289==(8*x+15*w)%289==0
    assert gcd(x,w)%17!=0
    # Multiplying by conjugate(-3+i) gives the Gaussian quadratic exactly.
    assert (-3*x+w,-x-3*w)==(5*y*y-h*y+5-E,-h-10)
assert 170%17==0 and 170%289!=0
assert 25**22>9**32 and 25**24>9**32
print('PASS: L=9, (4-i)^2 divides Q1 for every y=20+170z, but 17^2 does not divide the period')
print('PASS: discriminant valuation is exactly 2; rational content is not the cause')
print('PASS: ordinary-height per-prime identity strategy has at most 10 copies, or 5 for both gaps')
