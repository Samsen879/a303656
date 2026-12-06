from fractions import Fraction as F
from functools import lru_cache
from math import factorial, isqrt

G, R, K, T = 10**24, 10**30, 180, 10**18
M = F(693148, 10**6) * 2**64
c = F(99, 50) * M
A = 1 / (1 - F(291803558458345998, 10**24))
beta = A * F(271772074279126736580 - 759407019371064967, 10**24)
k = F(8, 225)

def floor(x):
    return x.numerator // x.denominator

def down(x):
    return F(floor(G*x), G)

def sqrt(x, upper=False):
    return F(isqrt(floor(R**2*x)) + int(upper), R)

def core(t):
    z = (t-1)/(t+1)
    a = 2*sum((z**(2*j+1)/(2*j+1) for j in range(48)), F())
    return a, a + 2*z**97/(97*(1-z*z))

l2, u2 = core(F(2))

@lru_cache(None)
def logs(x):
    x = F(x)
    j = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2)**j:
        j -= 1
    a, b = core(x/F(2)**j)
    return (down(a+j*(l2 if j >= 0 else u2)),
            -down(-b-j*(u2 if j >= 0 else l2)))

def root9(n):
    x = 1 << ((n.bit_length()+8)//9)
    while True:
        y = (8*x+n//x**8)//9
        if y >= x:
            assert x**9 <= n < (x+1)**9
            return x
        x = y

def loglo(x):
    j = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2)**j:
        j -= 1
    z = (x-F(2)**j)/(x+F(2)**j)
    return F(693147,10**6)*j + 2*z + F(2,3)*z**3

assert logs(M/F(9999,10000))[1] < 44 < logs(c)[0]
mass = 0
for j in range(-14, 12):
    h = F(2)**j/32
    for i in range(1, 33):
        t = F(2)**j+i*h
        m = M*(1+t)/F(3339,10000)
        z = F(12,5)**9/(m**3*max(m**3,(M*t/F(391,100))**4))
        x = F(root9(floor(R**9*z)), R)
        assert 0 < x < F(1,35801)
        mass += floor(R*x*(F(297,250)*loglo(1/x)+F(86,125))*h/(1+t))
V0 = F(137,20)*F(301,500)/(k*A)**2
raw = V0*F(10001,10000)*F(15,37)*F(mass,R)

def add(out, row, shift, v):
    for j, y in enumerate(row):
        out[min(K,j+shift)] += floor(y*v)

lim = 2**20
ok = bytearray(b'\1')*(lim+1)
for p in range(2,isqrt(lim)+1):
    if ok[p]:
        ok[p*p::p] = bytes((lim-p*p)//p+1)
row = [G]+[0]*K
for p in range(7,lim+1,4):
    if ok[p]:
        add(row,row[:],(((p-1)//2)**2-1).bit_length(),F(1,p))

cs2 = F(301,500)*40
D = cs2/k**2/A**3*(F(7,20)*(A-1)+F(31,100)*beta)

def tail(x):
    return min(D,F(31,100)*F(217,100)*cs2/k**2/sqrt(x*logs(x)[1],True))

x, rows, caps = lim, [row[:]], [D]
for j in range(41,101):
    y = isqrt(2**j)
    l,u = logs(x)
    a,b = logs(y)
    e = F(1,840) if x >= 8*10**9 else F(3,125)
    P = down(logs(a/u)[0]/2+e*(F(3,2)/u**2+F(1,2)/b**2+1/u-1/a))
    assert P > 0
    z = [0]*(K+1)
    for r in range(1,9):
        add(z,row,r*(j-2),P**r/factorial(r))
    rows.append(z)
    caps.append(tail(x))
    row = [v+w for v,w in zip(row,z)]
    x = y
caps += [tail(x),F()]

L3,L5 = F(9,10)*c,F(3,5)*c
def env(t):
    return max(min(t/4,F(171573,10**6)),1-1/t)

h = [sqrt(F(2**j)) for j in range(K)]
a = [env(2*z/(L3-3)) for z in h]+[F(1)]
b = [sum(env(2*3**max(e-1,0)*z/L5)/3**e for e in range(4)) for z in h]
b += [sum(F(1,3**e) for e in range(4))]
def dot(x,y):
    return sum(u*v for u,v in zip(x,y))

ds = [F(3,2)*(F(100,27)*dot(row,a)/(G*L3)+F(40,9)*sum(row)/(G*L3**2)
              +F(5,2)*dot(row,b)/(G*L5)) for row in rows]
ds.append(F(25,6)*sqrt(F(761,100)*40)/c)
energy = [F()]*len(ds)
signed = F()
for a,b in [(0,8)]+[(i,i+1) for i in range(8,len(ds))]:
    m,d = caps[a]-caps[b],sum(ds[a:b])
    for i in range(a,b):
        energy[i] = m*ds[i]/d
    signed += 2*sqrt(m*d)
assert all(0 <= energy[i] and sum(energy[i:]) <= caps[i]
           for i in range(len(ds)))

E = F(50,9)*(F(5,37)*F(891,500)*88-F(2,15)*F(89,50)*44)/c
ve = 40*V0*E
cross = 2*sqrt(raw*ve)
rough = 40*V0*26*89/c
payment = raw+signed+ve+cross+rough
assert [floor(T*x) for x in (raw,signed,ve,cross,rough,payment)] == [
    467043004,395915238,307754,23977854,11925712,899169564]
rest = F(755123149,T)-signed-rough
assert 0 < sqrt(ve) < sqrt(rest)
assert -floor(-T*(sqrt(rest,True)-sqrt(ve))**2) == 326913637
print('PASS restricted payment >899169564 ticks; actual s=65 statement remains unresolved')
