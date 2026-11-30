from math import gcd, isqrt

def binary(C):
    out = []
    for j, step, start in ((0,4,2),(3,2,1)):
        N = C << j
        for Y in range(start,isqrt(N//31)+1,step):
            X = isqrt(N-31*Y*Y)
            if X*X+31*Y*Y == N:
                out.append((j,X,Y))
                break
    return out

def ggcd(a,b):
    while b != (0,0):
        x,y = a
        u,v = b
        n = u*u+v*v
        q = (2*(x*u+y*v)+n)//(2*n)
        s = (2*(y*u-x*v)+n)//(2*n)
        a,b = b,(x-q*u+s*v,y-q*v-s*u)
    return a

def recover(C,H,j,X,Y):
    assert X*X+31*Y*Y == C<<j
    g = gcd(X,Y)
    while g % 2 == 0:
        g //= 2
    C0,X,Y = C//(g*g),X//g,Y//g
    if C0 == 1:
        return 0,(g,0)
    r = X*pow(H*Y,-1,C0)%C0
    assert r*r%C0 == C0-1
    a,b = ggcd((C0,0),(r,1))
    assert a*a+b*b == C0
    return r,(g*a,g*b)

def D(z):
    return 50*z**4+18*z*z+1

def t(z):
    return 10*D(z)-10

z = 72
C,H = D(z)//101,9+50*z*z
assert H % 5050 == 1659 and D(z) == 101*C
assert binary(C) == [(3,6977,1365)]
assert recover(C,H,3,6977,1365) == (7973747,(-3202,1747))
assert 76571**2+87033**2 == t(z)+10 == 1010*C
print("positive: nonprincipal branch, coordinates 76571 87033")

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
one = (1,0)

def pell(n,q):
    def mul(a,b):
        x,y = a
        z,w = b
        return ((x*z+250*y*w)%q,(x*w+y*z)%q)
    a,b = one,(39480499,2496966)
    while n:
        if n & 1:
            a = mul(a,b)
        b = mul(b,b)
        n //= 2
    return a

def inert(p):
    return p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))

def vp(n,p):
    j = 0
    while n%p == 0:
        n //= p
        j += 1
    return j

assert pell(2*R,101)==(26,72) and pell(2*M,101)==one
assert pell(2*R,31)==pell(2*M,31)==one
assert 39480499+15*2496966 > 2**26
m = R+6721*M
z = pell(2*m,5050*101)[1]
assert (9+50*z*z)%5050 == 1659 and D(z)%101**2 == 505

p = 302851
assert inert(p) and pow(-31,(p-1)//2,p)==p-1
q = p*p
assert D(pell(2*R,q)[1])*pow(101,-1,q)%q == 231654*p
print("negative: frozen k=0 quotient, v_302851=1")

rows = (
 (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
 (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
 (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
 (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587),
)
forms = {(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,e) for e in range(-31,90,4)}
assigned = {(c,e) for c,e,p in rows}
assert len(forms)==47 and len(assigned)==24 and assigned<=forms
for c,e,p in rows:
    q = p*p
    assert inert(p) and pell(M,q)==one
    r = (c*t(pell(2*R,q)[1])+e)%q
    assert r and r%p==0
    if (c,e)==(2,73):
        assert r==4017*4259

fixed = (3,7,11,19,23,31)
for p in fixed:
    assert inert(p) and pell(R,p*p)==pell(M,p*p)==one
assert pell(2*R,4)==pell(2*M,4)==one
assert 500*4**4%64==180*4**2%64==0
assert pell(2*R,81)==(1,54) and pell(2*M,81)==one
assert (2*t(54)-27)%81==54 and vp(-27,3)==3
for c,e in forms-assigned-{(2,-27)}:
    j = vp(e,2)
    assert (j<=4 and e//2**j%4==3) or any(vp(e,p)==1 for p in fixed)
print("all 47 frozen negative gates verified")
