from fractions import Fraction
from math import isqrt

def reduce4(a,b,c):
    x,y,z,w=1,0,0,1
    assert a>0 and a*c-b*b==4
    while True:
        r=round(Fraction(-b,a))
        y,w=y+r*x,w+r*z
        b,c=b+r*a,c+2*r*b+r*r*a
        if a<=c:
            return (a,b,c),(w,-y,-z,x)
        a,b,c=c,-b,a
        x,y,z,w=y,-x,w,-z

U=21680
A=1+30*U*U
B,S=5*A-4,5*A-2
p=79
assert A%(p*p)==0 and A%(p**3)!=0
assert (31*31-250)%p==0
assert isqrt(1+2250*U*U)**2!=1+2250*U*U
for K,J,shape,delta in (
    (70476077039,-1961208022,(2,0,2),1),
    (70219969862,-6315030031,(1,0,4),2),
):
    assert K*K+J*J==5*A*B and 2*abs(J)<=K
    reduced,(a,b,c,d)=reduce4(S-K,J,S+K)
    assert reduced==shape
    if delta==2:
        c,d=2*c,2*d
    assert a*d-b*c==delta
    assert a*a+b*b+c*c+d*d==delta*S
    for t,det in ((a+d,delta),(a-d,-delta)):
        assert pow((t*t-4*det)%p,39,p)==p-1
assert 88052981853**2+34553945880**2==9*A*B
print("both Gram charts, both determinant signs, exact norm: PASS")

