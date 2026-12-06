from math import gcd

p,q = 199,6367
S = 157081129293072600000
J = 13*S
j0,n0 = 136817663614266234600099,10995679050515117110960
G,B = (7969,2520),(39480499,12484830)

def A(m):
    return tuple(x*pow(31,-1,m)%m for x in G)

def mul(a,b,m):
    x,y = a
    u,v = b
    return (x*u+10*y*v)%m, (x*v+y*u)%m

def pw(a,n,m):
    o = (1,0)
    while n:
        if n&1: o = mul(o,a,m)
        a,n = mul(a,a,m),n//2
    return o

def Q(j,n,m):
    y = mul(pw(A(m),j,m),pw(B,n,m),m)[1]
    z = (y*pow(5,-1,m))**2%m
    return (100*z*z+36*z+5)%m

assert gcd(S,p*q)==1 and S%32==S%48==S%99==0
assert pw(A(p*p),99,p*p)==(1,45*p) and pw(B,99,p*p)==(1,16*p)
assert A(q)==pw(B,549,q) and pw(B,6368,q)==(1,0)
assert all(pw(B,6368//s,q)!=(1,0) for s in (2,p))
assert (549*j0+n0)%6368==671
assert pw(A(q*q),p*q*J,q*q)==pw(B,p*q*S,q*q)==(1,0)
assert Q(j0,n0,p**3)==190*p*p and Q(j0,n0,q*q)==2015*q

x,y = mul(pw(A(p),j0,p),pw(B,n0,p),p)
z = (y*pow(5,-1,p))**2%p
assert (200*z+36)*2*x*y*pow(25,-1,p)%p==75
a,b,c,d = (v%p for v in (45*J//99,16*S//99,549*J,S))
assert (a,b,c,d)==(101,197,160,112) and (a*d-b*c)%p==90

for m in (128,3125,3,7,11,13,19,31,41,43,59,103,9438893953):
    assert pw(B,S,5*m)==(1,0)
    C = pw(G,J,5*m)
    if m==31: assert mul(C,G,m)==tuple(t%m for t in G)
    else: assert C[1]==0 and gcd(C[0],m)==1
    if m in (128,3125): assert C==(1,0)
for m in (11,23,47):
    assert pw(A(m),J,m)==pw(B,S,m)==(1,0) and Q(j0,n0,m)

def read(r,s):  # coefficient shift q*(r,s)
    return q*(a*r+b*s)%p, q*(c*r+d*s)%p

assert read(1,0)==(98,39) and read(0,p)==(0,0)
for r,s,target,pm,pr,h,qr in (
    (127,46,(1,0),p**2,75*p,671,2015*q),
    (84,63,(0,1),p**3,156*p*p,2463,9694700),
):
    assert read(r,s)==target
    j,n = j0+q*J*r,n0+q*S*s
    assert Q(j,n,pm)==pr
    assert (549*j+n)%6368==h and Q(j,n,q*q)==qr
print('Native two-read matrix, asymmetric refinement, and actual distinct basis controls verified.')
