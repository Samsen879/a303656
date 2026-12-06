from itertools import product
from verify_nine import power,R,M

def H(s,a):
    n,d=4*s*(1+250*s*s),1-250*s*s
    return a*n*n+3*d**4

def F(s,m):
    return H(s,10)*H(s,50)*pow(1-250*s*s,-8,m)%m

roots=[s for s in range(11) if not H(s,10)%11]
assert roots == [1,3,4,5,6,7,8,10]
assert all((1-250*s*s)*H(s,50)%11 for s in roots)
assert all((H(s+11,10)-H(s,10))//11%11 for s in roots)
sq={s*s%11 for s in range(1,11)}
forms=[(a,b,c) for a,b,c in product(range(11),repeat=3)
       if (a,b,c)!=(0,0,0) and
       all((a*s*s+b*s+c)%11 not in sq for s in roots)]
assert len(forms)==60
assert all((b*b-4*a*c)%11==0 and (a if a else c) not in sq|{0}
           for a,b,c in forms)
quads=[(-3,-1),(-1,-5),(1,-5),(3,-1)]
poly=[1]
for b,c in quads:
    assert all((s*s+b*s+c)%11 for s in range(11))
    out=[0]*(len(poly)+2)
    for i,v in enumerate(poly):
        for j,w in enumerate((c,b,1)):
            out[i+j]+=v*w
    poly=out
for s in range(17):
    assert (H(s,50)-3*250**4*sum(v*s**i for i,v in enumerate(poly)))%11==0

# Over F49 adjoining sqrt(3), 3 is nonsquare mod 7.
def mul(u,v):
    return ((u[0]*v[0]+3*u[1]*v[1])%7,(u[0]*v[1]+u[1]*v[0])%7)
coeff=[3,0,160-3000,0,160*500+18*250**2,0,160*250**2-12*250**3,0,3*250**4]
for s in product(range(7),repeat=2):
    z=(0,0)
    for c in reversed(coeff):
        x,y=mul(z,s); z=((x+c)%7,y)
    assert z!=(0,0)
assert coeff[-1]%7
for p in (7,11):
    assert power(R,p*p)==power(M,p*p)==(1,0)
assert F(-1,121)==55
assert F(44*pow(5,-1,49)%49,49)==42
p=4259
y,w=power(R,p*p);z=2*y*w
assert (2*(500*z**4+180*z*z)+73)%(p*p)==p*4017
print('Quadratic norm pullback controls over 7 and 11: PASS')
