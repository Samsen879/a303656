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

def source(phase,j):
    q,p = Q1,Q2
    c,d = 2,123547
    t = {270:33326368,100:12324458}[j]
    root = next(u for u in range(q)
                if on_line(field_row(c,d,t,u,q),0,q))
    base = crt(656,1080,-6*pow(t,-1,d)%d,d)
    base = crt(base,1080*d,root,q)
    step = 1080*d*q
    def row(n):
        return row_at(c,d,t,base+step*n)
    i = previous_index(lambda n: sq(legs(row(n))[0]), X//2)
    for k in range(p):
        r = row(i-k)
        if r[0]%p and private(r,p):
            _,_,m,weight = check(r,q,0,phase)
            assert on_line(r,0,q)
            return r,m,weight
    raise AssertionError("source progression exhausted")

def support(row, start):
    Q,u,_,_ = row
    A = Q*Q+u*u
    return (LO <= start <= HI
            and A+F(36,A)-12+H <= start
            and disk_count(row,0,start+H)-disk_count(row,0,start)==1)


def exceptional_setup(j,branch):
    q,p = Q1,Q2
    E = 1080
    phase_sign = 1 if branch==0 else -1
    for r in range(500000+(41-500000)%E, 1000000, E):
        if not isprime(r):
            continue
        u = 16*r
        U = u//2
        residue = (phase_sign*omega(q)-j)*u*pow(2,-1,q)%q
        h0 = crt(1,E,residue,q)
        h_min = (-F(26,100)*U).__floor__()+1
        h_max = (-F(24,100)*U).__ceil__()
        for h in range(h_min+(h0-h_min)%(E*q),h_max,E*q):
            if h%r == 0:
                continue
            w = j*u+2*h
            if not (u*(u*u+w*w))%p:
                continue
            if (u*u+w*w+(6 if branch else -6))%p==0:
                continue
            def field(Q):
                return Q,u,(Q*w-6)*pow(u,-1,p)%p,w
            roots = [Q for Q in range(p) if on_line(field(Q),branch,p)]
            if len(roots)!=1 or roots[0]==0:
                continue
            step = E*U
            Q0 = (3+u)*pow(h,-1,step)%step
            Q0 = crt(Q0,step,roots[0],p)
            return r,h,u,w,Q0,step*p
    raise AssertionError("exceptional fibres exhausted")

def centered_energy(m0,first_weight,entries):
    # All actual support intervals are internal to LO,HI in these controls.
    D = HI-LO
    coeffs = [wt*sign for m,wt,sign in entries]
    average = F(H,D)*sum(coeffs)
    a,b = m0-H,m0
    cuts = {a,b}
    for m,_,_ in entries:
        cuts.update(t for t in (m-H,m) if a<t<b)
    cuts = sorted(cuts)
    exact = F(0)
    for left,right in zip(cuts,cuts[1:]):
        cut = F(left+right,2)
        mass = sum(term for (m,_,_),term in zip(entries,coeffs)
                   if m-H<=cut<m)
        exact += F(right-left,D)*(mass-average)**2
    def overlap(*m):
        return max(0,H-(max(m)-min(m)))
    expanded = sum(c1*c2*F(overlap(m0,m1,m2),D)
                   for (m1,_,_),c1 in zip(entries,coeffs)
                   for (m2,_,_),c2 in zip(entries,coeffs))
    expanded -= 2*average*sum(c*F(overlap(m0,m),D)
                             for (m,_,_),c in zip(entries,coeffs))
    expanded += F(H,D)*average**2
    assert first_weight*exact==first_weight*expanded>0

def mul(M,N,mod=None):
    a,b,c,d = M
    g,h,i,j = N
    terms = a*g+b*i,a*h+b*j,c*g+d*i,c*h+d*j
    return tuple(x%mod for x in terms) if mod else terms

def power(e,mod=None):
    M = (3,4,2,3)
    A = 1,0,0,1
    while e:
        if e%2:
            A = mul(A,M,mod)
        M = mul(M,M,mod)
        e //= 2
    return A

def pell_control(row,phase,branch):
    q,p = Q1,Q2
    mod = 1080*q*p
    e = 180*16
    assert power(e,mod)==(1,0,0,1)
    a,b,c,d = power(e)
    assert a*d-b*c==1
    Q,u,z,w = row
    alt_Q,alt_u = a*Q+b*u,c*Q+d*u
    alt_z,alt_w = a*z+b*w,c*z+d*w
    alt = alt_Q,alt_u,alt_z,alt_w
    assert tuple(x%mod for x in alt)==tuple(x%mod for x in row)
    assert gcd(alt_Q,alt_u)==1 and alt_Q*alt_w-alt_u*alt_z==6
    assert 0<alt_u<alt_Q and on_line(alt,branch,p) and private(alt,q)
    A = alt_Q**2+alt_u**2
    m = sq(legs(alt)[0])
    X_alt = 2*m
    H_alt = 1<<(2*X_alt.bit_length()//3)
    assert X_alt>V**87
    assert X_alt//10**6 < A < X_alt//1000
    assert (m%216,m%5)==(phase,3) and sq(legs(alt)[1])==m+24
    start = m-F(H_alt,2)+F(1,7)
    D_alt = 1<<(7*X_alt.bit_length()//8-1)
    J_alt = m-F(D_alt,2),m+F(D_alt,2)
    assert J_alt[0]<m-H_alt<m<J_alt[1]
    a0 = A+F(36,A)-12
    assert a0+H_alt<start<m<start+H_alt
    assert disk_count(alt,0,start+H_alt)-disk_count(alt,0,start)==1
    def active(y):
        return (J_alt[0]<=y<=J_alt[1] and a0+H_alt<=y
                and disk_count(alt,0,y+H_alt)-disk_count(alt,0,y)==1)
    assert [active(y) for y in (m-H_alt-F(1,7),m-H_alt,m-F(1,7),m)]==[
        False,True,True,False]
    wt = optional_weight(alt_Q,alt_u,p)
    assert wt*(1-F(H_alt,D_alt))>wt/2>0
    # Uniform, using |a-sqrt(2)b| >= 1/(2|v|) for every nonzero v=(a,b).
    # For |v| <= X_alt**(1/4), 4*|v|^2*|Q-sqrt(2)u| < u.
    # Thus |v|*|det(v,top)| > u/4 throughout that entire range.
    invariant = Q**2-2*u**2
    assert invariant==alt_Q**2-2*alt_u**2!=0
    assert 4*isqrt(X_alt)*abs(invariant)<alt_Q*alt_u
    large = 100000
    assert (alt_u//4)**6 > large**6*X_alt
    assert (alt_u//4)**24>X_alt**5
    # For longer axes the nonzero integer determinant itself suffices.
    assert X_alt > large**12

def phase_control(phase,j_source,j_partner,branch):
    first,m0,weight0 = source(phase,j_source)
    first_leg = legs(first)[0]
    q,p = Q1,Q2
    r,h,u,w,Q0,step = exceptional_setup(j_partner,branch)
    assert q%4==1 and u%q and (u*u+w*w)%q==0
    def row(n):
        Q = Q0+step*n
        z,rem = divmod(Q*w-6,u)
        assert rem==0
        return Q,u,z,w
    def norm(n):
        return sq(legs(row(n))[0])
    end = previous_index(norm,m0+H//4)
    assert F(H,5)<norm(end-q+1)-m0
    Z = m0-F(H,3)+F(1,7)
    assert support(first,Z)
    signs,coords = set(),set()
    states = []
    pyrays = set()
    for n in range(end-q+1,end+1):
        partner = row(n)
        assert on_line(partner,branch,p)
        assert support(partner,Z)
        partner_leg = leg(partner,branch)
        coords.add((partner_leg[0]+omega(q)*partner_leg[1])%q)
        pyrays.add(partner[0]-5*u)
        if not private(partner,q) or partner[0]%q==0:
            continue
        _,_,m,weight = check(partner,p,branch,phase)
        sign = chi(det(first_leg,partner_leg),q)*chi(det(first_leg,partner_leg),p)
        signs.add(sign)
        assert sign in (-1,1)
        assert [support(partner,cut) for cut in
                (m-H-F(1,7),m-H,m-F(1,7),m)]==[False,True,True,False]
        states.append((m,weight,sign,partner))
    assert len(coords)==len(signs)==1 and len(pyrays)==q
    assert next(iter(coords))!=0 and len(states)>=q-5
    assert abs(sum(s*wt for _,wt,s,_ in states))==sum(wt for _,wt,_,_ in states)
    centered_energy(m0,weight0,[(m,wt,s) for m,wt,s,_ in states[:3]])
    # A genuine positive multi-pivot fibre, followed by the all-axis adverse.
    assert len({(v[1],v[3]) for _,_,_,v in states})==1
    assert len({v[0] for _,_,_,v in states})>=q-5
    pell_control(states[0][-1],phase,branch)
    print(f"phase {phase}, r={r}, h={h}, {len(states)}/{q} private entries, "
          f"single exceptional sign {next(iter(signs)):+d}, Pell obstruction passed")

def main():
    phase_control(73,270,370,24)
    phase_control(181,100,540,0)
    assert F(2,3)<F(17,20)
    print("PASS: true weights, real atoms, reverse-root and adaptive-axis controls")

if __name__=="__main__":
    main()
