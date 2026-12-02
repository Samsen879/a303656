from fractions import Fraction
from math import gcd, isqrt, prod

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E, S)
d, rem = divmod(S, 657*275*g)
assert (g, rem, d.bit_length()) == (600836544, 0, 755)
def prime(q):
    return q > 1 and all(q % i for i in range(2, isqrt(q)+1))
stock = [q for q in range(13, 17924) if d % q == 0 and prime(q)]
assert len(stock) == 89 and prod(stock) == d and d % 221 == 0
R = Fraction(9*d, 6*prod(q-1 for q in stock))
assert R < 3 and 104*R < 320
assert Fraction(52*3*8**3, 160000) < Fraction(1, 2)
assert all(prod(w) <= (8*min(w)-1)**3
           for w in ((6048,40,88), (6048,200,88)))

def D(n, t, mul, sub, two):
    x, y = two, t
    for bit in bin(n)[2:]:
        z = sub(mul(x,y), t)
        if bit == '1':
            x, y = z, sub(mul(y,y), two)
        else:
            x, y = sub(mul(x,x), two), z
    return x

def pell(n, m):
    return D(n, 38, lambda x,y:x*y % m, lambda x,y:(x-y) % m, 2)

def trace(n):
    def mul(u, v):
        a,b = u
        c,e = v
        return a*c-49284*b*e, a*e+b*c-356*b*e
    return D(n, (0,1), mul, lambda u,v:(u[0]-v[0],u[1]-v[1]), (2,0))

for a, bits in ((1,37897), (2,86129)):
    x,y = trace(221*5**a)
    u,v = trace(221*11)
    x,y = x-u+356*v, y+v
    M = x*x-356*x*y+49284*y*y
    assert M.bit_length() == bits and gcd(pell(15*g*d,M)-1,M) == 1

p = 8566145281
qs = (2,3,5,7,11,29,37)
assert p-1 == 256*81*5*7*11*29*37 and all(map(prime,qs))
assert pow(19,p-1,p) == 1
assert all(gcd(pow(19,(p-1)//q,p)-1,p) == 1 for q in qs)
m = p**3
assert gcd(pell(15*g*d,m)-1,m) == p
assert gcd(pell(275*15*g*d,m)-1,m) == p
t0 = pell(10*E,p)
assert (t0*t0+356*t0+49284) % p == 5397402917

def lift(x, f, df):
    for q in (p,p*p):
        assert f(x) % q == 0
        x += q*(-(f(x)//q)*pow(df(x),-1,p) % p)
    assert f(x) % m == 0
    return x

def Q(x):
    return (((x+356)*x+49286)*x+356)*x+1
def dQ(x):
    return ((4*x+1068)*x+98572)*x+356

t = lift(2397345324-3, lambda x:x*x-10, lambda x:2*x)
u, v = (lift(x,Q,dQ) for x in (4706502153,1680348962))
A = (3+t)**2 % m
orders = (389370240,38937024,611867520)
assert gcd(*orders) == 5562432
for x,n in zip((A,u,v),orders):
    assert (p-1) % n == 0 and pow(x,n,p) == 1
    assert all(pow(x,n//q,p) != 1 for q in qs if n % q == 0)
fold = tuple(n//5562432 for n in orders)
assert fold == (70,7,110)
xs = tuple(pow(x,j,m) for x,j in zip((A,u,v),fold))
ell = tuple((pow(x,p-1,m)-1)//p % p for x in xs)
assert ell == (2912934535,2328361569,8307647590)

def defect(e, units):
    x,y,z = ((pow(w,j,m)+pow(w,-j,m)) % m for w,j in zip(units,e))
    return (x*x+y*y+z*z-x*y*z-4) % m

for e,k,slope,other,quotient in (
    ((60,1,-119),1,2278172154,363464476,1086831063),
    ((-76306,219347,-79179),2,0,8307040003,7282686733),
):
    assert gcd(prod(pow(x,j,m) for x,j in zip(xs,e))-1,m) == p**k
    assert sum(i*j for i,j in zip(e,ell)) % p == slope
    e = tuple(i*j for i,j in zip(e,fold))
    f,b = defect(e,(A,u,v)), defect(e,(A,v,u))
    assert b % p == other
    assert gcd(f*b,m) == p**k and f*b//p**k % p == quotient
print("Scoped h=221 norm gcds, pure-order bounds and signed depth controls passed.")
