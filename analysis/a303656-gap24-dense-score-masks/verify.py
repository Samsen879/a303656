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


def choose_source(phase,j,partners):
    q = Q1
    c,d = 2,123547
    t = {270:33326368,100:12324458}[j]
    root = next(u for u in range(q)
                if on_line(field_row(c,d,t,u,q),0,q))
    base = crt(656,1080,-6*pow(t,-1,d)%d,d)
    base = crt(base,1080*d,root,q)
    step = 1080*d*q
    def row(n):
        return row_at(c,d,t,base+step*n)
    i = previous_index(lambda n: sq(legs(row(n))[0]),X//2)
    for k in range(2*max(partners)):
        v = row(i-k)
        Q,u,_,_ = v
        A = Q*Q+u*u
        if all(Q%p and private(v,p) and A%p not in (0,6,p-6) for p in partners):
            _,_,m,weight = check(v,q,0,phase)
            assert on_line(v,0,q)
            return v,m,weight
    raise AssertionError("source progression exhausted")


def choose_signed_partner(phase,j,branch,p,opposite,source_row,target,wanted):
    r,h,u,w,Q0,step=packet_setup(j,branch,p)
    vi=leg(source_row,0)
    assert private(source_row,p)
    def row(n):
        Q=Q0+step*n
        z,rem=divmod(Q*w-6,u)
        assert rem==0
        return Q,u,z,w
    end=previous_index(lambda n:sq(legs(row(n))[0]),target)
    for k in range(5*max(Q1,opposite)):
        v=row(end-k)
        if not all(v[0]%s and private(v,s) for s in (Q1,opposite)):
            continue
        dj=det(vi,leg(v,branch))
        sign=chi(dj,Q1)*chi(dj,p)
        if sign!=wanted:
            continue
        _,_,m,weight=check(v,p,branch,phase)
        assert on_line(v,branch,p) and 0<=target-m<H//1000
        return v,m,weight,sign
    raise AssertionError("signed partner progression exhausted")

def cyclic_membership(value,left,right,min_score,max_score,N):
    assert min_score<=value<=max_score and max_score-min_score<N
    start,end=max(left,min_score),min(right,max_score)
    if end<start:
        return False
    return (value-start)%N<=end-start

def centered(row,Z,weight):
    return weight*(support(row,Z)-F(H,HI-LO))

def exact_weighted_fourier(source,j_choices,k_choices,starts):
    row,m,weight=source
    Z0,Z1,Z2=starts
    lead=weight*support(row,Z0)
    raw_sum=F(0)
    mask_plus=F(0)
    absolute_sum=F(0)
    # Polynomial in a primitive 101st root of unity. Scores below use
    # genuine integer keys of the same native rows, with no float error.
    N=101
    coeff=[F(0)]*N
    loAll=min(b[1]+d[1]-2*m for b in j_choices for d in k_choices)
    hiAll=max(b[1]+d[1]-2*m for b in j_choices for d in k_choices)
    rawmod=1<<(hiAll-loAll).bit_length()
    for v,n,w,s in j_choices:
        for v2,n2,w2,s2 in k_choices:
            score=n+n2-2*m
            raw=abs(score)<=H//4
            assert raw==cyclic_membership(score,-(H//4),H//4,loAll,hiAll,rawmod)
            assert cyclic_membership(score,score,score,loAll,hiAll,rawmod)
            assert not cyclic_membership(score,score+1,score+1,loAll,hiAll,rawmod)
            k1=(20*(n-m))//H
            k2=(20*(n2-m))//H
            a=0
            coarse=a+k1+k2
            assert raw==(-5<=coarse<=5)
            inner=lead*centered(v,Z1,w)*centered(v2,Z2,w2)
            term=inner*s*s2
            if raw:
                raw_sum+=term
                absolute_sum+=inner
                if s*s2==1:
                    mask_plus+=term
            for h in range(N):
                for r in range(-5,6):
                    idx=(h*a+h*k1+h*k2-h*r)%N
                    coeff[idx]+=term
    assert all(coeff[0]-coeff[e]==N*raw_sum for e in range(1,N))
    assert mask_plus==(absolute_sum+raw_sum)/2
    return raw_sum,mask_plus,absolute_sum

def check_atoms(row,m):
    assert [support(row,z) for z in
            (m-H-F(1,7),m-H,m-F(1,7),m)]==[False,True,True,False]

def run(phase,j_source,j_partner,branch):
    q,p,p2=Q1,73,53
    assert p2**8<2**8*V**5<(2*p2)**8
    i,m0,w0=choose_source(phase,j_source,(p,p2))
    targets=(m0-19*H//100,m0+21*H//100)
    js=[choose_signed_partner(phase,j_partner,branch,p,p2,i,target,sign)
        for target,sign in zip(targets,(1,-1))]
    ks=[choose_signed_partner(phase,j_partner,branch,p2,p,i,target,1)
        for target in targets]
    raw=[[int(abs(j[1]+k[1]-2*m0)<=H//4) for k in ks] for j in js]
    assert raw==[[0,1],[1,0]]
    assert raw[0][0]*raw[1][1]-raw[0][1]*raw[1][0]==-1
    check_atoms(i,m0)
    for row,m,_,_ in js+ks:
        check_atoms(row,m)
    start=m0-F(H,2)
    starts=tuple(start+F(n,7) for n in (1,2,3))
    assert all(support(row,z) for row in [i]+[v[0] for v in js+ks] for z in starts)
    _,positive,total=exact_weighted_fourier((i,m0,w0),js,ks,starts)
    assert 0<positive<total
    boundary=(m0-H,js[0][1]-H,ks[1][1])
    exact_weighted_fourier((i,m0,w0),js,ks,boundary)
    print(f"phase {phase} anchors {q}/{p}/{p2}: native strip rank 2, "
          "sign selection strict, two separate endpoint controls")

def main():
    run(73,270,370,24)
    run(181,100,540,0)
    print("PASS: coupled native score mask, symbolic Fourier transfer, true centered weights and real atoms")

if __name__=="__main__":
    main()
