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

from math import gcd

def matrix_state(k,q):
    def mt(a,b):
        return tuple(tuple(sum(a[i][j]*b[j][l] for j in range(2))%q
                           for l in range(2)) for i in range(2))
    a,b = ((1,0),(0,1)),((beta[0],250*beta[1]),(beta[1],beta[0]))
    for bit in bin(R+M*k)[2:]:
        a=mt(a,a)
        if bit=="1":
            a=mt(a,b)
    return a[0][0],a[1][0]

k=14809874775616
factors=[]
supports=[79,41,76283*10374487]
for p,d,b,literal,a9,o9,lines in (
    (9887,103,74597415,(17318199,9997214),4421,8923,
     ((28,1891,5795,1873),(91,7961,4092,4799))),
    (352951,181,19840434563,(34216142626,103529136811),66384,80833,
     ((84,17302,37228,280650),))):
    q=p*p
    assert prime(p) and p%4==3 and prime(d)
    assert state(k,q)==matrix_state(k,q)==literal
    y,w=literal
    z=2*y*w%q
    u=z*pow(3,-1,q)%q
    A,B=(1+30*u*u)%q,(1+150*u*u)%q
    assert A==a9*p and B%p==p-4
    assert (9+500*z**4+180*z*z)%q==9*A*B%q==o9*p
    G=power(M,p)
    assert G!=(1,0) and power(M*d,p)==(1,0)
    assert power(M*d,q)==(1,b) and b%p==0 and b>0
    assert [r for r in range(d) if F(r,p)[0]==0]==[row[0] for row in lines]
    assert not any(F(r,p)[1]==0 for r in range(d))
    for r,c,s,j in lines:
        assert F(r,q)[0]==c*p
        assert F(r+d,q)[0]==((c+s)%p)*p
        assert s and (c+s*j)%p==0
    supports.append(d*p)
    factors.append(1-Fraction(len(lines)*p,d*(p+1)))
    print(p, "literal offset 9 residue/p:", o9, "gate:", factors[-1])

assert all(gcd(a,b)==1 for i,a in enumerate(supports) for b in supports[i+1:])
old=Fraction(39,41*80)*(1-Fraction(10374487,76283*(10374487+1)))
res=old*factors[0]*factors[1]
assert res==Fraction(65275612620661538585378889,5629721752267586907689500672)
print("five-gate density",res)
for p,v in ((77171,64494),(128551,75131),(4259,4017)):
    assert prime(p) and p%4==3
    y,w=matrix_state(k,p*p)
    assert (y,w)==state(k,p*p)
    z=2*y*w%(p*p)
    t=(500*z**4+180*z*z)%(p*p)
    assert ((2*t+73) if p==4259 else (t+8))%(p*p)==p*v
print("PASS offset 8 controls and e=73")
