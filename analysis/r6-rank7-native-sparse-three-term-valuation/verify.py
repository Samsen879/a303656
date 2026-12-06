from math import gcd

A,B,c = 3**113,5**200,7986363
X,Y = 3**61,5**10
W = A+B-c
a,b = A*X**7,B*Y**7
C,rem = divmod(a+b-W,441*39929)
assert rem == 0 and C.bit_length() == 832
assert c == 3*449*77**2
assert gcd(C,ABXYW := A*B*X*Y*W) == gcd(C,c*(A+B)) == 1

u,v = X**7-1,Y**7-1
D1 = a*u+b*v
theta = 3**56*5**100*(u-v)*pow(77,-1,C)%C
assert (theta**2-449*W)%C == ((A+B)*pow(3*77**2,-1,C)*D1)%C
assert gcd(C,theta**2-449*W) == gcd(C,D1) == 1

# The doubled valuation is sharp. The unitary support is 125.
n,u,v = 875,5,120
g = gcd(n,u+v,u*u+v*v)
assert g == 25 and gcd(n,u,v) == 5
assert gcd(n,pow(g,n.bit_length(),n)) == 125