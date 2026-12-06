from math import gcd

p,q,L = 199,6367,42333984
S = 157081129293072600000
j0,n0 = 136817663614266234600099,10995679050515117110960
Dj,Dn = 13*p*q*S,q*S
g = 22176
B = (39480499,12484830)

def A(m):
    return tuple(z*pow(31,-1,m)%m for z in (7969,2520))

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

assert (gcd(Dj,L),gcd(Dn,L),gcd(Dj,L*p),L//g)==(g,g,p*g,1909)
assert all(pw(A(s*s),Dj,s*s)==(1,0) for s in (p,q))
assert (549*j0+n0)%6368==671 and Dn%32==0 and Dn%p
assert Q(j0,n0,p**3)==190*p*p and Q(j0,n0,q*q)==2015*q
assert pw(B,Dn,p*p)==(1,2*p) and Q(j0,n0+Dn,p*p)==150*p
assert pw(B,p*Dn,q*q)==(1,0) and Dn//g%q==0
assert (Q(j0,n0+L*p,q*q)-Q(j0,n0,q*q))%(q*q)==2343*q
assert -2015*pow(2343,-1,q)%q==2328
t = p*2328
assert t==463272 and t%q==4848 and Q(j0,n0+L*t,q*q)==0

def short(k,t,m):
    return Q(3+L*(k+t),178+L*t,m)

d = p*p*q
assert all(pw(A(m),L*d,m)==(1,0) for m in (p**3,q*q))
for k,tp,tq,rp,rq in ((0,140,143,13871,124717),
                     (26,36,36,12573,642806)):
    assert short(k,tp,p*p)==short(k,tq,q)==0
    assert short(k,rp,p**3)==short(k,rq,q*q)==0
    assert (rp%p,rq%p)==(tp,tq)
    assert short(k,tp+1,p*p) and short(k,rp+p,p**3) and short(k,rq+p,q*q)
    assert 10000<=rp<p*p and 10000<=rq<p*q
    count = 1+(9999-tp)//p if tp!=tq else 0
    assert count==(50 if k==0 else 0)
print('Pinned stride, missing lift, and two finite intercept controls verified.')
