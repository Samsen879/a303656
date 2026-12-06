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


from math import gcd
p,q=73**2,1319**2
M0=p*q
x=power(E,M0)
y=(x[0],-x[1]%M0)
def crt(a,b):
    return (a+p*((b-a)*pow(p,-1,q)%q))%M0
z=tuple(crt(a,b) for a,b in zip(x,y))
assert (x,y,z)==((4623213474,8266544760),(4623213474,1004641609),(4623213474,6152594408))
def pol(x,cs):
    z,w=0,0
    for c in cs:
        z,w=(x[0]*z+10*x[1]*w+c)%M0,(x[1]*z+x[0]*w)%M0
    return z,w
for a in (x,y,z):
    assert pol(a,(1,356,3286,356,1))==(0,0)
    u,v=pol(a,(4,1068,6572,356))
    assert gcd(u*u-10*v*v,M0)==1
def cmp(a,b):
    return gcd(M0,a[0]-b[0],a[1]-b[1])
assert (cmp(x,x),cmp(x,y),cmp(x,z),cmp(y,z))==(M0,1,p,q)
assert 4000*2576==80**2*1610
w=4259**2
assert (2*N(w)+69)%w==4017*4259
print("Uniform versus prime-dependent quartic roots checked on the actual removed blocks")
