from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

V = 337
SCALE = 8
X, H = V**(96*SCALE), V**(64*SCALE)
Q1, Q2 = 41, 29
# beta = 1/(96*SCALE) and b = 1/(176*SCALE) put both anchors in [X^b, 2 X^b).
assert Q1**11 < 2**11*V**6 < (2*Q2)**11
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % d for d in range(2,isqrt(p)+1))]
BINS = defaultdict(list)
for p in PRIMES:
    i = 0
    while p**(2**(i+1)) <= V:
        i += 1
    BINS[i].append(p)


def crt(base, step, value, modulus):
    return base+step*((value-base)*pow(step,-1,modulus) % modulus)


def optional_weight(s, t, q):
    a = s*s+t*t
    roots = {p: 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
             for p in PRIMES}
    y = {p: F(p+1,2*p-1) for p in PRIMES}
    variables = {p: y[p]*F(roots[p],p) for p in PRIMES}
    upper, correction = {}, {}
    for i, primes in BINS.items():
        marked = int(q in primes)
        cap = 13+2*i-marked
        e = [F(1)]+[F(0)]*cap
        for p in primes:
            if p != q:
                for r in range(cap,0,-1):
                    e[r] += variables[p]*e[r-1]
        upper[i] = sum((-1)**(r+marked)*e[r] for r in range(cap))
        correction[i] = e[cap]
    brun = prod(upper.values())-sum(
        value*prod(u for k,u in upper.items() if k != i)
        for i,value in correction.items()
    )
    assert brun < 0
    return -y[q]*brun*(1-F(roots[q],q))

def disk_count(row, j, y):
    Q, u, z0, w0 = row
    z, w = z0+j*Q, w0+j*u
    a = Q*Q+u*u
    a0 = a+F(36,a)-12
    return int(F((Q*z+u*w)**2,a) <= y-a0)



LO,HI=F(X-V**(84*SCALE),2),F(X+V**(84*SCALE),2)
P0,P1=(2,427),(5,619)


def sq(v):
    return sum(x*x for x in v)


def det(v,w):
    return v[0]*w[1]-v[1]*w[0]


def dot(v,w):
    return v[0]*w[0]+v[1]*w[1]


def legs(row):
    Q,u,z,w=row
    return (Q-w,u+z),(Q+w,u-z)


def row_at(c,d,t,u):
    Q=c*u+d
    z,rz=divmod(t*Q+6*c,d)
    w,rw=divmod(t*u+6,d)
    assert (rz,rw)==(0,0)
    return Q,u,z,w


def field_row(c,d,t,u,q):
    Q=(c*u+d)%q
    inv=pow(d,-1,q)
    return Q,u,(t*Q+6*c)*inv%q,(t*u+6)*inv%q


