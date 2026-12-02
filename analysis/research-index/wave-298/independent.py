"""Independent finite checks of the four Wave 298 proof gates."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod


def upward(x):
    return -(-x.numerator // x.denominator)


def cubic(offset):
    return (11000 * offset**2 + 35600 * offset - 15989,
            40000 * offset**2 - 492800, -640000)


def value(coefs, x):
    a, b, c = coefs
    return ((x + a) * x + b) * x + c


def invariants(e):
    lead = 11*e*e + 36*e - 16
    a, b, c = lead, 22*e+36, 8011-17800*e-5500*e*e
    d, h = -5500*e-8800, 687500*e*e+2200000*e-1000000
    return (12*a*h-3*b*d+c*c,
            72*a*c*h+9*b*c*d-27*a*d*d-27*b*b*h-2*c**3)


def cubic_check():
    # Seven values establish polynomial identities of degree at most six.
    for e in range(-3, 4):
        a, b, c = cubic(e)
        assert invariants(e) == (a*a-3*b, -2*a*a*a+9*a*b-27*c)

    lower = (812631197371, -3224504217296, 1221894193504, 3974918284800,
             1342345691025, 6000380000, 1590050000, 19580000000, 3025000000)

    def norm(e):
        return sum(a * e**k for k, a in enumerate(lower))

    def discriminant(e):
        I, J = invariants(e)
        return (4*I**3-J**2)//27

    for e in range(-4, 5):
        assert 27*64000000*norm(e) == 4*invariants(e)[0]**3-invariants(e)[1]**2

    w = 145136801226917022041956472894336429954
    comparison = 145143196559569287228686761269362984834
    p = 9438893953
    p1_factors = (2, 3, 17, 719, 2011)
    assert all(r % k for r in p1_factors for k in range(2, isqrt(r)+1))
    assert p-1 == 2**7 * prod(p1_factors[1:])
    assert pow(5, p-1, p) == 1
    assert all(gcd(pow(5, (p-1)//r, p)-1, p) == 1 for r in p1_factors)

    abc = cubic(w)
    assert all(value(abc, x) % 17 for x in range(17))
    R = discriminant(w)//(2**12*3**2*5**6*43*p)
    assert discriminant(w) == 2**12*3**2*5**6*43*p*R
    assert gcd(R, 2*3*5*43*p) == 1
    derivative = sum(k*a*w**(k-1) for k, a in enumerate(lower) if k)
    j0 = (-norm(w)//R * pow(derivative, -1, R)) % R
    for j in (-R-1, j0-1, j0, j0+1, 2*R+j0):
        quotient, rem = divmod(norm(w+R*j), R)
        assert rem == 0 and gcd(quotient, R) == gcd(j-j0, R)

    # Compute the lattice multiplication table without factoring g modulo H^2.
    H, A, B = 12000, 3189, 5600
    a, b, c = abc

    def reduce_power(poly):
        poly = list(poly)
        for k in range(len(poly)-1, 2, -1):
            p = poly.pop()
            poly[k-1] -= p*a
            poly[k-2] -= p*b
            poly[k-3] -= p*c
        return poly

    for poly, den in (((0, B, -A, 1), H), ((B*B, -2*A*B, A*A+2*B, -2*A, 1), H*H)):
        z, y, x = [F(t, den) for t in reduce_power(poly)]
        assert all(t.denominator == 1 for t in (z-B*x, y+A*x, H*x))

    r = next(j for j in range(1, 32768, 2) if value(abc, j) % 32768 == 0)
    assert r == 7285
    quad = (a+r)**2 - 4*(b+r*(a+r))
    assert quad % 32768 == 3*4096
    d0, d1 = discriminant(w), discriminant(comparison)
    assert d0 % p**2 and d0 % p == 0
    assert d1 % p**3 and d1 % p**2 == 0
    assert all((x-y) % p == 0 for x, y in zip(abc, cubic(comparison)))
    assert (comparison-w) % 73228000327680 == 0
    x = 325313328335307446770916519039
    unit, rem = divmod(value(cubic(comparison), x), p*p)
    assert rem == 0 and pow(unit, (p-1)//2, p) == 1
    odd = (p-1)//128
    z = pow(5, odd, p)
    t = pow(unit, odd, p)
    j = next(j for j in range(0,128,2) if pow(z,j,p)==t)
    root = pow(unit,(odd+1)//2,p)*pow(z,-j//2,p)%p
    assert root*root%p == unit%p and root
    root += p*(((unit-root*root)//p)*pow(2*root,-1,p)%p)
    assert root*root%(p*p) == unit%(p*p)
    print("literal cubic from quartic invariants, maximal-order inputs, and disjoint comparison lift")


def local_roots():
    for p, bound in ((5, 15), (13, 48), (17, 64), (29, 112)):
        i = next(k for k in range(1, p) if (k*k+1)%p == 0)
        max_sum = 0
        for g in (1, 2, 3, 4, 6, 8, 12, 24):
            n = 24//g
            for a in range(p):
                total = 0
                for b in range(p):
                    if not (a or b):
                        continue
                    # Solve exactly the four linear intersections, then check a direct norm fiber.
                    points = set()
                    for j, sign in product((i, -i), (-1, 1)):
                        y = sign*g*(a+j*b)
                        d = a*j-b
                        if d%p:
                            c = (n-a*y)*pow(d, -1, p)%p
                            points.add((c, (y+j*c)%p))
                        else:
                            assert (n-a*y)%p
                    if b:
                        fiber = [((a*e-n)*pow(b, -1, p)%p, e) for e in range(p)]
                    else:
                        fiber = [(c, n*pow(a, -1, p)%p) for c in range(p)]
                    expected = { (c,e) for c,e in fiber
                                 if ((g*a+e)**2+(g*b-c)**2)*((g*a-e)**2+(g*b+c)**2)%p == 0}
                    assert expected == points
                    assert len(points) <= 4 and ((a*a+b*b)%p != 0 or len(points) == 2)
                    total += len(points)
                max_sum = max(max_sum, total)
        assert max_sum == bound
    print("four split-prime lines reproduce every exact determinant fiber in the control panel")


def independent_shells():
    X, H = 46656, 1296
    starts = (21025, 22190, 22321)
    squares = defaultdict(set)
    clip = starts[-1]+H+24
    for a in range(-isqrt(clip), isqrt(clip)+1):
        for b in range(-isqrt(clip-a*a), isqrt(clip-a*a)+1):
            squares[a*a+b*b].add((a,b))
    all_rows = set()
    ledger = []
    for low in starts:
        phase_counts = []
        for phase in (73, 181):
            rows = set()
            for m in range(low+1+(phase-low-1)%216, low+H+1, 216):
                for (x,y),(u,v) in product(squares[m+24], squares[m]):
                    # The first representation in the original map is of m+24.
                    A, B, C, D = x+u, y+v, v-y, x-u
                    g = gcd(A, B)
                    q = (A*A+B*B)//g**2
                    if not X//32 < q <= X//16 or C*C+D*D > 54**2:
                        continue
                    assert A*D-B*C == 24 and A*A+B*B+C*C+D*D == 4*m+48
                    rows.add((A,B,C,D))
                    if low == 22190:
                        assert not 4*low+48 < A*A+B*B <= 4*(low+H)+48
            all_rows |= rows
            phase_counts.append(len(rows))
        ledger.append(tuple(phase_counts))
    assert ledger == [(16,8), (16,8), (0,0)] and len(all_rows) == 24
    assert {(294,-48,-24,4),(282,-96,12,-4)} <= all_rows

    # Calculate the shell exponents from the frequencies and depths, not output literals.
    d, k, radius = F(29,10000), F(59,500), F(123,1000)
    assert d+k-radius == -F(21,10000)
    assert F(3,4)+2*d+k-1+radius == -F(32,10000)
    assert k-radius == -F(1,200) and 1-d-k > F(2,3)
    r, k = -F(13,100), F(7,50)
    width = max(1+r-k, 1-2*k)
    bottom = max(F(1,2)+r, F(1,2)-k)
    assert (width, bottom) == (F(73,100), F(37,100))
    assert width+bottom-F(1,2) == F(3,5)
    assert F(1,6)+F(4,3)*bottom == F(33,50)
    assert F(2,3)-F(1,200)-F(33,50) == F(1,600)
    print("Gaussian representation pairs: three literal short-row windows and both exponent margins")


def group_panel():
    bound = 2**20
    sieve = [0]*(bound+1)
    primes = []
    for n in range(2, bound+1):
        if not sieve[n]:
            sieve[n] = n
            primes.append(n)
        for p in primes:
            m = n*p
            if m > bound or p > sieve[n]:
                break
            sieve[m] = p

    def factor(n):
        out = Counter()
        while n > 1:
            p = sieve[n]
            out[p] += 1
            n //= p
        return out

    def clock(x,q):
        order = (q-1)//2
        for p in tuple(factor(order))[::-1]:
            while order % p == 0 and pow(x, order//p, q) == 1:
                order //= p
        assert pow(x,order,q)==1 and all(pow(x,order//p,q)!=1 for p in factor(order))
        return order

    panel = []
    for q in primes:
        if q <= 35801 or q % 4 != 3:
            continue
        a, b = clock(9,q), clock(5**18,q)
        panel.append((q,a//gcd(3,a),b))
    assert len(panel) == 39158
    assert pow(9,3,7)==pow(5,18,7)==1 and pow(9,1,7)!=1

    grid = 10**24

    def projected(mode):
        groups = defaultdict(list)
        for q,a,b in panel:
            a, b = factor(a) if mode != 5 else {}, factor(b) if mode != 3 else {}
            r = max((*a,*b), default=1)
            if r>1:
                groups[r].append((a.get(r,0), b.get(r,0), q))
        lo = hi = grid
        for r, rows in sorted(groups.items()):
            states = {(0,0):F(1)}
            for x,y,q in sorted(rows):
                skip = F(q-2,q-1)
                step = defaultdict(F)
                for (i,j), count in states.items():
                    new = max(i,x),max(j,y)
                    step[i,j] += skip*count
                    step[new] += count/((q-1)*r**max(new[0]-i,new[1]-j))
                states = step
            factor_i = sum(states.values())
            lo = (lo*factor_i)//1
            hi = upward(hi*factor_i)
        return lo, hi

    a,b,z = (projected(mode) for mode in (3,5,0))
    assert min(a[0],b[0]) == 870205874354034668973140
    assert z[1] == 870192174495654709341355
    moments = [0]*4
    for q,a,b in panel:
        for i,m in enumerate((1,F(a),F(b),F(1,max(a,b)))):
            moments[i] += upward(F(grid,q-1)*m)
    mass, axis3, axis5, weighted = [F(n,grid) for n in moments]
    M3,M5 = 456556915824311402,101457092405402533
    assert (M3,M5) == ((594*2**62//1000-2)//6, (396*2**62//1000-1)//18)

    def short(A,M):
        return (1+A+A**2/2+A**3/6)/(4*M)
    small = short(axis3,M3)+short(axis5,M5)
    crowded = (weighted+mass/min(M3,M5))*mass**3/24
    assert upward(grid*crowded)==741350529927283
    assert z[1]+3+upward(grid*(small+crowded)) == 870192900079724050336190

    # Test the incidence identity directly on a toy independent option law.
    rates = [F(1,2),F(1,4),F(1,5),F(1,7),F(1,8),F(1,10)]
    costs = [F(1,i) for i in (1,3,4,9,10,11)]
    selections = [t for n in range(7) for t in combinations(range(6),n)]
    weights = lambda S: prod(r if i in S else 1-r for i,r in enumerate(rates))
    invoice = lambda S: sum((sum(costs[i] for i in T)/4 for T in combinations(S,4)), F())
    lhs = sum(weights(S)*invoice(S) for S in selections)
    rhs = sum(prod(rates[i] for i in T)*sum(costs[i] for i in T)/4
              for T in combinations(range(6),4))
    assert lhs == rhs <= sum(rates)**3*sum(map(lambda rz:prod(rz), zip(rates,costs)))/24
    assert all(invoice(S)>=min(costs[i] for i in S) for S in selections if len(S)>=4)

    # Recompute the literal pair collision counts without a label histogram.
    U = tuple(range(0,25,3))
    V = (0,1)
    P = 27,31,43,121
    def collision(m, us):
        labels = tuple((9**u+5**(4+18*v))%m for u,v in product(us,V))
        return F(sum(a==b for a,b in product(labels,repeat=2)),len(labels)**2)
    assert collision(lcm(*P),U)==F(1,18)
    assert prod(collision(m,U) for m in P)==F(93925,57395628)
    assert collision(lcm(*P),U[1:])==F(1,16)
    assert 20*len(panel)+12+80 < 2**62
    print("39158-prime panel, uncompressed group DP, fourfold invoice, and exact transient")


if __name__ == "__main__":
    cubic_check()
    local_roots()
    independent_shells()
    group_panel()
