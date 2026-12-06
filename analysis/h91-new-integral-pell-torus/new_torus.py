from math import gcd,isqrt,lcm

R=118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
M=197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600
I, beta=(1,0),(9,4)

def mul(a,b,q,D=5):
    y,w=a
    u,v=b
    return (y*u+D*w*v)%q,(y*v+w*u)%q

def power(a,n,q,D=5):
    b=I
    while n:
        if n&1:
            b=mul(b,a,q,D)
        a=mul(a,a,q,D)
        n//=2
    return b

def t(z):
    return 500*z**4+180*z*z

def literal_z(q):
    return power(beta,R,q)[1]*pow(5,-1,q)%q

def crt(a,Q,b,q):
    assert gcd(Q,q)==1
    return a+Q*((b-a)*pow(Q,-1,q)%q)

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def sqrt_unit(n,p,q):
    r=next(x for x in range(1,p) if (x*x-n)%p==0)
    b=p
    while b<q:
        r+=b*((n-r*r)//b*pow(2*r,-1,p)%p)
        b*=p
    assert b==q and (r*r-n)%q==0
    return r

def norm_lift(e,p,q):
    sq={u*u%p:u for u in range(p)}
    v=next(t for t in range(p) if (e+5*t*t)%p in sq)
    u=sq[(e+5*v*v)%p]
    if u:
        u=sqrt_unit(e+5*v*v,p,q)
    else:
        v=sqrt_unit((u*u-e)*pow(5,-1,q),p,q)
    assert (u*u-5*v*v-e)%q==0
    return u,v

ps=[4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
    163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dy={24,27,28,30,31,38,39,43,44}
odd=[(2,73),(1,1),(1,8)]+[(1,o) for o in (32,34,36,37,40,41,42)]
odd += [(2,o) for o in range(-31,90,4) if o!=73]
assert len(ps)==len(odd)==len(set(odd))==40
assert len({(1,o) for o in dy}|(set(odd)-{(1,1),(1,8)}))==47

# Old model: the sign supplies the missing phase for every base.
for e,p,s,sgn,T in [(2,11,1,-1,20),(10,11,4,1,34),
                    (9,31,1,-1,146),(25,179,1,-1,4808)]:
    q=p*p
    F=pow(1-5*s*s,-1,q)
    U=(sgn*(1+5*s*s)*F%q,sgn*2*s*F%q)
    z=U[1]*pow(5,-1,q)%q
    assert prime(p) and p%4==3 and pow(5,(p-1)//2,p)==1
    assert t(z)%q==T and (T+e)%p==0 and (T+e)%q
    h=p*(p-1)//2
    for Y in range(p):
        for W in range(p):
            if (Y*Y-5*W*W)%p!=1:
                continue
            V=mul(U,(Y,-W),p)
            A,B=power(V,h,p)
            assert B==0 and A in (1,p-1)
            assert power(mul((A,0),V,p),h,p)==I

shields={11:(1,(2,10)),31:(17,(9,)),179:(97,(25,))}
assert pow(17,15,31)==30 and pow(5,15,31)==1
Q=200
u,v,tau=2,1,198
for p in sorted(set(ps)):
    q=p**(3 if p in (11,31) else 2)
    z=literal_z(q)
    if p in shields:
        lam,offsets=shields[p]
        sq={a*a%p for a in range(p)}
        for e in offsets:
            roots=[r for r in range(p) if (t(r)+e)%p==0]
            assert roots and all((1+lam*r*r)%p not in sq for r in roots)
        A0=sqrt_unit(1+lam*z*z,p,q)
        B0=z*sqrt_unit(5-lam,p,q)%q
    else:
        Y=power(beta,R//2,q)[0]
        inv25=pow(25,-1,q)
        A0=(-6*Y*Y-16*Y+15)*inv25%q
        B0=(-8*Y*Y+12*Y+20)*inv25%q
    assert (A0*A0+B0*B0-1-5*z*z)%q==0
    a,b=next((a,b) for a in (A0,-A0) for b in (B0,-B0)
             if (5*z-2*a-b)%p)
    e=(5*z-2*a-b)%q
    U,V=norm_lift(e,p,q)
    u,v,tau=crt(u,Q,U,q),crt(v,Q,V,q),crt(tau,Q,(a-2*b)%q,q)
    Q*=q

v=v or Q
r=v
while gcd(r,Q)>1:
    r//=gcd(r,Q)
u=crt(u,Q,1%r,r)+Q*r*(3*v+1)
assert gcd(u,v)==1
E=u*u-5*v*v
assert E>5 and gcd(E,v*Q)==1
tau=crt(tau,Q,u*pow(v,-1,E)%E,E)+3*Q*E
z,r=divmod(E*E+tau*tau-5,10*E)
assert r==0 and z>0 and z%20==0
a,r=divmod(2*(5*z-E)+tau,5)
b,r1=divmod(5*z-E-2*tau,5)
assert r==r1==0 and a>1 and a*a+b*b==1+5*z*z
D=a*a-1
assert isqrt(D)**2!=D

for p,(lam,_) in shields.items():
    zz,dd=z*z,D
    while zz%p==0:
        assert dd%p==0
        zz//=p
        dd//=p
    assert dd*pow(zz,-1,p)%p==lam

L=lcm(*(p*p*(p*p-1) for p in set(ps)))
for p in set(ps):
    assert power(beta,M,p*p)==I
    assert power((a,1),L,p*p,D)==I
    assert z%(p*p)==literal_z(p*p)
for (c,e),p in zip(odd,ps):
    value=(c*t(z)+e)%(p*p)
    assert p%4==3 and prime(p) and value and value%p==0
    if (c,e)==(2,73):
        assert p==4259 and value==17108403
assert all((e//(e&-e))%4==3 and 4*(e&-e)<=64 for e in dy)

def norm(x,y):
    return x*x+y*y

# Degree at most four, so five coefficient checks suffice.
for Z in range(5):
    X,Y=20*Z*Z,10*Z*Z
    S=((X-6*Z,Y+12*Z),(X-4*Z+2,Y+8*Z+1),(X+4,Y+1),
       (X+3,Y+3),(X+5,Y-1),(X+2,Y+5))
    assert [norm(*xy)-t(Z) for xy in S]==[0,5,17,18,26,29]
    assert 4*(1+5*Z*Z)*(4+25*Z*Z)==t(Z)+16
assert norm(2*(5*z*a-2*b),2*(5*z*b+2*a))==t(z)+16
print("seed bits (z,a,b,D,L):",[x.bit_length() for x in (z,a,b,D,L)])
print("effective lambda",[(p,lam) for p,(lam,e) in shields.items()])
print("seven positives, 47 negatives, e73 =",17108403)
