from fractions import Fraction as F
from math import isqrt

def logs(x, n=32):
    y = (x-1)/(x+1)
    a = 2*sum(y**(2*j+1)/(2*j+1) for j in range(n))
    return a, a+2*y**(2*n+1)/((2*n+1)*(1-y*y))

def ilog(x):
    k = x.bit_length()-1
    l,h = logs(F(x,2**k))
    a,b = logs(F(2))
    return l+k*a, h+k*b

def ceil(x):
    return -(-x.numerator//x.denominator)

def sqrt_up(x, grid=2**300):
    return F(isqrt(x.numerator*grid*grid//x.denominator)+1,grid)

dl, dh = F(13815510,10**6), F(13815511,10**6)
l,h = ilog(10**6)
assert dl < l < h < dh
ul = F(254,5)-dh

def ap_error(v):
    return F(3,125)*(1/v+F(3,2)/v**2)

assert logs(ul/dh)[0]/2-ap_error(dl)-ap_error(ul) > F(4897,10000)
# Rerun agent_tail/verify_inert_projection.py to certify this sieve sum.
assert F(8462460465035,10**12)*F(14897,10000) > F(63,5)

scale = 10**18
base, target = 224201585006408, 224202369437801
A = 1/(1-F(291803558458345998,10**24))
beta = F(271772074279126736580-759407019371064967,10**24)*A
k0, eps, f = F(8,225), F(1,2**220), 1+F(1,scale)

def gate(x,w,original_comparison=False):
    Z, C = 21*x//64, F(693147,10**6)*x
    l,h = ilog(Z)
    assert l > F(254,5) and F(693147,10**6) < ilog(2)[0]
    L,U = F(l.numerator*10**6//l.denominator,10**6), F(ceil(h*10**6),10**6)
    if original_comparison:
        L,U = F(50),F(51)
    assert x <= 2**76 and C >= 2*Z and C >= 140 and Z >= 3**31
    assert F(104,69)*Z+230 < F(x,2)
    assert F(x,32) > 10*2**33+320
    assert 1000*(1+F(1,2**230)) < 1024

    S = F(891,500)*(U+1/(2*L))
    W = sqrt_up(F(761,100)*U,10**12)
    Phi = F(50,9)/C*(F(3,2)*(S-L)+F(8,5))
    Phi += F(325,108)*Z/C**2+F(775,72)*S/C**2
    PhiI = F(50,9)/C*(W-F(63,5))+F(325,108)*Z/C**2+F(80,27)*W/C**2
    assert 0 < PhiI < Phi < F(1,16)

    tail = F(12,isqrt(isqrt(Z**3)))+F(168,isqrt(isqrt(isqrt(Z**7))))
    tail += (6019+10*U+37/L)/Z
    raw = F(101,100)*(24*tail+F(3936,25*Z))*F(2500,24649)
    raw += (20000*(1+F(25*(75 if original_comparison else 76),18))+512)/C
    g = F(111,20) if original_comparison else sqrt_up(F(301,500)*U,10**6)
    assert g*g > F(301,500)*U
    t = k0*w/g
    delta = F(15,2)*F(4*11**11,13**13)*(w-beta)**13/(A**12*w*w)
    test = g*g/(k0*k0*A**3)*((A-1)*F(7,20)+beta*F(31,100))+delta/t**2
    common = delta+f*(raw+Phi+(4 if original_comparison else 3)*eps)/t**2
    common += 6*f*eps/t
    return t, common+2*f*sqrt_up(Phi*test), common+2*f*sqrt_up(PhiI*test)

t, full, inert = gate(2**75,F(17,100),True)
room = F(target-base-2,scale)
old_need, new_need = [(v-room)*t*t/f for v in (full,inert)]
assert F(4703904,10**22) < old_need < F(4703905,10**22)
assert F(2112885,10**22) < new_need < F(2112886,10**22)

_, _, paid = gate(11*2**72,F(43,250))
assert ceil(paid*scale) == 781527900
assert base+ceil(paid*scale)+2 == 224202366534310 < target
