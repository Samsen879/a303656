from fractions import Fraction as Q
from math import gcd, lcm

W,a=695533608,644012603
s,t=3**10+5**8,3**12+5**8
D=t-s
assert D==8*3**10 and gcd(a-s,D)==1
u1,u2=23*107,23*199
h=gcd(u1,u2); m=lcm(u1,u2)
assert [gcd(k*D*(u2//h-u1//h),m) for k in (1,107,199)]==[23,23*107,23*199]
u,v=u1,59*67
assert gcd(u,v)==gcd(u*v,W*D)==1
j=(a-s)*pow(u,-1,W)%W
k0=((D*pow(u,-1,v)-j)*pow(W,-1,v))%v
P=W*u*v
r=(s+u*(j+W*k0))%P
assert (r,P)==(3685384231772939,6766382551315464)
def fl(T):
    return (Q(T-t,P)+Q(D*pow(v,-1,W*u),W*u)-Q(j*pow(v,-1,W),W)).__floor__()
for L,R,wanted in ((r-1,r,1),(r,r+P-1,0),(r,r+P,1)):
    assert fl(R)-fl(L)==(R-r)//P-(L-r)//P==wanted
x,y,k=Q(371,1000),Q(641,1000),Q(1,16)
H=x+y-1+k
e=max(3*x/2+y/2,x/2+y)+H/4+k/2
assert e==Q(7415,8000) and max(e,1-k)<Q(94,100)
print("Verified reciprocal endpoint counts, shared-prime gcds, and exponent margins.")
