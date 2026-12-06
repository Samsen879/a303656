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

def local_arrays(i,prime,source_branch):
    Q,u,z,w = i
    A = Q*Q+u*u
    assert Q%prime and A%prime not in (0,6,prime-6)
    sig = 1 if source_branch==0 else -1
    omega_p = omega(prime)
    def row(n):
        shift = 1080*Q1*n
        return Q,u,z+Q*shift,w+u*shift
    def lin(row0):
        x,y = leg(row0,source_branch)
        return (x+omega_p*y)%prime
    coeffs = [lin(row(n)) for n in range(prime)]
    a = (coeffs[1]-coeffs[0])%prime
    root = (-coeffs[0]*pow(a,-1,prime))%prime
    assert all(v==(coeffs[0]+a*n)%prime for n,v in enumerate(coeffs))
    raw = [chi(x,prime) for x in coeffs]
    kept = [raw[n] if private(row(n),prime) else 0 for n in range(prime)]
    assert sum(raw)==0 and sum(x!=y for x,y in zip(raw,kept))<=4
    a_s = (u-omega_p*Q)%prime
    inv = pow(A,-1,prime)
    hole = -chi(2*omega_p*a_s,prime)*(
        1+chi(1-6*sig*inv,prime)+chi(-6*sig*inv,prime))
    assert sum(kept)==hole and abs(hole) in (1,3)
    return raw,kept,root,chi(a,prime)


def reduced_cyclotomic(coeff,p,p2):
    M = p*p2
    inv2,inv1 = pow(p2,-1,p),pow(p,-1,p2)
    grid = [[0]*p2 for _ in range(p)]
    for h,c in enumerate(coeff):
        grid[h*inv2%p][h*inv1%p2] += c
    return tuple(grid[x][y]-grid[x][-1]-grid[-1][y]+grid[-1][-1]
                 for x in range(p-1) for y in range(p2-1))

