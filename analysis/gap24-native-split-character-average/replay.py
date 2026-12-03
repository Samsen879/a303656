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


def finite_chart(p):
    root=omega(p)
    for Q in (1,2,p-1):
        for u in range(p):
            A=(Q*Q+u*u)%p
            candidates=[]
            for z in range(p):
                w=(6+u*z)*pow(Q,-1,p)%p
                candidates.append((Q,u,z,w))
            holes=sum(not private(r,p) for r in candidates)
            assert holes<=4
            for branch in (0,24):
                sig=1 if branch==0 else -1
                for eps in (-1,1):
                    t=(u-eps*root*Q)%p
                    actual=[r for r in candidates
                            if (legs(r)[branch//24][1]-eps*root*legs(r)[branch//24][0])%p==0]
                    if not t:
                        assert A==0 and not actual
                        continue
                    assert len(actual)==1
                    Q0,u0,z,w=actual[0]
                    x=legs(actual[0])[branch//24][0]%p
                    assert z==(sig*eps*root*Q-6*pow(t,-1,p))%p
                    assert x==(-eps*root*(A-6*sig)*pow(t,-1,p))%p
                    assert (x!=0)==(A!=6*sig%p)
                for tau in (-1,1):
                    a=sig*(tau*root-u*pow(Q,-1,p))
                    d=Q-sig*6*pow(Q,-1,p)+tau*root*u
                    vals=[split_coordinate(legs(r)[branch//24],p,tau) for r in candidates]
                    assert vals==[(a*z+d)%p for z in range(p)]
                    if a%p:
                        assert len(set(vals))==p and sum(chi(t,p) for t in vals)==0
                        assert abs(sum(chi(t,p) for t,r in zip(vals,candidates) if private(r,p)))<=4


def active(m,Z):
    return Z<m<=Z+H and LO<=Z<=HI


def overlap_bounds(m):
    return max(LO,m-H),min(HI,m)


def exact_fubini(m):
    low,high=overlap_bounds(m)
    # On shifting both norm endpoints, the same cut lengths are used.
    lower=max(F(0),m-HI)
    upper=min(F(H),m-LO)
    assert high-low==upper-lower
    assert active(m,m-H) and not active(m,m)
    return high-low


def pair_fixture(phase,j,k,plus_params):
    own,other=0,24
    rows=[]
    for sign,P in ((-1,(2,427)),(1,plus_params)):
        source=native_at(P,j,[
            (Q1,lambda row: row[0] and split_line(row,Q1,own,1)
             and chi(legs(row)[0][0],Q1)==sign),
            (Q2,lambda row: row[0] and private(row,Q2)
             and chi(split_coordinate(legs(row)[0],Q2,1),Q2)==1),
        ],X//2-(1-sign)*H//10)
        _,ell,m,wt=check(source,Q1,own,phase)
        first=legs(source)[0]
        assert chi(first[0],Q1)==sign
        assert chi(split_coordinate(first,Q2,1),Q2)==1
        assert disk_count(source,0,m)-disk_count(source,0,m-H)==1
        assert disk_count(source,0,m+H)-disk_count(source,0,m)==0
        n=exact_fubini(m)
        rows.append((source,first,m,wt,n,sign))
    assert rows[0][5]==-rows[1][5]
    partner=native_at(P1,k,[
        (Q1,lambda row: row[0] and private(row,Q1)),
        (Q2,lambda row: row[0] and split_line(row,Q2,other,1)),
    ],X//2+H//4)
    _,ellp,mm,wp=check(partner,Q2,other,phase)
    second=legs(partner)[1]
    assert disk_count(partner,0,mm)-disk_count(partner,0,mm-H)==1
    assert disk_count(partner,0,mm+H)-disk_count(partner,0,mm)==0
    m2=exact_fubini(mm)
    const=chi(-omega(Q1),Q1)*chi(omega(Q2),Q2)
    right=chi(split_coordinate(second,Q1,1),Q1)*chi(second[0],Q2)
    direct=F(0)
    for row,first,m,w,n,sign in rows:
        assert H//5<mm-m<H//2
        left=chi(first[0],Q1)*chi(split_coordinate(first,Q2,1),Q2)
        assert left==sign and right in (-1,1)
        d=det(first,second)
        assert chi(d,Q1)*chi(d,Q2)==const*left*right
        direct+=w*wp*n*m2*chi(d,Q1)*chi(d,Q2)
    assert direct==const*right*wp*m2*sum(w*n*sign for row,first,m,w,n,sign in rows)


for p in (Q1,Q2):
    finite_chart(p)
for phase,j,k,P in ((73,270,370,(2,1507)),(181,100,540,(5,619))):
    pair_fixture(phase,j,k,P)
    print(f"phase {phase}: two opposite native characters on one split line, "
          "actual private partner and independent real cuts passed")
assert F(5,6)+F(1,87)<F(17,20)
assert F(5,6)+F(5,3*87)<F(7,8)
print("PASS: own pole, private affine phase, exact two-anchor factorization and both atoms")
