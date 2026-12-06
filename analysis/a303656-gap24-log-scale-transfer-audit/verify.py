from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

V = 337
X, H = V**600, V**400
Q1, Q2 = 41, 73
BETA, ANCHOR_EXPONENT = F(1, 600), F(1, 960)
assert BETA/2 < ANCHOR_EXPONENT < BETA < F(1, 87)
assert X == V**BETA.denominator and 600*ANCHOR_EXPONENT == F(5, 8)
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % d for d in range(2,isqrt(p)+1))]
DYAD = [q for q in PRIMES if V**5 <= q**8 < 2**8*V**5]
assert DYAD == [41, 53, 61, 73] and {Q1, Q2} <= set(DYAD)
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



LO,HI=F(X-V**507,2),F(X+V**507,2)


def native_row(k,j):
    Q,u=11+216*k,8+216*k
    return Q,u,2+j*Q,2+j*u

def first_norm(row):
    Q,u,z,w=row
    return (Q-w)**2+(u+z)**2

def previous_index(f,end):
    lo,hi=0,1
    assert f(0)<end
    while f(hi)<=end:
        hi*=2
    while hi-lo>1:
        m=(lo+hi)//2
        if f(m)<=end:
            lo=m
        else:
            hi=m
    return lo

def choose(phase,r,q,target):
    return choose_with_anchors(phase, r, (q,), target)[0]


def choose_with_anchors(phase, r, anchors, target):
    j={(73,0):154,(73,1):162,(73,3):270,
       (181,0):216,(181,1):108,(181,3):100}[phase,r]
    u0, step = 3, 5
    for q in anchors:
        root = next(
            k for k in range(q)
            if first_norm(native_row(k, j)) * (first_norm(native_row(k, j)) + 24) % q == 0
        )
        u0 = crt(u0, step, root, q)
        step *= q
    n = previous_index(lambda ix: first_norm(native_row(u0 + step*ix, j)), target)
    row = native_row(u0 + step*n, j)
    Q,u,z,w=row
    A=Q*Q+u*u
    m=first_norm(row)
    assert gcd(Q,u)==1 and Q*w-u*z==6
    assert (Q%1080,u%1080,m%216,m%5)==(659,656,phase,r)
    assert X//10**6<A<X//1000 and (Q+w)**2+(u-z)**2==m+24
    assert all(m*(m+24)%q == 0 for q in anchors) and 0<=target-m<H//100
    assert A+F(36,A)-12+H<LO
    return [(row, m, optional_weight(Q, u, q)) for q in anchors]

