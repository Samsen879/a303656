from math import gcd

p,q = 199,6367
S = 157081129293072600000
J = 13*S
j0,n0 = 136817663614266234600099,10995679050515117110960
G,B = (7969,2520),(39480499,12484830)

def A(m):
    return tuple(t*pow(31,-1,m)%m for t in G)

def mul(a,b,m):
    x,y = a
    u,v = b
    return (x*u+10*y*v)%m, (x*v+y*u)%m

def pw(a,k,m):
    w = (1,0)
    while k:
        if k&1: w = mul(w,a,m)
        a,k = mul(a,a,m),k//2
    return w

def Q(r,s,m):
    y = mul(pw(A(m),j0+p*J*r,m),pw(B,n0+p*S*s,m),m)[1]
    z = (y*pow(5,-1,m))**2%m
    return (100*z*z+36*z+5)%m

def digit(r,s,m,d):
    x = (Q(r,s,m)-Q(0,0,m))%m
    assert x%d==0
    return x//d

for m,d in ((p**4,p*p),(q*q,q)):
    for a,h in ((A(m),p*J),(B,p*S)):
        x,y = pw(a,h,m)
        assert x==1 and y%d==0

assert (549*j0+n0)%6368==671 and S%32==0
assert A(q)==pw(B,549,q) and pw(B,6368,q)==(1,0)
assert Q(0,0,p**4)==190*p*p+90*p**3
assert Q(0,0,q*q)==2015*q
assert [digit(r,s,p**3,p*p) for r,s in ((1,0),(0,1))]==[13,49]
assert [digit(r,s,q*q,q) for r,s in ((1,0),(0,1))]==[2822,3950]
assert [digit(r,s,p**4,p**3) for r,s in ((1,150),(0,p))]==[49,49]
assert digit(1,150,q*q,q)==3191
assert digit(1,567897,p**3,p*p)==digit(1,567897,q*q,q)==0
assert digit(q,150*q,p**4,p**3)==(-49)%p

for m in (128,3125,3,7,11,13,19,31,41,43,59,103,9438893953):
    assert pw(B,S,5*m)==(1,0)
    c = pw(G,J,5*m)
    if m==31: assert mul(c,G,m)==tuple(x%m for x in G)
    else: assert c[1]==0 and gcd(c[0],m)==1
    if m in (128,3125): assert c==(1,0)
for m in (11,23,47):
    assert pw(A(m),J,m)==pw(B,S,m)==(1,0) and Q(0,0,m)

for k,d,c in ((1245541,0,2927),(831686,1,5623)):
    assert k%q==3976 and 49*k%p==d
    assert Q(k,150*k,p**4)==190*p*p+(90+d)*p**3
    assert Q(k,150*k,q**3)==c*q*q
print('Primary torsion, native digit matrix, exact controls, and old marked panel verified.')
