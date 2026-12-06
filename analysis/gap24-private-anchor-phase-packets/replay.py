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


def local_hist(p,source,partner_branch,marked):
    # Histograms by phase, and histograms of omitted Q=0 points.
    buckets=[[] for _ in range(p)]
    hist=[defaultdict(int) for _ in range(p)]
    holes=[defaultdict(int) for _ in range(p)]
    off=24-2*partner_branch
    inv2=pow(2,-1,p)
    for x in range(p):
        for y in range(p):
            buckets[(x*x+y*y)%p].append((x,y))
    norms=[0] if marked else [t for t in range(p) if t and (t+off)%p]
    for n in norms:
        for v in buckets[n]:
            k=det(source,v)%p
            if not k:
                assert marked and v==(0,0)
                continue
            for w in buckets[(n+off)%p]:
                A=((v[0]+w[0])**2+(v[1]+w[1])**2)*inv2**2%p
                hist[k][A]+=1
                if (v[0]+w[0])%p==0:
                    holes[k][A]+=1
    assert all(hist[j]==hist[1] for j in range(1,p))
    check_count=2*(p-1) if marked else (p-2)*(p-1)
    assert sum(hist[1].values())==check_count
    assert all(sum(holes[j].values())<=(4 if marked else 2*(p-2)) for j in range(1,p))
    # Sensitivity to a genuinely nonconstant local root-count factor.
    def root_factor(a):
        return p-4+2*(a==0)+(a==6)+(a==p-6)
    values=[sum(root_factor(a)*cnt for a,cnt in hist[j].items()) for j in range(1,p)]
    assert len(set(values))==1
    # Signed differences between two true nonzero phase rows vanish by A, not just by count.
    assert all(hist[1].get(a,0)-hist[2].get(a,0)==0 for a in range(p))
    return holes


def fixture(phase,j,k,offset,off2):
    i=native_at(P0,j,[
        (Q1,lambda r: gate(r,Q1,offset) and prod_norm(r)%Q1
         and r[0] and any(x%Q1 for x in legs(r)[offset//24])),
        (Q2,lambda r: private(r,Q2) and prod_norm(r)%Q2 and r[0]),
    ],X//2)
    A,l,m,w=check(i,Q1,offset,phase)
    r=native_at(P1,k,[
        (Q1,lambda r: private(r,Q1) and r[0]),
        (Q2,lambda r: gate(r,Q2,off2) and r[0]
         and any(x%Q2 for x in legs(r)[off2//24])),
    ],m+H//3)
    AA,ll,mm,ww=check(r,Q2,off2,phase)
    assert abs(A-AA)>X//10**8 and H//4<mm-m<H//2
    assert (i[0]-r[0])**2>X//10**9
    assert i[0]%Q1 and i[0]%Q2 and r[0]%Q1 and r[0]%Q2
    first=legs(i)[offset//24]
    second=legs(r)[off2//24]
    phase_pair=det(first,second)%Q1,det(first,second)%Q2
    assert all(phase_pair)
    g=gcd(l*l+36,ll-l)
    assert g=={73:4,181:8}[phase] and (abs(ll-l)//g)**2>X
    for u,v in [(i[:2],r[:2]),((-i[3],i[2]),(-r[3],r[2]))]:
        dv=tuple(y-x for x,y in zip(u,v))
        d=gcd(*dv)
        assert (sq(dv)//(d*d))**8>X
        assert 10*abs(det(u,v))>abs(dot(u,v))
    for v in legs(i):
        for ww0 in legs(r):
            assert 10*abs(det(v,ww0))>abs(dot(v,ww0))
    assert w*ww*F(H-(mm-m),HI-LO)>0
    assert min(m-F(1,2),HI)-max(mm-H+F(1,2),LO)==H-(mm-m)-1
    h0=local_hist(Q1,first,off2,False)
    h1=local_hist(Q2,first,off2,True)
    # With both factors centered, deleting Q=0 on each prime leaves the product of two hole differences.
    def signed_difference(rows,p):
        return [rows[1].get(a,0)-rows[2].get(a,0) for a in range(p)]
    d0,d1=signed_difference(h0,Q1),signed_difference(h1,Q2)
    bound=sum(abs(v) for v in d0)*sum(abs(w) for w in d1)
    value=sum(d0[a]*d1[b]*((a*b+3*a+7*b)%11)
              for a in range(Q1) for b in range(Q2))
    assert abs(value)<=10*bound
    assert bound<=16*(Q1-2)


for phase,j,k in ((73,270,370),(181,100,540)):
    for offset,off2 in ((0,0),(0,24),(24,0),(24,24)):
        fixture(phase,j,k,offset,off2)
    x,y=j-F(2,427),k-F(8,619)
    ratio=5*(1+x*x)/(26*(1+y*y))
    p=5 if phase==73 else 29
    assert ratio.numerator*ratio.denominator%p not in {i*i%p for i in range(p)}
    print(f"phase {phase}: four private hit allocations, small conductor, phase packet and physical overlap passed")
assert F(2,87)<F(1,6)
print("PASS: signed A-local balance, doubled pivot-hole budget and both real atoms")
