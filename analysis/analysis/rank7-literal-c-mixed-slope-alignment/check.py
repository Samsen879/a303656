from math import gcd, isqrt, prod

C, z = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert z == 0 and C.bit_length() == 832
T = 39929*C
s = isqrt(T)
assert s*s < T
r, z = divmod(25000**2*(3**113-7986363)+8*5**70+1, 9)
ps = (3, 37, 41, 1627, 67362697,
      114399845016951322909879911366867541743002035181)
rs = (1, 22, 14, 554, 57403127,
      62116241460059386400502626236697586857177715760)
assert z == 0 and r == prod(ps) and gcd(r, C) == 1

O, dets = [(1, 0)], [1]
for p, z in zip(ps, rs):
    assert 0 < z < p and (z*z-T) % p == 0
    O += [(D*p, R+D*((a-R)*pow(D, -1, p) % p))
          for D, R in O for a in (z, -z)]
    dets += [k*p for k in dets]
assert len(set(O)) == 729 and len(set(dets)) == 64

ids = [(644,20267),(651,20034),(659,18633),(660,1527),(663,13336),
       (667,5907),(676,20173),(683,20128),(684,3847),(685,8449),
       (691,18611),(692,1603),(695,564),(695,13318),(701,9595),
       (702,16780),(704,22784),(708,20009),(715,19836),(723,18843),
       (724,1615),(726,3919),(727,13476),(727,19215)]

def anchor(j, i):
    D, R = O[j]
    u, v, h0, h1, b0, b1 = -R, D, 0, 1, 1, 0
    for _ in range(i+1):
        w = (s+u)//v
        h, b = w*h1+h0, w*b1+b0
        u = w*v-u
        v, rem = divmod(T-u*u, v)
        assert rem == 0 and v > 0
        h0, h1, b0, b1 = h1, h, b1, b
    a = D*h+R*b
    m = (-1)**(i+1)*D*v
    assert a*a-T*b*b == m
    g = gcd(a, b)
    return a//g, b//g, m//(g*g)


from fractions import Fraction
from math import gcd, isqrt, lcm, prod

B = (anchor(644, 20267), anchor(695, 564))
m = [v[2] for v in B]
M = list(map(abs, m))
assert m[0] > 0 > m[1] and T == 39929*C
rho = [-a*pow(b, -1, abs(n)) % abs(n) for a,b,n in B]
p, q = 2, 3
g = gcd(q*M[0], p*M[1])
scales = [g//gcd(g, p*q*(rho[0]-e*rho[1])) for e in (1,-1)]
assert scales == [6886756270175452687851860784374059145386979515861019,
                  41428058655]

e, w = -1, scales[1]
b = (p*w, q*w)
c = [b[i]*rho[i] for i in range(2)]
d = [c[i]+M[i] for i in range(2)]
delta = q*c[0]-e*p*c[1]
assert delta % g == 0
a0, a1 = q*M[0]//g, p*M[1]//g
v0 = M[0]*((delta//g)*pow(a0,-1,a1) % a1)
v1 = (q*v0-delta)//(e*p)
v = (v0,v1)
h = lcm(M[0]//gcd(M[0],p), M[1]//gcd(M[1],q))
u = (p*h,e*q*h)

assert q*v0-e*p*v1 == delta
assert all(u[i] % M[i] == v[i] % M[i] == 0 for i in range(2))
assert Fraction(c[0]-v[0],u[0]) == Fraction(c[1]-v[1],u[1])
assert abs(Fraction(b[0],u[0])) == abs(Fraction(b[1],u[1]))
assert Fraction(d[0]-v[0],u[0]) != Fraction(d[1]-v[1],u[1])

def factors(z):
    t = [u[i]*z+v[i] for i in range(2)]
    f, rem = divmod(t[0]-c[0],p)
    assert rem == 0 and t[1]-c[1] == e*q*f
    return [f*f-T*w*w] + [(t[i]-d[i])**2-T*b[i]**2 for i in range(2)]

S,G0,G1 = factors(0)
for i,(a,b0,n) in enumerate(B):
    X = (v[i]-c[i])*(v[i]-d[i])-T*b[i]**2
    Y = b[i]*(d[i]-c[i])
    x,j = divmod(a*X+T*b0*Y,n)
    y,k = divmod(b0*X+a*Y,n)
    assert j == k == 0 and a*y-b0*x == Y
    assert n*(x*x-T*y*y) == (p,q)[i]**2*S*(G0,G1)[i]
assert all(gcd(C,x) == 1 for x in m+[S,G0,G1])

def private(ns,i):
    a = abs(ns[i])
    g = gcd(a,prod(abs(x)%a for j,x in enumerate(ns) if j != i)%a)
    return a//gcd(a,pow(g,a.bit_length(),a))

for ns,ii in ((m,range(2)),(m+[S,G0,G1],range(2,5))):
    assert all(isqrt(x)**2 != x for x in (private(ns,i) for i in ii))

ell = 331
assert all(ell%d for d in range(2,isqrt(ell)+1))
def chi(x):
    return pow(x,(ell-1)//2,ell)
assert all(chi(x) == 1 for x in m)
good = [z for z in range(ell)
        if set(map(chi,factors(z))) in ({1},{ell-1})]
assert len(good) == 98 and 0 in good

assert (16*(-8)*(-7))*(81*(-8)*28) == -4032**2
assert 4032**2-8*2016**2 == -4032**2
