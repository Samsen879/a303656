from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K = 19059321475261936011424447850491342103772576551277721903480072872874955270941495614096873862985384048324350762802
T = 6192353070793181189928967510086883671371208793715523321497666744059419239241382467842698496838640840677702335167894143287983

def power(n, q):
    def mul(a, b):
        x,y = a
        z,w = b
        return (x*z+250*y*w)%q, (x*w+y*z)%q
    a,b = (1,0), (39480499,2496966)
    while n:
        if n & 1:
            a = mul(a,b)
        b = mul(b,b)
        n //= 2
    return a

def gaussian_gcd(a, b):
    while b != (0,0):
        x,y = a
        u,v = b
        n = u*u+v*v
        c = (2*(x*u+y*v)+n)//(2*n)
        d = (2*(y*u-x*v)+n)//(2*n)
        a,b = b,(x-c*u+d*v,y-c*v-d*u)
    return a

for p,z in [(3,0),(5,3),(11,0)]:
    assert power(2*M,p) == (1,0) and power(2*R,p)[1] == z

W = 100*4**4+36*4**2+5
g,N,r = 3,2909,878
assert W == g*g*N and (r*r+1)%N == 0 and W%9 == 0
x,y = gaussian_gcd((N,0),(r,1))
assert x*x+y*y == N
x,y = g*(2*x-y),g*(x+2*y)
assert x*x+y*y == 5*W == 130905

p = 3547
assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
z = power(2*(R+M*(K+88*T)),p*p)[1]
residue = (100*z**4+36*z*z+5)%(p*p)
assert residue == 8530535 and residue%p == 0
assert (50*z*z+9+2*536)%p == 0 and (536**2+11)%p == 0
assert 43**2+1100 == 3*983
assert 983%4 == 3 and all(983%d for d in range(2,isqrt(983)+1))

q = 4259**2
assert power(M,q) == (1,0)
z = power(2*R,q)[1]
assert (2*(500*z**4+180*z*z)+73)%q == 4259*4017
print("positive pair", (x,y), "native W residue mod 3547^2", residue)