def shared_gate(phase,q,shared):
    k0=(V**300//100-11)//216
    residue=crt(3,5,-11*pow(216,-1,q)%q,q)
    k=k0+(residue-k0)%(5*q)+(0 if shared else 5)
    Q,u,_,_=native_row(k,0)
    A=Q*Q+u*u
    assert bool(Q%q==0)==shared and X//10**6<A<X//1000
    P=1080*q
    a,b=Q%P,u%P
    def mmod(j):
        return ((a-2-j*b)**2+(b+2+j*a)**2)%P
    C=sum(mmod(j)%216==phase for j in range(216))
    anchor=sum(mmod(j)*(mmod(j)+24)%q==0 for j in range(q))
    formula=4-2*(A%q==0)-((A-6)%q==0)-((A+6)%q==0)
    assert C>0 and anchor==formula
    hist={0:0,1:0,3:0}
    example=None
    for j in range(P):
        m=mmod(j)
        if m%216==phase and m*(m+24)%q==0:
            hist[m%5]+=1
            example=j
    assert hist=={r:C*anchor*n for r,n in ((0,2),(1,2),(3,1))}
    assert example is not None
    if shared:
        _,_,z,w=native_row(k,example)
        z0,w0=z%1080,w%q
        assert set((2+j*Q)%q for j in range(q))=={2}
        assert len({(2+j*u)%q for j in range(q)})==q
        M=q*Q
        zprime=(z-z0)//1080
        rhs=pow(1080,-1,M)*((Q*w0-6)*pow(u,-1,M)-z0)%M
        assert zprime%M==rhs and gcd(Q*w0-6,M)==gcd(6,M)

def real_atom_and_fubini(phase):
    data=[]
    for r in (0,1,3):
        data += [choose(phase,r,41,LO+H//2),
                 choose(phase,r,73,X//2),
                 choose(phase,r,41,HI+H//2)]
    # The actual interval is shorter than the previous power threshold.
    assert HI-LO==V**507 and (HI-LO)**20<X**17
    clipped=[max(F(0),min(HI,m)-max(LO,m-H)) for _,m,_ in data]
    assert sum(0<t<H for t in clipped)==6 and sum(t==H for t in clipped)==3
    cuts=sorted({F(0),F(H),*(a for _,m,_ in data
                             for a in (m-LO,m-HI) if 0<a<H)})
    for power in (1,2):
        direct=sum(length*wt**power for (_,_,wt),length in zip(data,clipped))
        shifted=F(0)
        for lo,hi in zip(cuts,cuts[1:]):
            s=(lo+hi)/2
            shifted+=(hi-lo)*sum(wt**power for _,m,wt in data if LO+s<m<=HI+s)
        assert direct==shifted and direct>0
    for row,m,_ in data[1::3]:
        Q,u,_,_=row
        A=Q*Q+u*u
        def active(Z):
            return (LO<=Z<=HI and A+F(36,A)-12+H<=Z
                    and disk_count(row,0,Z+H)-disk_count(row,0,Z)==1)
        assert [active(z) for z in (m-H-F(1,7),m-H,m-F(1,7),m)]==[
            False,True,True,False]

def divisor_budget():
    N=4096
    T=[0]*(N+1)
    for d in range(1,N+1):
        for n in range(d,N+1,d):
            T[n]+=1
    d4=[0]*(N+1)
    for d in range(1,N+1):
        for n in range(d,N+1,d):
            d4[n]+=T[d]*T[n//d]
    assert all(T[n]**2<=d4[n] for n in range(1,N+1))
    for q in (41,73):
        assert sum(T[Q]**2 for Q in range(q,N+1,q))<=4*sum(T[n]**2 for n in range(1,N//q+1))
        K=isqrt((V**100)//q)+1
        assert q*(K-1)**2<V**100<=q*K*K and q*K*K<4*V**100

def balanced_logs():
    exponent_pairs = ((F(22, 3), F(28, 3)), (F(37, 3), F(46, 3)))
    for k, (aggregate, threshold) in enumerate(exponent_pairs, 1):
        k_log = -F(9*k + 5, 3)
        affine_log = 8*k + 5 + k_log
        strip_log = -k - 2*k_log
        assert affine_log == strip_log == F(15*k + 10, 3)
        assert affine_log - 1 == aggregate
        assert aggregate + k + 1 == threshold

        # Test the ceiling and both balanced error ratios over an exact cube L.
        t, q = 13, 41
        k0_sq = F(V**100, q*t**(2*(9*k + 5)))
        K = isqrt(k0_sq.numerator // k0_sq.denominator)
        K += K*K < k0_sq
        assert (K-1)**2 < k0_sq <= K*K <= 4*k0_sq
        affine_ratio_sq = K*K / k0_sq
        strip_ratio = k0_sq / (K*K)
        assert 1 <= affine_ratio_sq <= 4 and F(1, 4) <= strip_ratio <= 1
        assert affine_ratio_sq * strip_ratio == 1
    assert exponent_pairs[0][0] - exponent_pairs[1][1] == -8
    assert exponent_pairs[1][0] - exponent_pairs[1][1] == -3
    # For every permitted b, the rounded partition still grows by a power.
    assert F(1, 12) - F(1, 174) > 0


def strip_expansion():
    # Restrict the product to four split primes to keep the exact check small.
    # The tested tops use the actual classes modulo 1080.
    primes = (5, 13, 17, 29)
    for Q in (659 + 1080*151, 659 + 1080*163):
        u_values = [u for u in range(656, Q, 1080) if gcd(Q, u) == 1]

        def exception(u):
            a = Q*Q + u*u
            return a*(a-6)*(a+6)

        roots = {p: sum(exception(u) % p == 0 for u in range(p)) for p in primes}
        assert all(0 <= count <= 6 for count in roots.values())
        for p in primes:
            deficits = (2*(a % p == 0) + ((a-6) % p == 0) + ((a+6) % p == 0)
                        for a in (Q*Q + u*u for u in range(p)))
            assert sum(value**2 for value in deficits) <= 12
        divisor_counts = {1: len(u_values)}
        for p in primes:
            divisor_counts.update({
                d*p: sum(exception(u) % (d*p) == 0 for u in u_values)
                for d in tuple(divisor_counts)
            })
        for power in (1, 2):
            c = {p: F(p, p-2)**power - 1 for p in primes}
            direct = sum(prod(F(p, p-2)**power for p in primes if exception(u) % p == 0)
                         for u in u_values)
            expanded = sum(count*prod(c[p] for p in primes if d % p == 0)
                           for d, count in divisor_counts.items())
            assert direct == expanded > len(u_values)
            for d, count in divisor_counts.items():
                shared_part = gcd(d, 1080)
                period = d // shared_part
                classes = prod(roots[p] for p in primes if period % p == 0)
                if exception(656) % shared_part:
                    classes = 0
                native_length = len(range(656, Q, 1080))
                assert count <= classes * ((native_length + period - 1)//period)


def interval_tiles(phase):
    left = choose(phase, 0, Q1, X//2)
    U = left[1]
    labels = choose_with_anchors(phase, 0, (Q1, Q2), U + 19*H//10)
    last = choose(phase, 0, Q1, U + 7*H//3)
    T = last[1]
    V_cut = T + 24
    extra = choose(phase, 0, Q2, T+H//4)
    assert 2*H < T-U < 3*H and T < extra[1] < U+3*H

    # The true right-aligned cover ends at T, while a full forward tile leaks.
    tiles = [(U, U+H), (U+H, U+2*H), (T-H,T)]
    data = [left, *labels, last, extra]
    admit = lambda m, end: U < m and m + 24 <= end
    assert [admit(m, V_cut) for _, m, _ in data] == [False, True, True, True, False]
    assert not admit(T, V_cut-F(1, 7)) and T < V_cut-F(1, 7)
    assert U+2*H < extra[1] <= U+3*H
    assert all(a >= U and b <= T and b-a == H for a,b in tiles)

    weights_by_norm = defaultdict(F)
    members = [0]*len(data)
    for i, (_, m, weight) in enumerate(data):
        for a,b in tiles:
            members[i] += a < m <= b
        if admit(m, V_cut):
            weights_by_norm[m] += weight
    assert members == [0, 2, 2, 1, 0]
    assert len(weights_by_norm) == 2 and labels[0][1] == labels[1][1]
    first_mass = sum(weights_by_norm.values())
    true_square = sum(weight**2 for weight in weights_by_norm.values())
    assert first_mass**2 <= len(weights_by_norm)*true_square
    assert true_square > sum(w*w for _,m,w in data if admit(m, V_cut))
    tile_squares = sum(sum(w*w for m,w in weights_by_norm.items() if a < m <= b)
                       for a,b in tiles)
    assert true_square < tile_squares < 2*true_square


def main():
    balanced_logs()
    divisor_budget()
    strip_expansion()
    print("balanced logs: aggregate 22/3 and 37/3; transfers 28/3 and 46/3")
    print("positive strip: original degree-six congruences, exact first and square product expansions")
    for phase in (73, 181):
        for q in (Q1, Q2):
            shared_gate(phase, q, False)
            shared_gate(phase, q, True)
        interval_tiles(phase)
        real_atom_and_fubini(phase)
        print(f"phase {phase}: actual companion digit, trimmed tile and duplicate anchors; "
              "exact first and square Fubini")
    print("PASS")


if __name__ == "__main__":
    main()
