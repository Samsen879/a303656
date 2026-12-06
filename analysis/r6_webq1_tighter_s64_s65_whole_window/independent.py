"""Independent rational controls for the three audited Q1 routes."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod

def box_unit(y):
    assert 1<=y<=2
    t=(y-1)/(y+1)
    lower=2*sum((t**(2*j+1)/(2*j+1) for j in range(42)),F())
    return lower,lower+2*t**85/(85*(1-t*t))

L2,U2=box_unit(F(2))
def log_box(n):
    x=F(n)
    assert x>=1
    j=x.numerator.bit_length()-x.denominator.bit_length()
    if x<2**j:
        j-=1
    L,U=box_unit(x/2**j)
    return j*L2+L,j*U2+U

def coset_constants():
    l=F(401,100)
    # (amin, u, invw, D/w, Tmin, prefix, leading, p-term,
    # upper sqrt(prefix), upper (leading^2)^(-1/6)).
    cases=((170,F(23,200),F(29,100),F(303,500),30,F(21,5),13,F(31,2),F(41,20),F(3,7)),
           (1000,F(63,1000),F(159,1000),F(781,1000),100,F(13,4),9,F(12),F(181,100),F(1,2)),
           (10000,F(3,100),F(74,1000),F(112,125),464,F(113,40),7,F(21,2),F(1681,1000),F(10,19)),
           (10**6,F(63,10000),F(159,10000),F(977,1000),10**4,F(259,100),6,F(19,2),F(161,100),F(5,9)))
    for a,u,v,d,T,pref,A,B,s,r in cases:
        assert l*a*u**3>1 and a*v**3>l
        assert 1/(1+u)-v>d
        assert T**3<=a*a and F(253,100)**3>l*l
        assert F(253,100)/d+F(1,2*T)<pref
        assert s*s>pref and (A*r**3)>1
        assert F(4,3)*pref*s+pref**2*r/9<A
        assert pref**3*12*l<B**3
        assert 1+F(1,a)+16*l/B < B
    log3,log5=log_box(3),log_box(5)
    assert 4*log3[1]*log5[1] < 3*F(59,25)
    assert log3[0]*log5[0]>F(7,4) and sum((log3[1],log5[1]))/2<F(3,2)
    assert (F(1541,1000)-F(3,2000))**2>F(59,25)
    assert (F(1541,1000)**3+F(9,4000)*F(1541,1000)**2)/F(7,4)<F(21,10)
    print("PASS all four Stepanov constant rows and the joint-order mass constant",flush=True)

def guards():
    Z=2**63
    H3,H5=42500**2,38000**2
    C=F(693147,10**6)*2**64
    c=F(99,100)*C
    L=63*L2
    assert L>F(218,5) and C<2**66
    assert c>=2*63*U2+140 and c*c>9*Z and c>2**63
    assert F(1,420)/L+F(2,Z)<F(9,100000)
    Qup=F(1001,1000)*Z+F(167,500)*H3**2+F(49,100)*H5**2
    Iup=log_box(216)[1]+F(Z,2)*(1+F(1,420)/L)+F(7,25)*H3**2+F(41,100)*H5**2
    assert C-10**12-Qup>1442304218692923990
    assert C/2-230*U2-Iup>12588772700546479
    primes=[p for p in range(3,48,2) if all(p%d for d in range(2,isqrt(p)+1))]
    assert prod((1-F(1,p*p) for p in primes),start=F(1))/4+F(17,10**6)<F(407,2000)
    assert F(407,1600)*log_box(3)[1]+F(3,4*10**6)<F(7,25)
    assert F(407,1600)*log_box(5)[1]+F(5,16*10**6)<F(41,100)
    conservative = 2*C/2-F(1001,1000)*Z-F(167,500)*(45000**2)**2-F(49,100)*(40000**2)**2-230*U2
    assert conservative>929701155567923830
    assert 10**12/2-2**36-60068>430000000000
    print("PASS conservative s65 square-root gate, separate s64 full-Q and inert-Q_I gates",flush=True)

def diagonal_and_obstruction():
    labels=Counter(3**u+5**v for u in range(100) for v in range(100))
    assert sum(n*n for n in labels.values())==10002 and labels[28]==2
    def floor(x):return x.numerator//x.denominator
    X=F(401,4)
    assert floor(2*X)-floor(X)==100 and X/100==F(401,400)
    for s in (0,2,28):
        assert floor(2*X-s)-floor(X-s)==100
    assert (1+F(1,10**12))*(32+F(240,2**63))/((F(157,50)**2)*F(27,50))<7
    P0=[2]+[p for p in range(3,35802,4) if all(p%d for d in range(2,isqrt(p)+1))]
    for extra in ((5,),(5,17)):
        delta=prod((1-F(1,p) for p in (*P0,*extra)),start=F(1))
        assert delta>F(1,10)
    low=73000*L2
    assert low>24000
    assert low**2/800-60*low-6889>F(302999,9)
    print("PASS original label collision, real denominator, and positive-gcd lower obstruction",flush=True)

if __name__=="__main__":
    coset_constants()
    guards()
    diagonal_and_obstruction()
