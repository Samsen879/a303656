from math import gcd
S=157081129293072600000
D=199**2*6367**2*S
H=D*761*1523**2
j=136817663614266234600099+13*199*S*3976
n=10995679050515117110960+150*199*S*3976+D*336788
assert 4*n+4*j+2 < H
assert 26*H>10**43
# Synthetic controls for the identities, not a literal clock witness.
def bez(a,b):
    if b==0:return (a,1,0)
    g,x,y=bez(b,a%b)
    return g,y,x-(a//b)*y
def test(U,V,R,x,y,delta):
    assert U>0 and V>0 and R%U==0
    g,a,b=bez(U,V)
    assert g==1 and a*U+b*V==1
    d=gcd(V,R)
    e,c,f=bez(V//d,R//d)
    assert e==1 and c*(V//d)+f*(R//d)==1
    return d==delta*(x*x+y*y)
U=11**3
V=7**3*13**3
assert test(U,V,U*7**2*13,7*2,7*3,1)
assert not test(U,V,U*7*13,2,3,1)
assert test(U,V,U*7*13,2,3,7) # only if 7 is an explicitly excluded prime
print('PASS: literal dominant-height inequalities and three exact split controls')
