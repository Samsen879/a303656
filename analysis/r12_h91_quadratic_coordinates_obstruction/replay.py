from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p,d,q = 10374487,76283,79

def power(n,m):
    def mul(a,b):
        y,w = a
        Y,W = b
        return (y*Y+250*w*W)%m,(y*W+w*Y)%m
    u,b = (1,0),(39480499,2496966)
    while n:
        if n&1:
            u = mul(u,b)
        b = mul(b,b)
        n //= 2
    return u

def F(c,k,m):
    y,w = power(R+M*k,m)
    z = 2*y*w%m
    return (3+c*z*z)%m

for r in (79,41,83,p,d,4259):
    assert all(r%i for i in range(2,isqrt(r)+1))
assert power(M,q*q)==(1,17*q)
assert (F(10,1,q*q)-F(10,0,q*q))//q%q==39
assert power(M*41,83**2)==(1,0)
assert [F(50,k,83**2) for k in (3,31)]==[83*42,83*75]
assert power(M*d,p*p)==(1,77240120237913)
assert F(50,47,p*p)==333913*p

a,c = q*41*d,765241
assert c%41==17 and c%d==2411
assert F(10,272202,q**4)==0 and F(10,c,q**5)==52*q**4
u = -52*pow(39,-1,q)%q
assert u==25
Dminus = u*pow(a//q,-1,q)%q
Dplus = u*pow(3*a//q,-1,q)%q
assert (Dminus,Dplus)==(19,59)
assert pow(Dminus,39,q)==1 and pow(Dplus,39,q)==q-1
assert F(10,c+a*1264**2,q**6)==36*q**5

def squarefree(n):
    for j in range(2,isqrt(n)+1):
        while n%(j*j)==0:
            n//=j*j
    return n

for mu,D,a,b in ((300,222,75,74),(60,210,15,14)):
    assert a-b==1 and 2*(a+b)==mu-2
    assert 16*a*b==(mu-2)**2-4
    assert squarefree(a) not in {1,10,D,squarefree(10*D)}

m = 4259**2
assert power(M,m)==(1,0)
y,w = power(R,m)
z = 2*y*w%m
assert (2*(500*z**4+180*z*z)+73)%m==4259*4017
print("PASS: nested quadratic controls, norm-field data, e=73")
