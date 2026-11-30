R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K = 113851744398377576010476825857319432944468631939054
E = 20*(R+M*K)
D = 2*(73*1319)**2*5046634250198207101
s = 10**56
assert E > 110 and 2000*D < 2**110
assert s*(s+1)*(18*s+4) < 19*s**3 < 9*E
assert (s+1)**2 > 10**112

def power(n,q):
    def mul(a,b):
        x,y = a
        u,v = b
        return (x*u+10*y*v)%q, (x*v+y*u)%q
    a,g = (1,0),(19,6)
    while n:
        if n & 1:
            a = mul(a,g)
        g = mul(g,g)
        n //= 2
    return a

def N(q):
    _,w = power(E//2,5*q)
    assert w % 5 == 0
    z = w//5
    return (500*z**4+180*z*z+2) % q

assert power(5,10**9) == (39480499,12484830)
p = 1319
assert power(659,p) == (1,0) and power(1,p) != (1,0)
assert power(659,p*p) == (1,382*p)
assert power(659*p,p*p) == (1,0)
assert 13*E % 659 == 6 and N(p**3) == 761*p*p

u,v = 2,38
for _ in range(5):
    u,v = v,38*v-u
prev,cur = (2,0),(0,1)
for _ in range(12):
    x,y = prev
    z,w = cur
    prev,cur = cur,(-3284*w-x,z-356*w-y)
z,w = cur
assert ((v-z)**2+356*(v-z)*w+3284*w*w) % (p*p) == 1121*p

q = 4259**2
assert power(10*M,5*q) == (1,0)
assert (2*N(q)+69) % q == 4017*4259
print("literal order bound, exact 1319 depth contrast, and e=73 verified")
