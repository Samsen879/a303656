from fractions import Fraction as F
from math import gcd,isqrt
M=216*13**2
q=7337305; X=314633186894048625
c,c2=3723409,3759913; h,h2=4466,4475
assert q==5*43*34127 and len({5,43,34127})==3
for p in (5,43,34127):assert all(p%i for i in range(2,isqrt(p)+1))
Q,Q2=c*c+q*q,c2*c2+q*q
for b,Q0 in ((c,Q),(c2,Q2)):
    assert gcd(b,q)==1 and q<=2*b and 4*b<=3*q
    assert X**39<=Q0**50<=4**50*X**39
x=F(h*h*(Q2*Q2+576)-h2*h2*(Q*Q+576),h*h*Q2-h2*h2*Q)
m=(x-48)/4
assert F(X,3)<=m<=X
w=x-Q-F(576,Q); w2=x-Q2-F(576,Q2)
assert w>0 and w2>0 and w!=w2
assert F(h*h,Q)/w==F(h2*h2,Q2)/w2  # first derivatives squared
assert F(h*h,Q)/w**3!=F(h2*h2,Q2)/w2**3  # second derivatives squared

def eg(a,b):
    if b==0:return 1,0
    v,u=eg(b,a%b);return u,v-(a//b)*u
for b,Q0 in ((c,Q),(c2,Q2)):
    uc,vq=eg(b,q); assert uc*b+vq*q==1
    for phase,A0,B0 in ((73,223,199),(181,61,37)):
        assert gcd(M,q)==1
        bsol=B0+M*((-24*pow(b,-1,q)-B0)*pow(M,-1,q)%q)
        asol=(24+bsol*b)//q
        assert (asol-A0)%M==0
        f=(asol-q)**2+(bsol+b)**2
        assert f%4==0 and f//4%216==phase
        D=asol*b+bsol*q
        Dstar=uc*(Q0*A0-24*q)+vq*(Q0*B0+24*b)
        assert (D-Dstar)%(M*Q0)==0

def g(B,Fh,delta):
    return max(B,5*B/2-(Fh+F(1,2)-delta)/2,3*B-F(1,2)-delta/2-max(0,Fh+B-F(1,2)-2*delta)/4)
assert F(2,3)-g(F(39,100),F(39,100)-F(1,6),F(1,10))==F(1,300)
assert 4*F(39,100)-F(2,3)==F(67,75)
assert g(F(2,5),F(2,5)-F(1,6),F(1,15))==F(2,3)
print("Native first-derivative crossing, distinct curvatures, and both original CRT sheets passed.")
print("Short-interval saving and the critical principal budget exponent matched exactly.")

