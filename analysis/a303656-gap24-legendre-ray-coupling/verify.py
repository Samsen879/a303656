from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

V = 337
SCALE = 8
X, H = V**(96*SCALE), V**(64*SCALE)
Q1, Q2 = 41, 73
# beta = 1/(96*SCALE) and b = 5/(768*SCALE).
assert Q2**8 < 2**8*V**5 < (2*Q1)**8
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



def omega(p):
    return next(z for z in range(p) if (z*z+1)%p==0)


def chi(x,p):
    a=pow(x%p,(p-1)//2,p)
    return 0 if not a else (1 if a==1 else -1)


def split_line(row,p,branch,e):
    x,y=legs(row)[branch//24]
    return x%p!=0 and (y-e*omega(p)*x)%p==0


def split_coordinate(vector,p,sign):
    x,y=vector
    return (x+sign*omega(p)*y)%p
def primes(n):
    out=[]
    k=2
    while k*k<=n:
        if n%k==0:
            out.append(k)
            while n%k==0:
                n//=k
        k+=1
    if n>1:
        out.append(n)
    return out


def ell(row):
    Q,u,z,w=row
    return Q*z+u*w


def valuation(n,p):
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k


def partner_at(j,source,sign,target,branch):
    q,p=Q1,Q2
    c,d=P1
    t=d*j+2-2*c
    D=ell(source)**2+36
    assert gcd(D,q*p)==1 and D%17==0
    root=next(u for u in range(p)
              if field_row(c,d,t,u,p)[0] and split_line(field_row(c,d,t,u,p),p,branch,1))
    step0=1080*d*p
    base=crt(656,1080,-6*pow(t,-1,d)%d,d)
    base=crt(base,1080*d,root,p)
    def row(k):
        return row_at(c,d,t,base+step0*k)
    def P(k):
        return d*(ell(row(k))-ell(source))
    A2=(P(2)-2*P(1)+P(0))//2
    bad=primes(2*1080*d*t*(c*c+1))
    G0=D
    K,Kstep=0,1
    for r in bad:
        while G0%r==0:
            G0//=r
        e=1+valuation(2*A2,r)
        mod=r**e
        a=next(k for k in (0,1,2) if P(k)%mod)
        K=crt(K,Kstep,a,mod)
        Kstep*=mod
    assert gcd(G0,2*p*q*1080*d*t*(c*c+1))==1 and G0%17==0
    def actual(n):
        return row(K+Kstep*n)
    def value(n):
        return sq(legs(actual(n))[0])
    lo,hi=0,1
    assert value(0)<target
    while value(hi)<=target:
        hi*=2
    while hi-lo>1:
        mid=(lo+hi)//2
        if value(mid)<=target:
            lo=mid
        else:
            hi=mid
    # The exact nontrivial pruning at a genuine shared prime.
    assert 17 not in bad and gcd(Kstep*step0,17)==1
    small_exclusions=sum(P(K+Kstep*(lo-n))%17==0 for n in range(17))
    assert 1<=small_exclusions<=2
    fset=[0]*q
    for u in range(q):
        r=field_row(c,d,t,u,q)
        if r[0] and private(r,q):
            fset[u]=chi(split_coordinate(legs(r)[branch//24],q,1),q)
    assert abs(sum(fset))<=5
    window=range(lo-17*q+1,lo+1)
    expected=(17-small_exclusions)*sum(fset)
    completed=sum(fset[(base+step0*(K+Kstep*n))%q]
                  for n in window if P(K+Kstep*n)%17)
    assert completed==expected
    assert value(lo)-value(lo-17*q+1)<H//100
    char_at_p=chi(legs(field_row(c,d,t,root,p))[branch//24][0],p)
    assert char_at_p in (-1,1)
    for n in range(lo,lo-10000,-1):
        r=actual(n)
        if fset[r[1]%q]*char_at_p==sign and gcd(G0,P(K+Kstep*n))==1:
            G=gcd(D,ell(r)-ell(source))
            assert G**100<X and (abs(ell(r)-ell(source))//G)**2>X
            for prime in bad:
                assert valuation(G,prime)<=valuation(2*A2,prime)
            return r
    raise AssertionError("fixture progression exhausted")


def active_real(m,z):
    return LO<=z<=HI and z<m<=z+H


def overlap(m,n):
    return max(F(0),min(HI,m,n)-max(LO,m-H,n-H))


def fixture(phase,j,k):
    q,p=Q1,Q2
    assert q%8==p%8==1 and chi(-omega(q),q)*chi(omega(p),p)==1
    branch=24 if phase==73 else 0
    first=[]
    second=[]
    for n in range(6):
        sign=(-1)**n
        c,d=P0;t=d*j+2-2*c
        uq=next(u for u in range(q)
                if field_row(c,d,t,u,q)[0]
                and split_line(field_row(c,d,t,u,q),q,0,1)
                and prod_norm(field_row(c,d,t,u,q))%q)
        own=chi(legs(field_row(c,d,t,uq,q))[0][0],q)
        source=native_at(P0,j,[
            (q,lambda row: row==field_row(c,d,t,uq,q)),
            (p,lambda row: row[0] and private(row,p) and prod_norm(row)%p
             and chi(split_coordinate(legs(row)[0],p,1),p)*own==sign),
            (17,lambda row: row[1]==1),
        ],X//2+4*n*H)
        A,l,m,w=check(source,q,0,phase)
        v=legs(source)[0]
        assert private(source,p) and chi(v[0],q)*chi(split_coordinate(v,p,1),p)==sign
        r=partner_at(k,source,sign,m+H//4,branch)
        AA,ll,mm,ww=check(r,p,branch,phase)
        vv=legs(r)[branch//24]
        assert H//5<mm-m<=H//4 and abs(A-AA)>X//10**8
        assert private(r,q) and chi(vv[0],p)*chi(split_coordinate(vv,q,1),q)==sign
        assert chi(det(v,vv),q)*chi(det(v,vv),p)==1
        for row,m0 in ((source,m),(r,mm)):
            assert active_real(m0,m0-H) and not active_real(m0,m0)
            assert disk_count(row,0,m0)-disk_count(row,0,m0-H)==1
            assert disk_count(row,0,m0+H)-disk_count(row,0,m0)==0
        first.append((v,m,w,sign))
        second.append((vv,mm,ww,sign))
    same=F(0)
    independent=F(0)
    for i,(v,m,w,s) in enumerate(first):
        for j,(vv,mm,ww,ss) in enumerate(second):
            k0=chi(det(v,vv),q)*chi(det(v,vv),p)
            assert k0==s*ss
            ov=overlap(m,mm)
            assert (ov>0)==(i==j)
            same+=w*ww*k0*ov
            independent+=w*ww*k0*F(H*H,HI-LO)
    mass=sum(a[2]*b[2] for a,b in zip(first,second))
    assert same>=F(3*H,4)*mass and abs(independent)<F(H,8)*mass
    assert same-independent>F(H,2)*mass
    events=sorted({LO,HI}.union({z for v,m,w,s in first+second for z in (m-H,m)}))
    def value(z,rows):
        return sum(w*s for v,m,w,s in rows if active_real(m,z))
    assert sum((y-x)*value(F(x+y,2),first)*value(F(x+y,2),second)
               for x,y in zip(events,events[1:]))==same


for phase,j,k in ((73,270,370),(181,100,540)):
    x,y=j-F(2,427),k-F(8,619)
    ratio=5*(1+x*x)/(26*(1+y*y))
    check_prime=5 if phase==73 else 29
    assert ratio.numerator*ratio.denominator%check_prime not in {
        x*x%check_prime for x in range(check_prime)
    }
    fixture(phase,j,k)
    print(f"phase {phase}: six fixed-Legendre cohorts, exact good-prime sieve, middle overlaps and both atoms passed")
assert F(2,87)<F(1,6)
print("PASS: native ray progression and literal same-start comparison")
