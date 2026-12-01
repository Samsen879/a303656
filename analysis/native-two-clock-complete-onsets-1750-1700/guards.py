from fractions import Fraction as F
from math import gcd
def logbox(x):
    x=F(x)
    assert x>=1
    s=0
    while x>=2:x/=2;s+=1
    def box(t):
        z=sum(t**j/j for j in range(1,91))
        return z,z+t**91/(91*(1-t))
    lo,hi=box(F(1,2));l,h=box(1-1/x)
    return s*lo+l,s*hi+h

H3,H5=17500**2,12500**2
E=F(167,500)*H3**2+F(49,100)*H5**2
lo2,hi2=logbox(2)
assert F(693147,10**6)<lo2 and hi2<F(694,1000)
assert (F(11,10)-logbox(3)[1])*H3>1+27000*hi2
assert logbox(3)[0]-hi2/H3>F(2197,2000)
assert F(2197,2000)*H3>1 and min(H3,H5)>10**6
for L,Z,slack,tag in ((1750,35*2**54,8439485607512291,1860),(1700,34*2**54,6961544947297650,1858)):
    ell=L*2**50
    C=F(693147,10**6)*ell
    c=F(99,100)*C
    a,b=F(91,100)*c,F(621,1000)*c
    loZ,hiZ=logbox(Z)
    assert loZ>40 and a>b>Z
    assert 0<E/((Z-1)*loZ)<F(1,100) and C/2-F(1001,1000)*Z-E-230*hi2>slack
    assert F(ell,2**13)>4*60011+400
    assert logbox(3)[1]*(a+4)+2*hi2<c and logbox(5)[1]*(b+4)+2*hi2<c
    assert logbox(F(60,50))[1]/2+F(4,100000)+E/(Z*loZ)<F(47,500)
    assert (((Z-1)//2)**32).bit_length()-1==tag
    assert (H5**32).bit_length()-1==871
    depths=[]
    for p in (5,17):
        e=0
        while p**(e+1)<=Z:e+=1
        depths.append(e)
        assert (p-1)*p**e>max(H3,H5)
        for base in (3,5):
            if base!=p:assert pow(base,(p-1)//2,p)==p-1 and pow(base,p-1,p*p)!=1
    assert depths==[25,14]
    print(L,tag,depths)
