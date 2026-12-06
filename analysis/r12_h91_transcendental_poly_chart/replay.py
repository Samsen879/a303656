from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p,d = 10374487,76283

def power(n,q):
    def mul(a,b):
        y,w = a
        Y,W = b
        return (y*Y+250*w*W)%q,(y*W+w*Y)%q
    u,b = (1,0),(39480499,2496966)
    while n:
        if n&1:
            u = mul(u,b)
        b = mul(b,b)
        n //= 2
    return u

def F(c,k,q):
    y,w = power(R+M*k,q)
    Z = 2*y*w%q
    return (3+c*Z*Z)%q

def nonsquare(x,q):
    return pow(x%q,(q-1)//2,q)==q-1

for q in (79,41,83,p,d,4259):
    assert all(q%i for i in range(2,isqrt(q)+1))
assert (2-3000//10)**2-4==20**2*222
assert (2-3000//50)**2-4==4**2*210
assert power(M,79**2)==(1,79*17)
assert F(10,47,79**3)==24*79**2
assert F(10,126,79**3)==63*79**2
assert (24+39*48)%79==0
assert F(10,3839,79**4)==61*79**3
assert power(M*41,83**2)==(1,0)
assert [F(50,k,83**2) for k in (3,31)]==[83*42,83*75]
assert power(M*d,p*p)==(1,77240120237913)
assert F(50,47,p*p)==333913*p
assert (F(50,47+d,p*p)//p-333913)%p==7147182
assert (333913+7147182*7403077)%p==0

for q,x in ((79,35),(41,79*(3-1074)),(41,79*(31-1074)),(d,79*(47-1074))):
    assert nonsquare(x,q)
bad = 1074+237*14**2
assert bad==47526 and F(10,bad,79**4)==18*79**3

K,S = 14809874775616,79*41*d*p
assert K%41==35 and (K-47)%79==0 and (K-47)//79%79==70
assert nonsquare((48-70)*(S//79),79)
assert (K-47)%d==0 and (K-47)//d%p==7403077
assert F(50,K,p**3)==p*p*7974568
v = 7147182*(S//(d*p))%p
assert v==4242001 and nonsquare(-7974568*v,p)
assert F(50,K+S,p**3)//(p*p)==(7974568+v)%p

q = 4259**2
assert power(M,q)==(1,0)
y,w = power(R,q)
Z = 2*y*w%q
assert (2*(500*Z**4+180*Z*Z)+73)%q==4259*4017
print("PASS: quadratic chart controls and frozen e=73 guard")
