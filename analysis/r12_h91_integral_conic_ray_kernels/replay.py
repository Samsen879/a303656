from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def power(n,q):
    def mul(U,V):
        y,w = U
        Y,W = V
        return (y*Y+250*w*W)%q,(y*W+w*Y)%q
    a,b = (1,0),(39480499,2496966)
    while n:
        if n&1:
            a = mul(a,b)
        b = mul(b,b)
        n //= 2
    return a

assert power(R,15540)==(1,9324) and power(M,15540)==(1,0)
assert 15540==4*3*5*7*37 and 9324%(4*3*7*37)==0

def reduced(delta):
    out = []
    for a in range(1,isqrt(abs(delta)//3)+1):
        for b in range(-a,a+1):
            c,r = divmod(b*b-delta,4*a)
            if r==0 and a<=c and gcd(gcd(a,b),c)==1:
                if b>=0 or (abs(b)!=a and a!=c):
                    out.append((a,b,c))
    return out

assert reduced(-555)==[(1,1,139),(3,3,47),(5,5,29),(13,11,13)]
assert reduced(-84)==[(1,0,21),(2,2,11),(3,0,7),(5,4,5)]
for D,delta,gens,ray,kernel in (
    (555,-555,(13,29,43),4*12*2*4*36//4,12),
    (21,-84,(5,11),4*2*2*6//2,4)):
    m = 4*D
    group = {1}
    for p in gens:
        assert all(p%i for i in range(2,isqrt(p)+1))
        assert pow(delta%p,(p-1)//2,p)==1
        cyc,a = {1},p%m
        while a not in cyc:
            cyc.add(a)
            a = a*p%m
        group = {a*b%m for a in group for b in cyc}
    assert len(group)==sum(gcd(x,m)==1 for x in range(m))//2
    assert ray==kernel*len(group)

assert 715**2-84*78**2==169 and 715%42==1
assert all(x%42!=1 for x in (13,-13))
assert isqrt(169-84)**2!=169-84 and 169<4*84
assert 43**2-84==1765==(-41)**2+84==1+42**2
assert (43-(-41))//42==2

q = 7**5
y,w = power(R,q)
u = 2*y*w*pow(3,-1,q)%q
H = (y*y+250*w*w)%q
assert (u,H)==(7252,12006) and u%49==0 and u%343!=0
x,z = 2402,12006
assert x%7==z%7==H%7
assert (x*x-1-30*u*u)%q==(z*z-1-150*u*u)%q==0
assert (z*z-x*x)%q==7**4

q = 4259**2
assert power(M,q)==(1,0)
y,w = power(R,q)
z = 2*y*w%q
assert (2*(500*z**4+180*z*z)+73)%q==4259*4017
print("PASS: 12/4 states, ray controls, sharp local alignment, e=73")
