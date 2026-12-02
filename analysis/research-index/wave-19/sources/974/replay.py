from math import isqrt

def witness(a,b,d):
    C = a*a-31*b*b
    if b*d*d % 2:
        return None
    B = b*d*d//2
    for W0 in range(isqrt(C*d**4//124)+1):
        r = C*d**4-124*W0*W0
        X0 = isqrt(r)
        if X0*X0 != r:
            continue
        for X in (X0,-X0):
            E, rem = divmod(a*d*d-X,62)
            if rem or E < 0 or 31*E > a*d*d:
                continue
            if E == 0:
                if B or W0:
                    continue
                for x in range(isqrt(a*d*d)+1):
                    z = isqrt(a*d*d-x*x)
                    if x*x+z*z == a*d*d:
                        return x,0,z,0
                continue
            for y in range(isqrt(E)+1):
                w = isqrt(E-y*y)
                if y*y+w*w != E:
                    continue
                for W in (W0,-W0):
                    x,r1 = divmod(B*y+W*w,E)
                    z,r2 = divmod(B*w-W*y,E)
                    if not r1 and not r2:
                        return x,y,z,w
    return None

a,b = 3747,154
C = a*a-31*b*b
assert [witness(a,b,d) for d in (1,2,3,4)] == [
    None,None,None,(-181,1,157,9)
]
x,y,z,w = witness(a,b,4)
assert x*x+z*z+31*(y*y+w*w) == 16*a
assert 2*(x*y+z*w) == 16*b
assert x*x-z*z-31*(y*y-w*w) == 16*662
assert 2*(x*z-31*y*w) == -16*3587
assert 662**2+3587**2 == C
assert 106563**2+45631**2 == 1010*C == 500*72**4+180*72**2+10
assert 39**2-31*7**2 == 2 and 11**2-31*2**2 == -3
assert 6**2-31 == 5
assert 1520**2-31*273**2 == 1
assert all(isqrt(1+31*j*j)**2 != 1+31*j*j for j in range(1,273))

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

def t(z):
    return 500*z**4+180*z*z

def inert(p):
    return p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))

def vp(n,p):
    j = 0
    while n%p == 0:
        n //= p
        j += 1
    return j

assert pell(2*R,101) == (26,72) and pell(2*M,101) == one
assert pell(2*R,31) == pell(2*M,31) == one
p = 302851
assert inert(p)
q = p*p
z = pell(2*R,q)[1]
assert (50*z**4+18*z*z+1)*pow(101,-1,q)%q == 231654*p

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

print("least denominator 4; frozen k=0 rejected; all 47 gates verified")
