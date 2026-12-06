from fractions import Fraction
from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = 39480499, 2496966
assert beta[0]**2 - 250*beta[1]**2 == 1 and 0 < R < M

def mul(U, V, q):
    y,w = U
    Y,W = V
    return (y*Y+250*w*W)%q, (y*W+w*Y)%q

def power(n, q, b=beta):
    g = (1,0)
    while n:
        if n&1:
            g = mul(g,b,q)
        b = mul(b,b,q)
        n //= 2
    return g

def state(k,q):
    return power(R+M*k,q)

def F(k,q):
    y,w = state(k,q)
    z = 2*y*w%q
    return (3+10*z*z)%q, (3+50*z*z)%q

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def sqroots(x,p):
    x %= p
    r = pow(x,(p+1)//4,p)
    return {r,(-r)%p} if r*r%p==x else set()

def addresses(p,h):
    assert prime(p) and p%4==3 and (h==1 or prime(h))
    G = power(M,p)
    assert power(h,p,G)==(1,0) and (G==(1,0))==(h==1)
    y0,w0 = state(0,p)
    width = isqrt(h-1)+1
    baby = {power(j,p,G):j for j in range(width)}
    giant = power((-width)%h,p,G)
    def address(P):
        V = mul(P,(y0,-w0),p)
        for j in range(width):
            if V in baby:
                return (j*width+baby[V])%h
            V = mul(V,giant,p)
        return None
    out = []
    for c in (10,50):
        z2 = -3*pow(c,-1,p)%p
        cand = set()
        for z in sqroots(z2,p):
            for H in sqroots(1+250*z2,p):
                for y in sqroots((H+1)*pow(2,-1,p),p)-{0}:
                    w = z*pow(2*y,-1,p)%p
                    assert (y*y-250*w*w)%p==1
                    cand.add((y,w))
        hits = {j for P in cand if (j:=address(P)) is not None}
        assert all(F(j,p)[c==50]==0 for j in hits)
        out.append((len(cand),sorted(hits)))
    return out

p,d = 10374487,76283
assert addresses(79,1)==[(4,[0]),(4,[])]
assert addresses(83,41)==[(0,[]),(4,[3,31])]
assert addresses(p,d)==[(0,[]),(8,[47])]
assert power(M,79**2)==(1,79*17)
assert power(M*41,83**2)==(1,0)
a,b = power(M*d,p*p)
assert a==1 and b==77240120237913 and b%p==0 and b!=0

def line(k,h,c,p,e):
    q = p**(e+1)
    a,b = F(k,q)[c], F(k+h,q)[c]
    assert a%p**e==b%p**e==0
    return a//p**e, (b-a)//p**e%p

assert line(0,1,0,79,1)==(63,39)
assert line(47,79,0,79,2)==(24,39)
assert (63+39*47)%79==(24+39*48)%79==0
assert [F(k,83**2)[1] for k in (3,31)]==[83*42,83*75]
assert line(47,d,1,p,1)==(333913,7147182)
assert (333913+7147182*7403077)%p==0

k = 14809874775616
assert k%41==35 and (k-47)%d==0 and (k-47)//d%p==7403077
assert F(47,p*p)[1]==p*333913
assert F(k,79**3)[0]==79**2*68
assert F(k,p**3)[1]==p*p*7974568

q = 4259**2
assert prime(4259) and 4259%4==3
assert power(M,q)==(1,0)
y,w = state(0,q)
z = 2*y*w%q
assert (2*(500*z**4+180*z*z)+73)%q==4259*4017
assert power(R,9)==power(M,9)==(1,0)
assert (1+30*4**2,1+150*4**2)==(9**2+20**2,49**2)
assert 9*(9**2+20**2)*49**2==1323**2+2940**2
assert isqrt(1+250*12**2)**2!=1+250*12**2

density = Fraction(39,41*80)*(1-Fraction(p,d*(p+1)))
L = 41*79**2*d
assert density<Fraction(3,250) and L==19519370323 and d<p*p
assert 205%79==47 and 205%79**2!=3839
assert 205%41 not in (3,31) and 205%d!=47
print("PASS: three-prime phases, even-shell control, e=73")
print(density, L)
