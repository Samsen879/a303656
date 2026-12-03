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

def support(row, start):
    Q,u,_,_ = row
    A = Q*Q+u*u
    return (LO <= start <= HI
            and A+F(36,A)-12+H <= start
            and disk_count(row,0,start+H)-disk_count(row,0,start)==1)



def full_shared_row(phase,c,j,own,branch,target):
    E=1080
    primes=(41,73,53)
    start=40_000_000_000
    sig=1 if branch==0 else -1
    for d in range(start+(659-656*c-start)%E,start+100_000,E):
        if not isprime(d):
            continue
        residues={}
        for s in primes:
            uq=-d*pow(c,-1,s)%s
            if uq*uq%s in (0,6,s-6):
                break
            cond=on_line if s==own else None
            for t0 in range(s):
                local=field_row(c,d,t0,uq,s)
                assert local[0]==0
                if (cond(local,branch,s) if cond else private(local,s)):
                    residues[s]=(uq,t0)
                    break
            else:
                break
        if len(residues)!=len(primes):
            continue
        t,period=(d*j+2-2*c)%E,E
        for s in primes:
            t=crt(t,period,residues[s][1],s)
            period*=s
        center=(4*j-1)*d//4
        t+=period*((center-t)//period)
        assert abs(F(t,d)-(j-F(1,4)))<F(1,100) and gcd(t,d)==1
        u,step=crt(656,E,-6*pow(t,-1,d)%d,d),E*d
        for s in primes:
            u=crt(u,step,residues[s][0],s)
            step*=s
        def row(n):
            return row_at(c,d,t,u+step*n)
        end=previous_index(lambda n:sq(legs(row(n))[0]),target)
        v=row(end)
        _,_,m,weight=check(v,own,branch,phase)
        assert on_line(v,branch,own)
        assert all(v[0]%s==0 for s in primes)
        assert all(private(v,s) for s in primes if s!=own)
        assert all(v[1]%s for s in primes)
        assert m<=target and target-m<H//100
        return v,m,weight
    raise AssertionError("shared-pivot rays exhausted")

def coordinate_free_kernel(i,q,s,branch):
    Q,u,z,w=i
    E=1080
    sig=1 if branch==0 else -1
    omega_s=omega(s)
    def row(n):
        return Q,u,z+E*q*n*Q,w+E*q*n*u
    def a_line(v):
        x,y=leg(v,branch)
        return (x+omega_s*y)%s
    points=[row(n) for n in range(s)]
    assert all(on_line(v,branch,q) for v in points)
    assert {v[2]%s for v in points}=={z%s}
    assert len({v[3]%s for v in points})==s
    coeff=[a_line(v) for v in points]
    slope=E*q*sig*(omega_s*Q-u)%s
    assert slope and all(x==(coeff[0]+slope*n)%s for n,x in enumerate(coeff))
    root=-coeff[0]*pow(slope,-1,s)%s
    raw=[chi(x,s) for x in coeff]
    kept=[raw[n] if private(v,s) else 0 for n,v in enumerate(points)]
    assert sum(x!=y for x,y in zip(raw,kept))<=4
    A=(Q*Q+u*u)%s
    assert A not in (0,6,s-6)
    inv=pow(A,-1,s)
    expected=-chi(2*(Q+omega_s*u),s)*(
        1+chi(1-6*sig*inv,s)+chi(-6*sig*inv,s))
    assert sum(kept)==expected and abs(expected) in (1,3)
    return raw,kept,root,chi(slope,s)

def exact_pair_and_profiles(i,j,k,m0,m1,m2,w0,w1,w2,di,dj,dk):
    q,p,p2=41,73,53
    vi,vj,vk=leg(i,di),leg(j,dj),leg(k,dk)
    first,second=det(vi,vj),det(vi,vk)
    actual1,actual2=chi(first,q)*chi(first,p),chi(second,q)*chi(second,p2)
    prefix=chi(-omega(q)*vi[0],q)
    x1=chi(vj[0]+omega(q)*vj[1],q)*chi(omega(p)*vj[0],p)
    x2=chi(vk[0]+omega(q)*vk[1],q)*chi(omega(p2)*vk[0],p2)
    l1=chi(vi[0]+omega(p)*vi[1],p)
    l2=chi(vi[0]+omega(p2)*vi[1],p2)
    assert (actual1,actual2)==(prefix*x1*l1,prefix*x2*l2)
    assert actual1 in (-1,1) and actual2 in (-1,1)
    assert all({r[0]%s for r in (i,j,k)}=={0} for s in (q,p,p2))
    D=HI-LO
    def centered(row,Z,weight):
        return weight*(support(row,Z)-F(H,D))
    for Z,A,B in ((m0-H,m1-H,m2),(m0,m1,m2-H),(m0-F(H,3),m1-H,m2-H)):
        left=w0*support(i,Z)*actual1*actual2*(
            centered(j,A,w1)*centered(k,B,w2)+centered(k,A,w2)*centered(j,B,w1))
        b1,b2=x1*l1*centered(j,A,w1),x2*l2*centered(k,A,w2)
        d1,d2=x1*l1*centered(j,B,w1),x2*l2*centered(k,B,w2)
        right=w0*support(i,Z)*((b1+b2)*(d1+d2)-b1*d1-b2*d2)
        assert left==right
        if Z==m0:
            assert left==0
        else:
            assert left
    for row,m in ((i,m0),(j,m1),(k,m2)):
        assert [support(row,y) for y in (m-H-F(1,7),m-H,m-F(1,7),m)]==[
            False,True,True,False]

def slope_zero_control():
    # A finite determinant-six class in which a split slope is zero.
    for s in (41,53,73):
        theta=omega(s)
        Q,u,z,w=1,theta,0,6
        for branch in (0,24):
            sig=1 if branch==0 else -1
            vals=[]
            for n in range(s):
                x,y=leg((Q,u,z+n*Q,w+n*u),branch)
                vals.append((x+theta*y)%s)
            assert set(vals)=={-6*sig%s}

def phase_control(phase,js,jp,di):
    q,p,p2=41,73,53
    dj=24 if phase==73 else 0
    dk=24-dj
    i,m0,w0=full_shared_row(phase,2,js,q,di,X//2)
    j,m1,w1=full_shared_row(phase,5,jp,p,dj,m0+H//4)
    k,m2,w2=full_shared_row(phase,5,jp,p2,dk,m0+2*H//5)
    assert m0<m1<m2<m0+H
    E=1080
    Q,u,z,w=i
    qroots=[t for t in range(q)
            if on_line((Q,u,z+E*t*Q,w+E*t*u),di,q)]
    assert qroots==[0]
    raw,a,r,c=coordinate_free_kernel(i,q,p,di)
    raw2,b,r2,c2=coordinate_free_kernel(i,q,p2,di)
    M=p*p2
    n0=crt(r,p,r2,p2)
    for n in range(M):
        assert raw[n%p]*raw2[n%p2]==c*c2*chi(n-n0,p)*chi(n-n0,p2)
    assert sum(a[n%p]*b[n%p2] for n in range(M))==sum(a)*sum(b)
    exact_pair_and_profiles(i,j,k,m0,m1,m2,w0,w1,w2,di,dj,dk)
    print(f"phase {phase} source branch {di}: all pivots shared by 41/73/53, "
          f"complete private sums {sum(a):+d}/{sum(b):+d}")

def main():
    slope_zero_control()
    for phase,js,jp in ((73,270,370),(181,100,540)):
        for branch in (0,24):
            phase_control(phase,js,jp,branch)
    assert 4*F(1,87)<F(1,6)
    print("PASS: all-pivot native triples, coordinate-free CRT, true weights, and three real starts")

if __name__=="__main__":
    main()
