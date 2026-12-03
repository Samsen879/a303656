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


def sq(v):
    return sum(x*x for x in v)


def det(v,w):
    return v[0]*w[1]-v[1]*w[0]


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


def private(row,q):
    return all(sq(v)%q for v in legs(row))


def prod_norm(row):
    Q,u,z,w=row
    return (Q*Q+u*u)*(z*z+w*w)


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




def isprime(n):
    return n > 1 and all(n % d for d in range(2,isqrt(n)+1))

def previous_index(f, end):
    lo,hi = 0,1
    assert f(lo) <= end
    while f(hi) <= end:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if f(mid) <= end:
            lo = mid
        else:
            hi = mid
    return lo

def leg(row, branch):
    return legs(row)[branch//24]

def on_line(row, branch, p):
    x,y = leg(row,branch)
    return x%p != 0 and (y-omega(p)*x)%p == 0

def packet_setup(j,branch,p):
    q = Q1
    E = 1080
    for r in range(50000+(41-50000)%E, 150000, E):
        if not isprime(r):
            continue
        u = 16*r
        U = u//2
        h_min = (-F(26,100)*U).__floor__()+1
        h_max = (-F(24,100)*U).__ceil__()
        for h in range(h_min+(1-h_min)%E,h_max,E):
            if h%r == 0:
                continue
            w = j*u+2*h
            if gcd(u*(u*u+w*w),q*p)>1:
                continue
            if (u*u+w*w+(6 if branch else -6))%p==0:
                continue
            def field(Q):
                return Q,u,(Q*w-6)*pow(u,-1,p)%p,w
            root = [Q for Q in range(p) if on_line(field(Q),branch,p)]
            if len(root)!=1 or root[0]==0:
                continue
            step = E*U
            Q0 = (3+u)*pow(h,-1,step)%step
            Q0 = crt(Q0,step,root[0],p)
            step *= p
            return r,h,u,w,Q0,step
    raise AssertionError("partner fibres exhausted")

def support(row, start):
    Q,u,_,_ = row
    A = Q*Q+u*u
    return (LO <= start <= HI
            and A+F(36,A)-12+H <= start
            and disk_count(row,0,start+H)-disk_count(row,0,start)==1)


def choose_partner(phase,j,branch,p,opposite,target):
    r,h,u,w,Q0,step = packet_setup(j,branch,p)
    def row(n):
        Q = Q0+step*n
        z,rem = divmod(Q*w-6,u)
        assert rem==0
        return Q,u,z,w
    end = previous_index(lambda n: sq(legs(row(n))[0]),target)
    for k in range(5*max(Q1,opposite)):
        v = row(end-k)
        if all(v[0]%q and private(v,q) for q in (Q1,opposite)):
            _,_,m,weight = check(v,p,branch,phase)
            assert on_line(v,branch,p)
            return v,m,weight
    raise AssertionError("partner progression exhausted")


def psi(v,p,tau,delta):
    a,b = v
    N = a*a+b*b
    if N%p==0 or (N+24-2*delta)%p==0:
        return 0
    return chi(a+tau*omega(p)*b,p)

def local_gram(p,delta):
    omega_p = omega(p)
    two = [0,0]
    both = 0
    counts = [0]*p
    for a in range(p):
        for b in range(p):
            u,v=psi((a,b),p,1,delta),psi((a,b),p,-1,delta)
            two[0]+=u
            two[1]+=v
            both+=u*v
            if u:
                counts[(a+omega_p*b)%p]+=1
    assert two==[0,0] and counts==[0]+[p-2]*(p-1)
    assert both==-(p-1)*chi(2*delta-24,p) and both!=0

def source(phase,j,partners,delta=0,shared=None):
    q=Q1
    c,d=2,123547
    t={270:33326368,100:12324458}[j]
    root=next(u for u in range(q)
              if on_line(field_row(c,d,t,u,q),delta,q))
    base=crt(656,1080,-6*pow(t,-1,d)%d,d)
    base=crt(base,1080*d,root,q)
    step=1080*d*q
    if shared:
        up=-d*pow(c,-1,shared)%shared
        base=crt(base,step,up,shared)
        step*=shared
    def row(n):
        return row_at(c,d,t,base+step*n)
    end=previous_index(lambda n: sq(legs(row(n))[0]),X//2)
    for k in range(2*max(partners)):
        v=row(end-k)
        if all(private(v,p) and bool(v[0]%p)==(p!=shared) for p in partners):
            _,_,m,wt=check(v,q,delta,phase)
            assert on_line(v,delta,q)
            return v,m,wt
    raise AssertionError("source progression exhausted")

def residue_column_count(a,b,d,r,s):
    radius=isqrt(b.__floor__())
    def closed_in_column(x,R):
        val=(R-x*x).__floor__()
        if val<0:
            return 0
        y=isqrt(val)
        return (y-s)//d-(-y-1-s)//d
    return sum(closed_in_column(x,b)-closed_in_column(x,a)
               for x in range(-radius+(r+radius)%d,radius+1,d))

def exact_annulus():
    q,p,p2=5,13,17
    omega_q=omega(q)
    modulus=q*p*p2
    for delta in (0,24):
        for offset in (F(0),F(1,7),-F(1,7)):
            a,b=50+delta+offset,85+delta+offset
            radius=isqrt(b.__floor__())
            direct={}
            for x in range(-radius,radius+1):
                for y in range(-radius,radius+1):
                    if a<x*x+y*y<=b and x%q and (y-omega_q*x)%q==0:
                        key=x%modulus,y%modulus
                        direct[key]=direct.get(key,0)+1
            assert direct
            for (r,s),count in direct.items():
                assert residue_column_count(a,b,modulus,r,s)==count
            count_q=sum(residue_column_count(a,b,q,r,omega_q*r%q) for r in range(1,q))
            assert sum(direct.values())==count_q
    assert residue_column_count(F(50),F(85),100,1,7)==0
    assert residue_column_count(F(50),F(85),100,2,9)==1

def eta(source_row,delta):
    v=leg(source_row,delta)
    return chi(-omega(Q1)*v[0],Q1)

def coefficient(j,branch,p,wt,Z):
    v=leg(j,branch)
    c=wt*(support(j,Z)-F(H,HI-LO))
    return c*chi(v[0]+omega(Q1)*v[1],Q1)*chi(omega(p)*v[0],p)

def direct(source_row,j,delta,branch,p,wt,Z):
    d=det(leg(source_row,delta),leg(j,branch))
    return wt*(support(j,Z)-F(H,HI-LO))*chi(d,Q1)*chi(d,p)

def check_real_atoms(row,m):
    assert [support(row,cut) for cut in
            (m-H-F(1,7),m-H,m-F(1,7),m)]==[False,True,True,False]

def native(phase,j_source,j_partner,branch,delta):
    q,p,p2=Q1,73,53
    assert p2**8<2**8*V**5<(2*p2)**8
    i,m,wt=source(phase,j_source,(p,p2),delta)
    j,m1,w1=choose_partner(phase,j_partner,branch,p,p2,m+H//4)
    k,m2,w2=choose_partner(phase,j_partner,branch,p2,p,m+2*H//5)
    assert m<m1<m2<m+H and support(i,m-F(H,3))
    for row,n in ((i,m),(j,m1),(k,m2)):
        check_real_atoms(row,n)
    rows=((j,p,w1),(k,p2,w2))
    v=leg(i,delta)
    for Zp,Zpp in ((m1-H,m2),(m1,m2-H),(m-F(H,3),m-F(H,4))):
        def values(Z):
            b=[coefficient(row,branch,p0,w,Z)*psi(v,p0,1,delta)
               for row,p0,w in rows]
            d=[direct(i,row,delta,branch,p0,w,Z) for row,p0,w in rows]
            assert d==[eta(i,delta)*val for val in b]
            return b,d
        b,x=values(Zp)
        b2,x2=values(Zpp)
        native_off=wt*(x[0]*x2[1]+x[1]*x2[0])
        core=wt*(sum(b)*sum(b2)-sum(u*v for u,v in zip(b,b2)))
        assert native_off==core!=0

def sparse_pivot(phase,j_source,j_partner,branch):
    p,p2=73,53
    i,m,wt=source(phase,j_source,(p,),0,shared=p)
    assert i[0]%p==0 and private(i,p)
    j,m1,w1=choose_partner(phase,j_partner,branch,p,p2,m+H//4)
    expr=eta(i,0)*coefficient(j,branch,p,w1,m1-H)*psi(leg(i,0),p,1,0)
    assert expr==direct(i,j,0,branch,p,w1,m1-H)!=0
    assert expr-expr*(i[0]%p==0)==0
    check_real_atoms(i,m)

def main():
    for p in (53,73):
        for delta in (0,24):
            local_gram(p,delta)
    exact_annulus()
    for phase,j0,j1,branch in ((73,270,370,24),(181,100,540,0)):
        for delta in (0,24):
            native(phase,j0,j1,branch,delta)
        sparse_pivot(phase,j0,j1,branch)
        print(f"phase {phase}: exact mixed starts, branches 0/24, anchors 41/73/53, sparse pivot passed")
    assert 4*F(1,87)<F(1,6)
    print("PASS: fixed Legendre source transfer, private local means, native Brun weights and endpoint atoms")

if __name__=="__main__":
    main()