def verify_hole_formula(p,p2,holes_p,holes_p2,sizes):
    M = p*p2
    for s,holes in ((p,holes_p),(p2,holes_p2)):
        for t0 in holes:
            for R in set(sizes):
                lhs,rhs = [0]*M,[0]*M
                for d in range(1-R,R):
                    count = R-abs(d)
                    for t in range(t0,M,s):
                        lhs[t*d%M] += count
                    if d%(M//s)==0:
                        rhs[t0*d%M] += count*(M//s)
                assert reduced_cyclotomic(lhs,p,p2)==reduced_cyclotomic(rhs,p,p2)

def fields(M,p,p2):
    found = 0
    for l in range(1,1000):
        P=1+l*M
        if not isprime(P):
            continue
        a=2
        while True:
            g=pow(a,l,P)
            if pow(g,p,P)!=1 and pow(g,p2,P)!=1:
                assert pow(g,M,P)==1
                yield P,g
                found += 1
                break
            a += 1
        if found==2:
            return
    raise AssertionError("primitive test fields not found")

def exact_field_moments(loc,loc2,p,p2,sizes,P,g):
    M=p*p2
    E=[1]
    for _ in range(1,M):
        E.append(E[-1]*g%P)
    assert E[-1]*g%P==1
    gp=[p*x-sum(loc) for x in loc]
    gp2=[p2*x-sum(loc2) for x in loc2]
    digits=[gp[t%p]*gp2[t%p2]%P for t in range(M)]
    def norm_dft(v,s):
        inv=pow(s,-1,P)
        return [inv*sum(x*E[(-h*t*(M//s))%M] for t,x in enumerate(v))%P
                for h in range(s)]
    lp,lp2=norm_dft(gp,p),norm_dft(gp2,p2)
    inv2,inv1=pow(p2,-1,p),pow(p,-1,p2)
    B=[lp[h*inv2%p]*lp2[h*inv1%p2]%P for h in range(M)]
    assert sum(B)%P==digits[0]
    def prefixes(v):
        out=[0]
        for x in v+v:
            out.append((out[-1]+x)%P)
        return out
    left=prefixes(B)
    right=prefixes([B[-h%M] for h in range(M)])
    def packet(offset,R):
        return ((left[offset+R]-left[offset])%P,
                (right[offset+R]-right[offset])%P)
    starts=[]
    offset=0
    for R in sizes:
        starts.append((offset,R))
        offset += R
    assert offset==M
    D=pow(M,-1,P)
    j_energy=0
    diagonal=0
    rem_energy=0
    mean_erased=0
    for a in range(M):
        x,y=packet(a,sizes[0])
        mean_erased+=x
        j_energy+=x*y
        rem_energy+=(digits[0]-x)*(digits[0]-y)
        for offset,R in starts[1:]:
            j,k=packet((a+offset)%M,R)
            diagonal+=j*k
    assert mean_erased%P==digits[0]*sizes[0]%P
    def dirichlet(t,R):
        if not t:
            return R
        return (1-E[t*R%M])*pow((1-E[t])%P,-1,P)%P
    def kernel(R):
        return sum(d*d*dirichlet(t,R)*dirichlet(-t%M,R)
                   for t,d in enumerate(digits))*D**2%P
    by_size={R:kernel(R) for R in set(sizes)}
    assert j_energy*D%P==by_size[sizes[0]]
    assert diagonal*D%P==sum(by_size[R] for R in sizes[1:])%P
    assert rem_energy*D%P==((1-2*sizes[0]*D)*digits[0]**2+by_size[sizes[0]])%P

def centered_positive_mass(rows,norms,weights):
    D=HI-LO
    cuts=sorted({LO,HI,*(m-d for m in norms for d in (0,H))})
    total=F(0)
    for left,right in zip(cuts,cuts[1:]):
        start=F(left+right,2)
        x,y,z=[support(row,start) for row in rows]
        total+=F(right-left,D)*x*abs((y-F(H,D))*(z-F(H,D)))
    assert total>0 and all(wt>0 for wt in weights)
    for row,m in zip(rows,norms):
        assert [support(row,z) for z in
                (m-H-F(1,7),m-H,m-F(1,7),m)]==[False,True,True,False]
    return total*prod(weights)

def fixed_ray_coordinate(top,j,primes):
    c,d=2,123547
    t={270:33326368,100:12324458}[j]
    assert top==row_at(c,d,t,top[1])
    for s in primes:
        theta=omega(s)
        kappa=t*pow(d,-1,s)%s
        scale=1080*Q1
        const=(1+theta*kappa)*pow(scale*theta,-1,s)%s
        residue=6*(-1+theta*c)*pow(d*scale*theta,-1,s)%s
        assert residue
        values=[]
        for u in range(s):
            row=field_row(c,d,t,u,s)
            Q=row[0]
            if (Q+theta*u)%s==0:
                continue
            x,y=leg(row,0)
            actual=(x+theta*y)*pow(scale*(theta*Q-u),-1,s)%s
            assert actual==(const+residue*pow(Q+theta*u,-1,s))%s
            values.append(actual)
        assert len(values)==len(set(values))==s-1 and const not in values

def run(phase,j_source,j_partner,branch):
    q,p,p2 = Q1,73,53
    assert p2**8 < 2**8*V**5 < (2*p2)**8
    i,m0,w0 = choose_source(phase,j_source,(p,p2))
    j,m1,w1 = choose_partner(phase,j_partner,branch,p,p2,m0+H//4)
    k,m2,w2 = choose_partner(phase,j_partner,branch,p2,p,m0+2*H//5)
    assert m0<m1<m2<m0+H
    vi,vj,vk = leg(i,0),leg(j,branch),leg(k,branch)
    d1,d2 = det(vi,vj),det(vi,vk)
    actual = chi(d1,q)*chi(d1,p)*chi(d2,q)*chi(d2,p2)
    common = chi((vj[0]+omega(q)*vj[1])*(vk[0]+omega(q)*vk[1]),q)
    c = common * chi(omega(p)*vj[0],p) * chi(omega(p2)*vk[0],p2)
    fixed_ray_coordinate(i,j_source,(p,p2))
    data,data2 = local_arrays(i,p,0),local_arrays(i,p2,0)
    loc,loc2 = data[1],data2[1]
    assert actual==c*loc[0]*loc2[0] and actual in (-1,1)
    p_holes=[t for t,x in enumerate(loc) if not x]
    p2_holes=[t for t,x in enumerate(loc2) if not x]
    M=p*p2
    R=isqrt(M)
    while (R+1)**24<=M**13:
        R += 1
    full,extra=divmod(M,R)
    sizes=[R]*full+([extra] if extra else [])
    assert R>isqrt(M) and len(p_holes)<=4 and len(p2_holes)<=4
    verify_hole_formula(p,p2,p_holes,p2_holes,sizes)
    tests=0
    for P,g in fields(M,p,p2):
        exact_field_moments(loc,loc2,p,p2,sizes,P,g)
        tests+=1
    assert tests==2
    Zp,Zp2=F(sum(loc),p),F(sum(loc2),p2)
    kept=F(M-R,M)
    rr=F(sum(Ri**2 for Ri in sizes[1:]),M*M)
    hole_mass=len(p_holes)*(kept/p+rr)+len(p2_holes)*(kept/p2+rr)
    diag_lower=(kept-hole_mass)*(1-abs(Zp))**2*(1-abs(Zp2))**2
    rem_lower=(1-F(2*R,M))*((loc[0]-Zp)*(loc2[0]-Zp2))**2
    mass=centered_positive_mass((i,j,k),(m0,m1,m2),(w0,w1,w2))
    assert mass*diag_lower>mass/2 and mass*rem_lower>4*mass/5
    print(f"phase {phase} anchors {q}/{p}/{p2}: {len(sizes)} packets, "
          f"largest {R}, diagonal > 1/2 and remainder > 4/5 of centered test mass")

def main():
    run(73,270,370,24)
    run(181,100,540,0)
    print("PASS: true weights and atoms, symbolic hole law, native injective shift, common-origin second moments")

if __name__=="__main__":
    main()
