"""Rational guards and original physical endpoint controls for both onsets."""
from fractions import Fraction as F
from math import prod

def bounds(x):
    x = F(x)
    p = x.numerator.bit_length()-x.denominator.bit_length()
    if x < F(2)**p:
        p -= 1
    def atanh(y):
        t = (y-1)/(y+1)
        value = 2*sum(t**(2*n+1)/(2*n+1) for n in range(60))
        return value, value+2*t**121/(121*(1-t*t))
    a, b = atanh(x/2**p)
    l, h = atanh(F(2))
    return a+p*l,b+p*h

def powers(p,z):
    e = 0
    while p**(e+1) <= z:
        e += 1
    return e

LOG2, LOG2U = bounds(2)
AP_BITS = 4*60011+400
assert F(693147,10**6)<LOG2
assert 16*F(31,100)**2*F(19,100)<F(2,3)**3
csmax = F(5008291,10**6)
t0 = F(8,225)*F(13,100)/csmax
assert t0 == F(41600,45074619)
assert 10*(1+F(1,10**18))*F(1,2**220)*(1/t0**2+128/t0)<F(1,10**18)
assert 2*128**2*F(1,2**230)<F(1,10**18)
def cost(x):
    return (x**32).bit_length()-1

for L,Z,i,j,slack in (
    (1850,28*2**54,27554,12000,14290788915897387),
    (2048,2**59,27554,15092,4162325549497254),
):
    h3,h5 = i*i,j*j
    l,u = bounds(Z)
    K = F(167,500)*h3*h3+F(49,100)*h5*h5
    C = F(693147,10**6)*L*2**50
    c = F(99,100)*C
    assert 2**57<Z and 40<l<=u<41
    assert c>=2**55 and c>2*u+140 and c*c>9*Z
    assert F(621,1000)*c>Z
    assert K/((Z-1)*l)<F(1,100)
    assert C/2-F(1001,1000)*Z-K-230*LOG2U>slack
    assert F(L*2**50,2**13)>AP_BITS
    for axis,rate,transient in ((3,F(91,100),3),(5,F(621,1000),1)):
        assert (rate*c+transient+1)*bounds(axis)[1]+bounds(4)[1]<c
    assert bounds(3)[0]-LOG2U/h3>F(2197,2000)
    assert bounds(h3)[0]+bounds(F(2197,2000))[0]>8*F(251,100)
    assert F(1,8)*F(5,37)==F(5,296)
    ll = 50*LOG2
    theta_error = (F(3,2)/ll**2+F(1,2)/l**2+1/ll-1/u)/840
    terminal = bounds(F(59,50))[1]/2+theta_error+K/(Z*l)
    assert theta_error<F(4,10**5)
    assert terminal<F(47,500)
    # The inherited explicit inert Euler constant yields W_I<19 here.
    assert F(761,100)*u<(19*F(99,100)-F(1,10**12))**2
    assert 2*F(27,100)*F(7,6)*19/F(13,100)-1<128
    assert tuple(powers(p,Z) for p in (5,17))==(25,14)
    for p in (5,17):
        n = powers(p,Z)
        assert (p-1)*p**n>max(h3,h5)
        for a in (3,5):
            if a != p:
                assert pow(a,(p-1)//2,p)==p-1 and pow(a,p-1,p*p)!=1
    budgets = tuple(map(cost,((Z-1)//2,h3,h5)))
    assert all(n<=m for n,m in zip(budgets,(1855,943,888)))
    print("onset multiplier",L,"reservoir budgets",budgets,
          "retained depths",(25,14),"directed lattice lower floor",
          (C/2-F(1001,1000)*Z-K-230*LOG2U).__floor__())

for X in map(F,("401/4","10401/2","1000003/8","1189/8","101")):
    N = (2*X).__floor__()-X.__floor__()
    assert abs(N-X)<=F(1,2)
    labels=(28,28,11,29)
    assert all((2*X-s).__floor__()-(X-s).__floor__()==N for s in labels)
assert all(224201585006408+x+2==y for x,y in (
    (1169646615,224202754653025),(962320317,224202547326727),
    (1068668446,224202653674856),(873035956,224202458042366),
))
print("original shifted floors, repeated labels, moment separation and four strict numerators")
