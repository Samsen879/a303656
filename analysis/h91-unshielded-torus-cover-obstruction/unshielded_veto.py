from math import gcd,isqrt,lcm

R=118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
I,beta=(1,0),(9,4)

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

def old_z(q):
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
        v=sqrt_unit(-e*pow(5,-1,q),p,q)
    assert (u*u-5*v*v-e)%q==0
    return u,v

ps=[4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
    163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dy={24,27,28,30,31,38,39,43,44}
odd=[(2,73),(1,1),(1,8)]+[(1,o) for o in (32,34,36,37,40,41,42)]
odd += [(2,o) for o in range(-31,90,4) if o!=73]
assert len(ps)==len(odd)==len(set(odd))==40
assert len({(1,o) for o in dy}|(set(odd)-{(1,1),(1,8)}))==47
assert all((e//(e&-e))%4==3 and 4*(e&-e)<=64 for e in dy)
tests={11:(2,10),31:(9,),179:(25,)}
L=lcm(*(p*p*(p*p-1) for p in set(ps)))

def square_classes(p):
    return {a*a%p for a in range(p)}

def escape(p,lam):
    sq=square_classes(p)
    roots=[r for r in range(p) if any((t(r)+e)%p==0 for e in tests[p])]
    return all((1+lam*r*r)%p not in sq for r in roots)

def seed(shields):
    Q=200
    u,v,tau=2,1,198
    for p in sorted(set(ps)):
        q=p**(3 if p in (11,31) else 2)
        z=old_z(q)
        if p in shields:
            lam=shields[p]
            assert escape(p,lam)
            a=sqrt_unit(1+lam*z*z,p,q)
            b=z*sqrt_unit(5-lam,p,q)%q
        else:
            Y=power(beta,R//2,q)[0]
            a=(-6*Y*Y-16*Y+15)*pow(25,-1,q)%q
            b=(-8*Y*Y+12*Y+20)*pow(25,-1,q)%q
        assert (a*a+b*b-1-5*z*z)%q==0
        a,b=next((x,y) for x in (a,-a) for y in (b,-b)
                 if (5*z-2*x-y)%p)
        U,V=norm_lift((5*z-2*a-b)%q,p,q)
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
    for p in set(ps):
        assert power((a,1),L,p*p,D)==I and z%(p*p)==old_z(p*p)
    for (c,e),p in zip(odd,ps):
        value=(c*t(z)+e)%(p*p)
        assert prime(p) and p%4==3 and value and value%p==0
        if (c,e)==(2,73):
            assert p==4259 and value==17108403
    bad=dy|{e for c,e in odd if c==1}
    for p,O in [(3,(3,6,12,15,21,33)),(7,(13,20)),(11,(11,22))]:
        for e in O:
            v=(t(z)+e)%(p*p)
            assert v and v%p==0
            bad.add(e)
    sq=square_classes(64)
    bad|=set(range(45))-{(u+v)%64 for u in sq for v in sq}
    assert len(bad)==33 and set(range(45))-bad=={
        0,2,4,5,9,10,16,17,18,25,26,29}
    assert (2*(5*z*a-2*b))**2+(2*(5*z*b+2*a))**2==t(z)+16
    return z,a,b,D

def effective(z,D,p,q):
    S=z*z
    while S%p==0:
        assert D%p==0
        S//=p
        D//=p
    assert D%p
    return D*pow(S,-1,q)%q

# e, p, lambda, trial Z, root Y mod p, (t(Z)+e) mod p^2
shield_rows=[(4,179,97,7,10,23807),(2,31,17,1,7,682),
             (9,11,1,5,2,110),(10,179,97,83,57,2864),
             (25,11,1,2,7,33)]
locked_rows=[(4,103,26,14,87,9167),(25,103,26,50,76,6798),
             (2,163,132,61,124,1141),(9,23,12,5,5,138),
             (10,23,12,1,17,161)]

def check_row(row,z,D):
    e,p,lam,w,Y,r=row
    q=p*p
    assert prime(p) and p%4==3 and effective(z,D,p,q)%p==lam
    assert Y and (Y*Y-1-lam*w*w)%p==0
    assert (t(w)+e)%q==r and r%p==0 and r
    sqrt_unit(1+effective(z,D,p,q)*w*w,p,q)

for old,S in [(True,{11:1,31:17,179:97}),(False,{11:1,31:20,179:142})]:
    z,a,b,D=seed(S)
    for p,lam in S.items():
        assert effective(z,D,p,p)==lam
    assert pow(effective(z,D,23,23),11,23)==1 and pow(5,11,23)==22
    for row in locked_rows:
        check_row(row,z,D)
        p,lam=row[1:3]
        assert pow(lam,(p-1)//2,p)==1
    if old:
        for row in shield_rows:
            check_row(row,z,D)
    print("47 gates + e73; shield tuple:",list(S.values()),
          "seed bits:",z.bit_length())

want={11:[1],31:[20],179:[142]}
for p in tests:
    sq=square_classes(p)
    z=old_z(p)
    allowed=[l for l in range(1,p) if (5-l)%p in sq
             and (1+l*z*z)%p in sq and escape(p,l)]
    roots=[r for r in range(p) if (r*r-61)%p==0]
    if roots:
        k=[5*(9+r)*pow(2,-1,p)%p for r in roots]
        survive=[l for l in allowed if all((h-l)%p in sq for h in k)]
    else:
        survive=[l for l in allowed if (l*l-45*l+125)%p in sq]
    assert survive==want[p]
    print("necessary +4 residue:",p,allowed,survive)

# The six degree-four polynomial identities and the +16 product.
for Z in range(5):
    X,Y=20*Z*Z,10*Z*Z
    pair=((X-6*Z,Y+12*Z),(X-4*Z+2,Y+8*Z+1),(X+4,Y+1),
          (X+3,Y+3),(X+5,Y-1),(X+2,Y+5))
    assert [x*x+y*y-t(Z) for x,y in pair]==[0,5,17,18,26,29]
    assert 4*(1+5*Z*Z)*(4+25*Z*Z)==t(Z)+16
