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

T = 10**112
assert 4225 * 4224**30 > T
assert 36 * 4096 * 850**2 * 84**2 < 10**15
assert 4000 * 2576 == 10304000

def allowed_extra_depth(d, p):
    assert d <= T
    k = 0
    while d*p <= T:
        d *= p
        k += 1
    return k

assert allowed_extra_depth(4225, 4224) == 29
assert allowed_extra_depth(659, 1319) == 34   # removed literal control
assert allowed_extra_depth(4910, 4909) == 29  # removed literal control

assert E+1<10**169
q=4259**2
assert power(10*M,5*q)==(1,0)
assert (2*N(q)+69)%q==4017*4259
print("Literal integer precision limit and e=73 control verified")
