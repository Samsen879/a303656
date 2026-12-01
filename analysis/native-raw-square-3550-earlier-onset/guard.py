from fractions import Fraction as F
for m,j,j5,expect,budgets in ((3650,28,13000,15300000000000000,(1881,960,874)),
                              (3550,27,13500,10100000000000000,(1880,960,878))):
    ell=m*2**50
    Z,H3,H5=j*2**55,32768**2,j5**2
    C=F(693147,10**6)*ell
    c=F(99,100)*C
    a,b=F(91,100)*c,F(621,1000)*c
    K=F(167,500)*H3**2+F(49,100)*H5**2
    d=C/2-F(1001,1000)*Z-K-230*F(694,1000)
    assert d>expect and F(ell,2**13)>4*60011+400 and a>b>Z
    assert c>2*52+140 and c*c>9*Z and c>=2**55
    e=Z.bit_length()-1
    t=1-F(2**e,Z)
    LZ=e*sum(F(1,k*2**k) for k in range(1,81))+sum(t**k/k for k in range(1,81))
    assert LZ>40 and 0<K/((Z-1)*LZ)<F(1,100)
    assert F(1098613,10**6)*(a+4)+F(1386295,10**6)<c
    assert F(1609438,10**6)*(b+4)+F(1386295,10**6)<c
    assert tuple((x**32).bit_length()-1 for x in ((Z-1)//2,H3,H5))==budgets
    for p in (5,17):
        e=0
        while p**(e+1)<=Z:e+=1
        for base in (3,5):
            if base==p:continue
            assert pow(base,(p-1)//2,p)==p-1
            assert pow(base,p-1,p*p)!=1
        assert (p-1)*p**e>max(H3,H5)
    print(m,d.__floor__(),budgets)
