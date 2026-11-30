from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p, l, tau = 79, 14867, 7433
q, b, s = p**5, 2, 31
D = q*q-b*q+s*s
k1 = 11271240340817933216872791459128
k2 = 7902137570258625093574935391708

def power(e, n):
    def mul(x, y):
        return ((x[0]*y[0]+250*x[1]*y[1]) % n,
                (x[0]*y[1]+x[1]*y[0]) % n)
    a, g = (1, 0), (39480499, 2496966)
    while e:
        if e & 1:
            a = mul(a, g)
        g = mul(g, g)
        e //= 2
    return a

def B(k, n):
    z = power(2*(R+M*k), n)[1]
    return (1+150*(z*pow(3,-1,n))**2) % n

for prime in (l, tau):
    assert all(prime % d for d in range(2, isqrt(prime)+1))
assert tau == (l-1)//2
assert power(2*M,l) != (1,0) and power(2*M*tau,l) == (1,0)
assert pow(p,tau,l) == 1 and p % l != 1
assert B(1917,l) == 0 and pow(2,tau,l) == l-1
assert D % (l*l) == l*11399
roots = {q % l, pow(p,4359,l)}
assert roots == {3675,11194}
assert all((a*a-b*a+s*s)%l == 0 for a in roots)
assert 4*(D//l)**2*pow(b*b*q*q,-1,l) % l == 1075

for k, unit in ((k1,1076),(k2,1077)):
    assert k % tau == 1917 and B(k,l**3) == l*l*unit
    n = p**11
    z = power(2*(R+M*k),n)[1]
    assert (1+30*(z*pow(3,-1,n))**2) % n == 54*p**10

for mu, (u,v), wanted in ((1,(3,-1),(-65,-30,28,-61)),
                          (2,(1,-2),(-64,-27,31,-62))):
    a,c,d,e = -mu*u*u,-mu*u*v-5*s,-mu*u*v+5*s,-mu*v*v
    raw = (a-2*d,c-2*e,2*a+d,2*c+e)
    assert all(x%5 == 0 for x in raw)
    assert tuple(x//5 for x in raw) == wanted
    assert mu*(u*u+v*v) == 5*b
    assert sum(x*x for x in wanted) == 9630
    assert pow(mu*q,tau,l) == (1 if mu == 1 else l-1)

# Non-singular system for k1,C1 in the basis v,Jv,
# with the second coordinate divided by l.
x,y,N = 8726,1650,10
W, D0 = (q*q+s*s)%l, D//l%l
assert N*W*x*x % l == 390 == 4*pow(5*q*q,-1,l)%l
assert 5*N*((D0*x-b*s*y)**2+W*W*y*y)%l == 1076
assert 2*x*(2*(b*b*s*s+W*W)*y-2*D0*x*b*s)%l == 8354

# Original e=73, on the entire frozen class.
n,E = 4259**2,1209556
assert R%E == 40 and M%E == 0 and power(E,n) == (1,0)
Z = power(80,n)[1]
assert (2*(500*Z**4+180*Z*Z)+73)%n == 4259*4017
print("PASS: exact 79 depths, two obstructions, local lift, e=73")
