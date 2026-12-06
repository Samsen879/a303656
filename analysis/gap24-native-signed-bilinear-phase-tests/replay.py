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



def half_test(p,d):
    d%=p
    return F(0) if d==0 else (F(1,2) if d<=p//2 else -F(1,2))


def gram_check(p):
    for dx,dy in ((0,0),(0,1),(1,0),(1,1),(p-2,3)):
        hist=defaultdict(int)
        for x in range(p):
            for y in range(p):
                hist[(dx*y-dy*x)%p]+=1
        assert hist==({0:p*p} if (dx,dy)==(0,0)
                      else {k:p for k in range(p)})
    assert sum(half_test(p,i) for i in range(p))==0


def character_diagnostic(p):
    omega=next(w for w in range(p) if (w*w+1)%p==0)
    inv2=pow(2,-1,p)
    inv2w=pow(2*omega,-1,p)
    squares={a*a%p for a in range(1,p)}
    def chi(x):
        assert x%p
        return 1 if x%p in squares else -1
    def unsplit(x,y):
        return ((x+y)*inv2%p,(x-y)*inv2w%p)
    gamma=det(unsplit(1,0),unsplit(0,1))%p
    for a in range(1,p):
        v=unsplit(a,0)
        for x in range(1,p):
            for y in range(1,p):
                w=unsplit(x,y)
                assert chi(det(v,w))==chi(gamma)*chi(a)*chi(y)
    assert sum(chi(a)**2 for a in range(1,p))*(p-1)**2==(p-1)**3


def fixture(phase,j,k):
    first_branch,second_branch=0,24
    source=native_at(P0,j,[
        (Q1,lambda r: gate(r,Q1,first_branch) and r[0]
         and any(x%Q1 for x in legs(r)[first_branch//24])),
        (Q2,lambda r: private(r,Q2) and r[0]),
    ],X//2)
    _,l,m,first_w=check(source,Q1,first_branch,phase)
    marked=legs(source)[first_branch//24]
    partners=[]
    for sign,gap in ((1,F(1,5)),(-1,F(1,3))):
        r=native_at(P1,k,[
            (Q1,lambda r: private(r,Q1) and r[0]
             and half_test(Q1,det(marked,legs(r)[second_branch//24]))==F(sign,2)),
            (Q2,lambda r: gate(r,Q2,second_branch) and r[0]
             and any(x%Q2 for x in legs(r)[second_branch//24])),
        ],m+gap*H)
        _,ll,mm,ww=check(r,Q2,second_branch,phase)
        assert H//6<mm-m<H//2
        assert gcd(l*l+36,ll-l)**100<X
        d=det(marked,legs(r)[second_branch//24])
        a=half_test(Q1,d)
        b=half_test(Q2,d)
        assert a==F(sign,2) and b!=0
        partners.append((r,mm,ww,a*b))
    assert partners[0][3]==-partners[1][3]!=0
    assert abs(partners[0][0][1]-partners[1][0][1])>1080*Q1*Q2
    def active(norm,z):
        return LO<=z<=HI and z<norm<=z+H
    # The actual start grid is the ordered list of the true atoms and end clips.
    events={LO,HI,m-H,m}
    for row,mm,ww,k0 in partners:
        events.update((mm-H,mm))
        assert active(mm,mm-H) and not active(mm,mm)
        assert disk_count(row,0,mm)-disk_count(row,0,mm-H)==1
        assert disk_count(row,0,mm+H)-disk_count(row,0,mm)==0
    def integrand(z):
        return first_w*int(active(m,z))*sum(
            ww*k0*int(active(mm,z)) for row,mm,ww,k0 in partners)
    events=sorted(events)
    integrated=sum((b-a)*integrand(F(a+b,2)) for a,b in zip(events,events[1:]))
    overlap=first_w*sum(ww*k0*max(F(0),min(HI,m,mm)-max(LO,m-H,mm-H))
                        for row,mm,ww,k0 in partners)
    assert integrated==overlap
    # The same test gives a different value on each side of the later included atom.
    edge=partners[1][1]-H
    assert active(m,edge) and integrand(edge)!=integrand(edge-F(1,2))
    assert integrand(m)==0 and active(m,m-H)


for p in (Q1,Q2):
    gram_check(p)
    character_diagnostic(p)
M=Q1*Q2
k=3*Q2+5*Q1
assert gcd(k,M)==1
for dx,dy in ((0,0),(1,1),(Q1,Q1),(Q2,0),(0,Q2)):
    hist={}
    for u in range(Q1):
        for v in range(Q2):
            # CRT of the determinant characters at frequencies 3 and 5.
            h=(Q2*3*u+Q1*5*v)%M
            assert h not in hist
            a=Q1**2*int(u==0) if dx%Q1==dy%Q1==0 else Q1
            b=Q2**2*int(v==0) if dx%Q2==dy%Q2==0 else Q2
            hist[h]=a*b
    assert sum(hist.values())==M*M
    if (dx,dy)==(0,0):
        assert hist[0]==M*M
    elif dx%Q1==dy%Q1==0:
        assert all(hist[h]==(Q1**2*Q2 if h%Q1==0 else 0) for h in hist)
    elif dx%Q2==dy%Q2==0:
        assert all(hist[h]==(Q2**2*Q1 if h%Q2==0 else 0) for h in hist)
    else:
        assert set(hist.values())=={M}
for p in (Q1,Q2):
    # Rational coefficients of the centered additive phase extended by zero.
    coeff=[-F(1,p-1)]*p
    coeff[0]+=F(1,p-1)
    coeff[1]+=1
    assert coeff[0]==0 and sum(abs(x) for x in coeff)<2

for phase,j,k in ((73,270,370),(181,100,540)):
    fixture(phase,j,k)
    print(f"phase {phase}: same centered test on two translated cells, "
          "private anchors and exact real overlap passed")
assert F(2,87)<F(1,6)
print("PASS: prime and CRT signed orthogonality, character diagnostic and both atoms")
