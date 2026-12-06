from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, isqrt, lcm, prod

p,q,L = 199,6367,42333984
B = (39480499,12484830)
panel = [
    (11,12,11,(3,9)), (23,24,1,(6,18)), (47,48,38,(7,17,31,41)),
    (p,99,45,(16,41,58,83)), (q,6368,549,(671,2513,3855,5697)),
    (223,224,123,(31,81,143,193)), (331,332,201,(14,152,180,318)),
    (367,368,243,(62,122,246,306)),
]

def A(m):
    return tuple(x*pow(31,-1,m)%m for x in (7969,2520))

def mul(a,b,m):
    x,y = a
    u,v = b
    return (x*u+10*y*v)%m, (x*v+y*u)%m

def power(a,k,m):
    out = (1,0)
    while k:
        if k&1: out = mul(out,a,m)
        a,k = mul(a,a,m),k//2
    return out

def Q(z,m):
    return (100*z*z+36*z+5)%m

assert 7969**2-10*2520**2==31**2 and B[0]**2-10*B[1]**2==1
for s,t,e,roots in panel:
    assert s%4==3 and all(s%i for i in range(2,isqrt(s)+1))
    if s!=11: assert pow(11,(s-1)//2,s)==s-1
    assert power(B,t,s)==(1,0) and A(s)==power(B,e,s)
    assert all(power(B,t//i,s)!=(1,0)
               for i in (2,3,7,11,23,83,199) if t%i==0)
    if s in (223,331,367):
        assert gcd(e,t)==1 and pow(10,(s-1)//2,s)==s-1
    if s==q:
        # The second z-root cannot occur, leaving at most four norm-one pairs.
        assert all(Q(z,q)==0 for z in (523,6353))
        assert pow(25*523,(q-1)//2,q)==q-1
        assert len({i%32 for i in roots})==4
    else:
        assert roots==tuple(i for i in range(t)
            if Q((power(B,i,s)[1]*pow(5,-1,s))**2,s)==0)
    for i in roots:
        x,y = power(B,i,s)
        z = (y*pow(5,-1,s))**2%s
        assert Q(z,s)==0
        if s in (11,23): assert x==0
        else: assert (200*z+36)*2*x*y%s

assert L==lcm(12,24,48,99,32,224,332,368)
private = (33,7,83,23)
assert L==96*prod(private) and all(gcd(a,b)==1 for a,b in combinations(private,2))
assert tuple(t//gcd(96,t) for t in (99,224,332,368))==private
assert gcd(L,47*p*q*223*331*367)==1
assert power(B,48,47**2)==(1,11*47)
assert power(A(p*p),99,p*p)==(1,45*p) and power(B,99,p*p)==(1,16*p)
assert (45*(L//99)%p,16*(L//99)%p,(17-37*549)%p)==(17,37,2)
assert power(B,6368,q*q)==(1,1307*q) and power(B,L*p,q*q)==(1,5203*q)
for s,c in ((223,222),(331,171),(367,107)):
    assert power(B,L,s*s)==(1,c*s)

old4 = old5 = new = F(0)
R = {1,15,17,31}
cross = 0
for j,n in product(range(96),repeat=2):
    eq,e223 = (549*j+n)%32 in R, (123*j+n)%32 in R
    e331,e367 = (j+n)%2==0, (243*j+n)%4==2
    assert not ((eq or e223) and (e331 or e367))
    assert not e367 or e331
    cross += eq and e223
    if (j-n)%6==3 or (j+n)%12==6: continue
    s = F(1,48) if (38*j+n)%48 in panel[2][3] else F(1)
    if n%3: s *= 1-F(2,33)*F(p,p+1)
    old4 += s
    s *= 1-F(q,p*(q+1))*eq
    old5 += s
    new += s*(1-F(223,7*224)*e223)*(1-F(2*331,83*332)*e331)*(1-F(367,23*368)*e367)

assert cross*32==96**2
D4,D5,D8 = (1-s/96**2 for s in (old4,old5,new))
assert (D4,D5,D8) == (
    F(8030773,22809600), F(185219030023,525546455040),
    F(11377435322322697696459,30030946904083739443200))

def valuations(n):  # j = 0
    out = []
    for s,*_ in panel:
        m = s**3
        z = (power(B,n,m)[1]*pow(5,-1,m))**2%m
        out.append(next((k for k in range(3) if Q(z,m)%s**(k+1)),3))
    return tuple(out)

for n1,n2,v1,v2 in [
    (179304202582354111,178429549579408543,(0,0,2,0,0,1,0,0),(0,0,2,0,0,2,0,0)),
    (516873527414064350,514780922050716158,(0,0,0,0,0,0,1,2),(0,0,0,0,0,0,2,2)),
    (59873925686494526,58338696837935582,(0,0,0,0,0,0,2,1),(0,0,0,0,0,0,2,2)),
]:
    assert (n1-n2)%L==0 and (valuations(n1),valuations(n2))==(v1,v2)

print(D4,D5,D8,D8-D5)

# Exhaust the entire 6367 root orbit independently of the z shortcut.
s,t,e,roots=panel[4]
assert roots==tuple(i for i in range(t) if Q((power(B,i,s)[1]*pow(5,-1,s))**2,s)==0)
print('All eight prime root orbits verified.')
