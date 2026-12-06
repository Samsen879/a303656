from fractions import Fraction as F
from math import gcd
rows=((37,12,5),(178,17,13),(127,48,29),(337,12,5))
for a,b,d in rows:
    assert a>abs(b) and gcd(a,b)==1
    for g in (1,2,3,4,6,8,12,24):
        n=24//g; L=864*d
        c0=-n*pow(b,-1,a)%a; e0=(n+b*c0)//a
        q=a*a+b*b
        for j in (-13,0,7,28):
            c,e=c0+a*j,e0+b*j
            assert a*e-b*c==n
            cl,el=c%L,e%L
            t=(c-cl)//L
            u,v=divmod(a*el-n-b*cl,L)
            assert v==0 and (b*t-u)%a==0
            A=a
            while (h:=gcd(A,L))>1:A//=h
            if A>1:
                assert (t+pow(L,-1,A)*(n*pow(b,-1,A)+cl))%A==0
            val=F(g*g*q+c*c+e*e-48,4)
            U=F(c,a)
            assert val==F(1,4)*(g*g*q+q*U*U+F(2*b*n,a)*U+F(n*n,a*a)-48)
print("PASS shared and coprime CRT completions of actual determinant")
# With test density psi(t)=t^2 and starts in a single supported interior interval,
# both literal shifted endpoints have precisely the integrated kernel.
from itertools import product
Z0,H,Y=100,11,100
for m in range(Z0+H+1,Z0+Y):
    lhs=F((m-Z0)**3-(m-H-Z0)**3,3*Y**3)
    a=F(m-Z0,Y);b=F(H,Y)
    rhs=F(H,Y)*(a*a-a*b+b*b/3)
    assert lhs==rhs
assert -F(1,4)+3*29*F(1,1000)+2*(1-F(47,50))<-F(1,30)
print("PASS both literal endpoints, smoothed average power margin")