def gate(row,q,branch):
    return sq(legs(row)[branch//24])%q==0


def private(row,q):
    return all(sq(v)%q for v in legs(row))


def prod_norm(row):
    Q,u,z,w=row
    return (Q*Q+u*u)*(z*z+w*w)


def native_at(P,j,root_conditions,target):
    c,d=P
    t=d*j+2-2*c
    base,step=656,1080
    base=crt(base,step,-6*pow(t,-1,d)%d,d)
    step*=d
    for q,cond in root_conditions:
        root=next(u for u in range(q) if cond(field_row(c,d,t,u,q)))
        base=crt(base,step,root,q)
        step*=q
    def norm(u):
        return sq(legs(row_at(c,d,t,u))[0])
    lo,hi=0,1
    while norm(base+hi*step)<=target:
        hi*=2
    assert norm(base)<=target
    while hi-lo>1:
        mid=(lo+hi)//2
        if norm(base+mid*step)<=target:
            lo=mid
        else:
            hi=mid
    return row_at(c,d,t,base+lo*step)


def check(row,q,offset,phase):
    Q,u,z,w=row
    ell=Q*z+u*w
    a,B=(Q,u),(-w,z)
    A=sq(a)
    m=sq(legs(row)[0])
    assert Q*w-u*z==6 and gcd(Q,u)==1 and 0<u<Q
    assert (Q%1080,u%1080,m%216,m%5)==(659,656,phase,3)
    assert F(X,10**6)<A<F(X,1000)
    assert sq(legs(row)[1])==m+24 and (m+offset)%q==0
    assert any(x%q for x in legs(row)[offset//24])
    assert LO<m-H<m<HI and A+F(36,A)-12+H<LO
    assert 0<F(ell,A)<600
    def norm_at(j):
        return (Q-w-j*u)**2+(u+z+j*Q)**2
    assert norm_at(-1500)>HI+H and norm_at(1500)>HI+H
    assert [j for j in range(-1499,1500) if LO<=norm_at(j)<=HI+H]==[0]
    def act(Y):
        return disk_count(row,0,Y+H)-disk_count(row,0,Y)
    assert [act(t) for t in (m-H-F(1,2),m-H,m-F(1,2),m)]==[0,1,1,0]
    return A,ell,m,optional_weight(Q,u,q)



E=1080
SIDE=E*Q1*Q2
GUARD=32*isqrt(X)*SIDE


def active(m,Z):
    return Z<m<=Z+H


def local_allowed(row,p,source,delta,hit):
    r=legs(row)[delta//24]
    if not det(source,r)%p:
        return False
    return gate(row,p,delta) if hit else private(row,p)


def pivot_hist(Q,p,source,delta,hit):
    hist=defaultdict(int)
    inv=pow(Q,-1,p)
    for u in range(p):
        for z in range(p):
            w=(6+u*z)*inv%p
            row=Q,u,z,w
            if local_allowed(row,p,source,delta,hit):
                hist[det(source,legs(row)[delta//24])%p]+=1
    if hit:
        assert sum(hist.values())>=2*(p-4) and max(hist.values())<=4
    else:
        assert sum(hist.values())>=p*p-8*p and max(hist.values())<=2*p
    return hist


def missing_lift(source,partner,delta_source,delta,q,qp,center):
    Q,u,z,w=partner
    marked=legs(source)[delta_source//24]
    t=next(z0 for z0 in range(q)
           if z0!=z%q and local_allowed((Q,u,z0,(6+u*z0)*pow(Q,-1,q)%q),
                                         q,marked,delta,False))
    b0=(6+u*t)*pow(Q,-1,q)%q
    def lift(value,root):
        base=crt(value%E,E,root,q)
        base=crt(base,E*q,value%qp,qp)
        return value+(base-value)%SIDE
    alt=Q,u,lift(z,t),lift(w,b0)
    assert all(a<=b<a+SIDE for a,b in zip(center,alt))
    assert alt[2]!=z and abs(alt[2]-z)<Q
    assert (Q*alt[3]-u*alt[2]-6)%SIDE==0
    assert Q*alt[3]-u*alt[2]!=6
    assert local_allowed(alt,q,marked,delta,False)
    assert local_allowed(alt,qp,marked,delta,True)
    assert (sq(legs(alt)[0])-sq(legs(partner)[0]))**2<=GUARD**2
    return alt


def fixture(phase,j,k):
    delta,delta2=0,24
    row=native_at(P0,j,[
        (Q1,lambda r: gate(r,Q1,delta) and r[0] and prod_norm(r)%Q1
         and any(x%Q1 for x in legs(r)[delta//24])),
        (Q2,lambda r: private(r,Q2) and r[0] and prod_norm(r)%Q2),
    ],X//2)
    _,l,m,w=check(row,Q1,delta,phase)
    partner=native_at(P1,k,[
        (Q1,lambda r: private(r,Q1) and r[0]),
        (Q2,lambda r: gate(r,Q2,delta2) and r[0]
         and any(x%Q2 for x in legs(r)[delta2//24])),
    ],m+H//3)
    _,ll,mm,ww=check(partner,Q2,delta2,phase)
    assert H//4<mm-m<H//2 and gcd(l*l+36,ll-l)=={73:4,181:8}[phase]
    assert GUARD < H//100
    # Lower atom with the earlier source; upper atom with the later source.
    for i,jj,di,dj,q,qp,Z,source_on,partner_on in (
        (row,partner,delta,delta2,Q1,Q2,mm-H,m,mm),
        (partner,row,delta2,delta,Q2,Q1,m,mm,m),
    ):
        Q,u,z,w0=jj
        assert Q-w0<0 and SIDE<Q
        center=Q-1,u,z,w0
        nominal=sq(legs(center)[0])
        assert 0<nominal-partner_on<=GUARD
        assert active(source_on,Z)
        assert (active(partner_on,Z),active(nominal,Z))==(
            (True,False) if Z==partner_on-H else (False,True))
        mid=F(2*mm-H,2)
        assert active(source_on,mid) and active(nominal,mid) and active(partner_on,mid)
        assert min(nominal-mid,mid+H-nominal)>GUARD
        alt=missing_lift(i,jj,di,dj,q,qp,center)
        assert active(sq(legs(alt)[0]),mid)
        marked=legs(i)[di//24]
        h0=pivot_hist(Q,q,marked,dj,False)
        h1=pivot_hist(Q,qp,marked,dj,True)
        assert det(marked,legs(jj)[dj//24])%q in h0
        assert det(marked,legs(jj)[dj//24])%qp in h1
    assert w*ww*F(H-(mm-m),HI-LO)>0


for phase,j,k in ((73,270,370),(181,100,540)):
    fixture(phase,j,k)
    print(f"phase {phase}: both true boundary atoms, unchanged interior cut, "
          "missing determinant lift and pivot-frozen phases passed")

assert F(5,87)<F(1,8) and F(1,8)+F(3,2*87)<F(1,6)
print("PASS: native CRT cell support and both real endpoint cuts")
