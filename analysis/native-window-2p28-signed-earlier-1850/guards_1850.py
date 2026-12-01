from fractions import Fraction as F
def ln(x):
    assert x>=1
    e=max(0,x.numerator.bit_length()-x.denominator.bit_length()-1)
    v=x/2**e
    while v>=2: e+=1; v/=2
    a=F(1,2); b=1-1/v
    def box(t):
        q=sum(t**i/i for i in range(1,81))
        return q,q+t**81/(81*(1-t))
    l,u=box(a); g,h=box(b)
    return e*l+g,e*u+h
Z,H3,H5=28*2**54,27554**2,12000**2
lower,upper=ln(F(2))
assert F(693147,10**6)<lower and upper<F(694,1000)
assert F(10**6)<=min(H3,H5)
assert ln(F(3))[0]-upper/H3>F(2197,2000)
assert (ln(F(H3))[0]+ln(F(2197,2000))[0])*F(1,8)>F(251,100)
G=F(167,500)*H3**2+F(49,100)*H5**2
assert G/(Z*ln(F(Z))[0])<F(1,100)
l, r=50*lower,ln(F(Z))[0]
rm=ln(F(Z))[1]
err=F(1,840)*(F(3,2)/l**2+F(1,2)/r**2+1/l-1/rm)
assert err<F(4,100000)
assert ln(F(59,50))[1]/2+err+G/(Z*ln(F(Z))[0])<F(47,500)
C=F(693147,10**6)*1850*2**50
c=F(99,100)*C
assert C/2-F(1001,1000)*Z-G-230*upper>4162325549497254
assert c>=2**55 and F(621,1000)*c>Z and F(1850*2**50,2**13)>4*60011+400
assert 0<G/((Z-1)*ln(F(Z))[0])<F(1,100)
for p in (5,17):
    e=0
    while p**(e+1)<=Z: e+=1
    assert (p-1)*p**e>max(H3,H5)
    for a in (3,5):
        if a!=p:
            assert pow(a,(p-1)//2,p)==p-1 and pow(a,p-1,p*p)!=1
assert F(1,8)*F(5,37)==F(5,296)

