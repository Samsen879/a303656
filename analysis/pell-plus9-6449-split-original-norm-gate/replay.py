from math import gcd, isqrt, lcm

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p, h, l = 79, 330, 6449

N = 2*p**h - 1
assert gcd(2**403+1,N) == l
assert all(l%d for d in range(2,isqrt(l)+1))
assert 1612 == 4*13*31 and pow(p,1612,l) == 1
assert all(pow(p,1612//d,l) != 1 for d in (2,13,31))
assert lcm(1980,1612) == 797940
q = pow(p,h,l)
assert q == 3225 and 2*q%l == 1 and l%4 == 1

def power(e,n):
    def mul(a,b):
        x,y = a
        u,v = b
        return ((x*u+250*y*v)%n,(x*v+y*u)%n)
    a,b = (1,0),(39480499,2496966)
    while e:
        if e&1:
            a = mul(a,b)
        e //= 2
        b = mul(b,b)
    return a

Y,Z = power(2*R,l)
assert (Y,Z) == (1183,3675) and power(2*M,l) == (1,0)
U = Z*pow(3,-1,l)%l
A = (1+30*U*U)%l
a = A*pow(q*q,-1,l)%l
assert (U,A,a,(25*a+1)%l) == (1225,4731,6026,2324)
assert pow((25*a+1)%l,(l-1)//2,l) == l-1
assert pow(l-1,(l-1)//2,l) == 1

# Period, with the convergent numerator and denominator mod 5.
def cf(N):
    a0 = isqrt(N)
    assert a0*a0 < N
    P,Q,b = 0,1,a0
    x,z,y,w = 0,1,1,0
    length = 0
    while True:
        x,z = z,(b*z+x)%5
        y,w = w,(b*w+y)%5
        P = Q*b-P
        Q = (N-P*P)//Q
        b = (a0+P)//Q
        length += 1
        if (P,Q) == (a0,1):
            return length,z,w

assert cf(2*11**2-1) == (17,3,0) and cf(25*241)[0] == 17
assert cf(2*59**2-1)[:2] == (121,0) and cf(25*6961)[0] == 226

n,E = 4259**2,1209556
assert R%E == 40 and M%E == 0 and power(E,n) == (1,0)
Z = power(80,n)[1]
assert (2*(500*Z**4+180*Z**2)+73)%n == 4259*4017
print("PASS: original norm excluded at h=330+797940t; 5-gate controls; e=73")
