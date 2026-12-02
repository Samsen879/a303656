from fractions import Fraction as F
from math import isqrt
B,C=3**92378,3**22610
A,S=(B-C)//2,(B+C)//2
Q=169*A*S
H=isqrt(169*(isqrt(2*B*B+25)**2-B*B))
m=2*3**22611
a=5*H//8+173
b=a+262144*m-1
assert 12*B<H<=13*B
assert 13*C*C<2*B and C>2
assert 13*B+2*(isqrt(B)+1)<F(273,20)*B
N=3**23579
M=N//13
assert N*N*C*C==B and 14*M>=N
assert 12*M*M*(4*(C+1)**2+169*C*C)<13*B
assert 78*(2*(4*M).bit_length()+6)<=M
assert F(22,7)**2/8-F(3,4)<F(1,2)
assert 2*C*C*M*M*294>=3*B
u,v=3*M,3*M-1
assert 13*B*(u*u-v*v)>(C+1)*2*u*v
assert F(39,4)*B+C<H
center=F(65*B,8)
w=14*C*C
lo=-(-(center-w).numerator//(center-w).denominator)
hi=(center+w).__floor__()
assert isqrt(89)**2!=89
assert F(169,8)*(1-F(4,13*C))>14
assert 1<=lo<=a<=b<=hi<=H and hi-lo+1==28*C*C
x,y=39*A//2,26*S//3
assert 2*x==39*A and 3*y==26*S and x*y==Q
center=F(65*B,12)
w=3**46189//2
assert 6*(4*(w+1)**2+169*C*C)<13*B and abs(x-y-center)<=w
assert x%2197 and y%2197 and x%169==0 and y%13==0 and y%169
print("exact bounds pass: both signs; fraction >= 1/(3822 C), < 1/(6 C)")
print("literal missed band has 28 C^2 integer magnitudes and contains the fixed gcd span")

