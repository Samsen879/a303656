from fractions import Fraction as F
from math import gcd
X,t,s,p,d=1728000,19808,32,21433,7
h=(t-s)//4
for q,a,expected in ((13,2,(708901,276901)),(17,5,(194509,2313036))):
    M=d*q
    assert gcd(p,M)==1 and h%q
    k=h*pow(q,-1,p)%p
    k+=p*((a-k)*pow(p,-1,d)%d)
    for Y,num in zip((X,2*X),expected):
        A=F(Y-s,4); C=F(Y-t,4)
        left=((k-A/q)/(d*p))%1
        right=(F((a*q-h)*pow(p,-1,M),M)-C/(p*M))%1
        assert left==right==F(num,p*M)
        for j in range(-2,3):
            u=k+j*d*p
            assert (u*q-h)%p==0
            assert gcd(u,(u*q-h)//p)==gcd(u,h)
print("Exact actual endpoint phase and primitive gcd identity")
