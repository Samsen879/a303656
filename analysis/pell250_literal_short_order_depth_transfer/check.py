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
def eliminant(a,b,q):
    u=2*power(a,q)[0]%q
    x,y,z,w=2,0,0,1
    for _ in range(1,b):
        x,y,z,w=z,w,(-3284*w-x)%q,(z-356*w-y)%q
    return ((u-z)**2+356*(u-z)*w+3284*w*w)%q
def vp(n,p):
    n=abs(n)
    assert n
    j=0
    while n%p==0: n//=p; j+=1
    return j
for a,b,minus,plus in ((20,9,20*73**2,100),(28578,17107,2*1319**2,2),(230,1521,10*4909,250)):
    for sign,want in ((-1,minus),(1,plus)):
        q=b*E+sign*a
        assert gcd(eliminant(a,b,q),q)==want
for p,d,a,b,H,v,raw in ((73,74,20,9,3,2,2),(1319,659,28578,17107,3,2,2),(4909,4910,230,1521,2,1,1),(1319,659,6,13,1,1,2)):
    z=next(e for e in (b*E-a,b*E+a) if e%d==0)
    assert power(d,p)==(1,0) and power(d,p*p)!=(1,0)
    assert 1+vp(z//d,p)==H
    assert vp(eliminant(a,b,p**(v+1)),p)==v
    assert vp(N(p**(raw+1)),p)==raw
    # Derivative of the Lucas comparison is a unit on the matched branch.
    u=2*power(a,p)[0]%p
    assert u not in (2,p-2)
    x,y,z,w=2,0,0,1
    for _ in range(1,b):
        x,y,z,w=z,w,(-3284*w-x)%p,(z-356*w-y)%p
    assert w and p not in (2,5,7,23,71) and b%p
    print(p,a,b,H,v,raw)
q=4259**2
assert power(10*M,5*q)==(1,0)
assert (2*N(q)+69)%q==4017*4259
print("Six gcds, four transfer depths, and e=73 verified")
