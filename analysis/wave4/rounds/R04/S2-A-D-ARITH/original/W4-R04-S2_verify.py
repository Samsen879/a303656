#!/usr/bin/env python3
"""Exact certificates for W4-R04-S2. Standard library. Run without -O."""
from fractions import Fraction as F
from math import gcd, isqrt
import argparse
import hashlib
import importlib.util
import time


class Quad:
    """Exact a + b sqrt(3). Multiplication, scaling, and comparisons suffice."""
    def __init__(self, a=0, b=0):
        self.a, self.b = F(a), F(b)

    @staticmethod
    def cast(x):
        return x if isinstance(x, Quad) else Quad(x)

    def __add__(self, x):
        x = self.cast(x)
        return Quad(self.a + x.a, self.b + x.b)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.a, -self.b)

    def __sub__(self, x):
        return self + (-self.cast(x))

    def __rsub__(self, x):
        return self.cast(x) - self

    def __mul__(self, x):
        x = self.cast(x)
        return Quad(self.a*x.a + 3*self.b*x.b, self.a*x.b + self.b*x.a)

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = self.cast(x)
        norm = x.a**2 - 3*x.b**2
        return self * Quad(x.a/norm, -x.b/norm)

    def __rtruediv__(self, x):
        return self.cast(x) / self

    def positive(self):
        a, b = self.a, self.b
        if b == 0:
            return a > 0
        if a == 0:
            return b > 0
        if a*b > 0:
            return a > 0
        return a*a > 3*b*b if a > 0 else 3*b*b > a*a

    def __lt__(self, x):
        return (self.cast(x) - self).positive()

    def __gt__(self, x):
        return (self - self.cast(x)).positive()

    def diagnostic(self):
        return str(self.a) + " + (" + str(self.b) + ")*sqrt(3)"


def mixed_integer(x, y):
    return abs(9**max(x,0) * 25**max(y,0) -
               9**max(-x,0) * 25**max(-y,0))


def mixed_bridge():
    a, b = 1, 0
    for _ in range(18):
        a, b = a-2*b, a+b
    assert (a,b) == (-1633,-13870)
    assert a*a+2*b*b == 3**18
    values = tuple(gcd(mixed_integer(a,t*b), mixed_integer(-2*t*b,a))
                   for t in (1,-1))
    assert values == (56,152)
    print("fixed depth-18 signed-branch gcds (raw bases)", values)
    a, b = 1, 0
    for _ in range(12):
        a,b = a-2*b,a+b
    a,b = 3**6*a,3**6*b
    assert (a,b)==(239841,-335340)
    base = gcd(9**729-1,25**729-1)
    values = tuple(gcd(mixed_integer(a,t*b), mixed_integer(-2*t*b,a))
                   for t in (1,-1))
    assert values==(base,base) and base==13431978358904
    print("whole (18,6) bridge; both gcds equal G_6",base)


def layer_certificate():
    c, M = F(7,3), 3**9
    root = Quad(0,1)
    y = root/3
    beta = F(22,15)
    assert 5**15 < 3**22 and 5**100 < 3**147
    assert max(4+beta**2/2,1+2*beta**2) < c*c
    assert 1732050**2 < 3*10**12 < 1732051**2
    # log 3 = 2 atanh(1/2), with a geometric bound on its positive tail.
    z, terms = F(1,2), 12
    low = sum(2*z**(2*n+1)/(2*n+1) for n in range(terms))
    high = low+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    assert F(1098,1000) < low < high < F(1099,1000)
    assert F(5,18) < low/2

    v_max = {}
    for k in range(1,19):
        rs = [r for r in range(k) if 49*3**(k+r) > 25*k*k*M**2]
        if rs:
            assert rs == list(range(rs[0],k))
            v_max[k] = k-rs[0]
    assert v_max == dict(zip(range(12,19),(2,3,5,7,9,11,13)))
    print("head support k=12..18, v<= ", tuple(v_max.values()))

    def envelope(k, v):
        r = k-v
        return F(3**k) if r<=1 else F(3**k)*c / 3**(r//2)

    def head_envelope(k, v):
        if k < 12 or v < 1:
            return F(0)
        return envelope(k, min(v,v_max[k]))

    def y_power(n):
        return (y if n%2 else Quad(1)) / 3**(n//2)

    def geometric_sum(values):
        # values(v) is constant for v>=18.
        return (sum(y_power(v)*values(v) for v in range(18)) +
                y_power(18)*values(18)/(1-y))

    head = Quad()
    for k in range(12,19):
        subtotal = geometric_sum(lambda v: head_envelope(k,v)-head_envelope(k-1,v))
        head += (1-y)*y_power(k)*subtotal/k
    join = (1-y)*y_power(19)/19 * geometric_sum(
        lambda v: envelope(18,v)-head_envelope(18,v))
    assert F(293414,100000)<head<3
    assert F(12353,100000)<join<F(1,8)
    coefficient = 2*c*(root-1)/3
    edge = 2*root/3+(c-1)*(3-root)/3
    A = edge+F(17,2)*coefficient
    D_upper = coefficient/low
    assert A>9*D_upper
    assert (A+D_upper)/2 < F(623,100)
    assert 3+F(1,8)+F(623,100) < F(M,2100)
    assert root*(1-c/3)+18*c/root < 25
    assert 2*c/(root*low) < F(26,10)
    print("exact head numerator:",head.diagnostic())
    print("exact join majorant:",join.diagnostic())
    print("head<3, join<1/8, infinite numerator<6.23, budget<1/2100")



def sharpened_envelope():
    """Algebraic direction heights at 800 depths; no modular prime tests."""
    root, beta, M = Quad(0,1), F(22,15), 3**9
    y = root/3
    c = F(7,3)
    S = 800

    def height(x, z):
        return max(abs(x), beta*abs(z), abs(x+beta*z))

    def choice(a, b):
        if b%2 == 0:
            return height(a,b)
        options = ((a-2*b,b+a),(a+2*b,b-a),(2*a,2*b))
        return min(height(x,z) for x,z in options)

    a, b = 1, 0
    profile = [F(1)]
    for s in range(1,S+1):
        a,b = a-2*b,a+b
        raw = choice(a,b)+choice(a,-b)
        fs = min(F(1), c/3**(s//2), F(raw)/3**s)
        assert profile[-1]/3 <= fs <= profile[-1]
        assert fs**2*3**s <= 16
        profile.append(fs)
    assert profile[1] == 1
    assert F(1193,225) < F(461,200)**2 < F(16,3)
    assert profile[-1]/3 <= F(461,200)/3**(S//2)
    den = 10**17
    n = isqrt(den**2//3)
    assert 3*n*n < den*den < 3*(n+1)**2
    yl, yu = F(n,den), F(n+1,den)

    def rect(k,v):
        r = k-v
        f = profile[r] if r>0 else F(1)
        return 3**k*f

    def ypow(n):
        return (y if n%2 else Quad(1))/3**(n//2)

    def geom(fn):
        return sum(ypow(i)*fn(i) for i in range(18))+ypow(18)*fn(18)/(1-y)

    def head_and_join(support, lower_v=1):
        def head_rect(k, v):
            if k not in support or v < lower_v or support[k]<lower_v:
                return F(0)
            return rect(k,min(v,support[k]))

        head = sum((1-y)*ypow(k)*geom(
            lambda v: head_rect(k,v)-head_rect(k-1,v))/k for k in range(12,19))
        join = (1-y)*ypow(19)/19 * geom(lambda v: rect(18,v)-head_rect(18,v))
        return head,join

    head,join = head_and_join(dict(zip(range(12,19),(2,3,5,7,9,11,13))))
    assert head < F(2452,1000) and join < F(128,1000)
    assert 3**63 < 2**100 and 2**1000 < 3**631
    lambda_one_support = {}
    for k in range(12,19):
        j,L,cost = level_terms(3**k)
        feasible = []
        for r in range(k):
            if 49*3**(k+r) <= 25*k*k*M**2:
                continue
            lower = 3**r*(630*cost)**2 > (1000*k*M)**2
            upper = 3**r*(631*cost)**2 > (1000*k*M)**2
            assert lower == upper
            if lower:
                feasible.append(r)
        if feasible:
            assert feasible == list(range(12,k))
            lambda_one_support[k]=k-min(feasible)
    assert lambda_one_support == dict(zip(range(13,19),range(1,7)))
    head1,join1 = head_and_join(lambda_one_support)
    assert head1 < F(1119,1000) and join1 < F(384,1000)
    assert F(1119+384+4786+190,1000)<F(M,3000)
    print("lambda=1 possible v maxima",lambda_one_support,
          "head",head1.diagnostic(),"join",join1.diagnostic(),"budget<1/3000")
    # Eisenstein bound: log_3 p < 1.262 + 1.142 sqrt(H).
    assert 4**500 < 3**631
    assert F(16,18)*F(22,15)<F(1142,1000)**2
    new_support = {}
    for k in range(1,19):
        pmax = F(1262,1000)+F(1142,1000)*3**(k//2)*(root if k%2 else 1)
        valid = [r for r in range(k) if
                 pmax*3**(r//2)*(root if r%2 else 1)>k*M]
        if valid:
            new_support[k]=k-min(valid)
    assert new_support==dict(zip(range(12,19),(1,3,5,7,9,11,12)))
    bridge_head,bridge_join = head_and_join(new_support,7)
    empty_head,empty_join = head_and_join(lambda_one_support,7)
    assert bridge_head < F(867,1000) and bridge_join < F(378,1000)
    assert empty_head.a==0 and empty_head.b==0 and empty_join < F(628,1000)
    assert F(867+378+4786+190,1000)<F(M,3150)
    assert F(628+4786+190,1000)<F(M,3500)
    print("final bridge head",bridge_head.diagnostic(),"join",bridge_join.diagnostic())
    print("lambda=1 bridge head zero; join",empty_join.diagnostic())
    print("full-window bounds: uniform <1/3150, lambda=1 <1/3500")

    # Pure quadratic roots. Distinct odd m give a factorial spacing price.
    # ΔE at k=19 uses the empty bridge, not E_18 from the direction bound.
    E_prev = F(0)
    unconditional = F(0)
    after_10c = F(0)
    lambda_one = F(0)
    denominators, shifted_denominators, frozen_floors = [], [], []
    for k in range(19,41):
        H = 3**k
        E = profile[k]*H
        delta = E-E_prev
        assert delta>=0
        price,qk = min(((delta+F(3**(q-k),4)/F(1098,1000))/(H*q), q)
                       for q in range(k,2*k+1))
        denominators.append(qk)
        unconditional += price
        # On the residual, distinct odd m start at 15. Integral starts at 7.
        def shifted_price(q):
            z = F(3**(q-k),4)
            b = 7
            excess = F(0)
            if z>b:
                floor_log2 = int(z/b).bit_length()-1
                excess = (z-b-F(69,100)*b*floor_log2)/F(1098,1000)
            return (delta+excess)/(H*q),q
        shifted, chosen = min(shifted_price(q) for q in range(k,2*k+1))
        shifted_denominators.append(chosen)
        after_10c += shifted
        j = H.bit_length()-1
        T = (j+1)*(1+j.bit_length())**2
        m = 1
        while True:
            g = 1+((m.bit_length()-1)//2)
            successor = 2*((H*g//T+1)//2)+1
            if successor == m:
                break
            assert successor>m
            m = successor
        floor3 = 0
        while 3**(floor3+1) <= 1+2*H*m:
            floor3 += 1
        assert floor3 == 2*k-4
        lambda_one += delta/(H*floor3)
        frozen_floors.append(floor3)
        E_prev = E
    assert all(a<3*b for a,b in zip(denominators,denominators[1:]))
    assert all(a<3*b for a,b in zip(shifted_denominators,shifted_denominators[1:]))
    large = (4*y)/(3**20*41*(1-y))
    assert unconditional+large < F(1,210000)
    assert after_10c+large < F(1,211646)
    assert lambda_one+large < F(1,270000)
    print("pure-root spacing denominators",denominators)
    print("pure-root lambda=1 integer log floors",frozen_floors)
    print("all full pins <1/210000; in (*) with lambda=1 <1/270000")
    print("full pins after (10c) and row 1 <1/211646")

    # Gamma_s = 3^(s/2) F_s. Bounds stay rational even at odd s.
    def gamma(s, root_bound):
        return profile[s]*3**(s//2)*(root_bound if s%2 else 1)
    sqrt_lower, sqrt_upper = 3*yl,3*yu
    upper_w, running = [],F(0)
    for s in range(S+1):
        g = gamma(s,sqrt_upper)
        if s:
            running += g
        assert gamma(s,sqrt_lower)>=1
        # W_s = 2/3 + (1-y)^2 sum_{j=1}^s gamma_j + y(1-y)(gamma_s−1).
        upper_w.append(F(2,3)+(1-yl)**2*running + yu*(1-yl)*(g-1))
    assert gamma(18,sqrt_lower)>2 and upper_w[18]<F(37,4)
    assert (2*(1-y)*(1-y)*4/F(1098,1000)) < F(131,100)
    assert (F(2,3)+(1-y)*(1-y)*sum(
        profile[s]*3**(s//2)*(root if s%2 else 1) for s in range(1,19))
        +y*(1-y)*(profile[18]*3**9-1)) > 9
    # The linear interpolation of exact W_s is increasing since
    # profile lies above profile[s−1]/3.

    grid, scale = 500,10**20
    def ceil_scaled(v):
        return (v.numerator*scale+v.denominator-1)//v.denominator

    step = F(1,grid)
    term = F(1)
    el = F(1)
    for j in range(1,10):
        term = term*step/j
        el += term
    eh = el+(term*step/10)/(1-step/11)
    exp_step_lo = el.numerator*scale//el.denominator
    exp_step_hi = ceil_scaled(eh)
    exp_lo = exp_hi = scale
    log_one_plus = 0
    # Use a short, rational lower bound on ln 3 in the mesh.
    log3_lo = sum(2*F(1,2)**(2*j+1)/(2*j+1) for j in range(20))
    totals = 0
    last_depth = 0
    for i in range(6*grid):
        left, right = F(i,grid),F(i+1,grid)
        previous_exp_lo = exp_lo
        exp_lo = exp_lo*exp_step_lo//scale
        exp_hi = (exp_hi*exp_step_hi+scale-1)//scale
        log_one_plus += ceil_scaled(step/(1+left))
        level_u = 18+2*(F(exp_hi,scale)-1+2*right+2*F(log_one_plus,scale))/log3_lo
        level_i = level_u.numerator//level_u.denominator
        assert 18<=level_i<S
        theta = level_u-level_i
        wmax = (1-theta)*upper_w[level_i]+theta*upper_w[level_i+1]
        totals += ceil_scaled(step*wmax*F(scale,previous_exp_lo)/(1+left)**2)
        last_depth=level_i
    assert F(totals,scale)<F(4786,1000)
    assert F(exp_lo,scale)>400
    infinite = F(131,100)/7+(F(975,100)+4*F(131,100)*7)/(400*49)
    assert infinite<F(190,1000)
    assert F(2452+128+4786+190,1000)<F(M,2600)
    print("refined 800 direction depths; 3000 integral cells; last grid depth",last_depth)
    print("refined head",head.diagnostic(),"join",join.diagnostic())
    print("grid upper numerator",totals,"scale",scale,
          "large-z tail<0.190; budget<1/2600")


def model_constants():
    M = 3**9
    assert 10**18 > 1600*720*M
    assert 10**12 > 1600*720*M
    assert F(1,1024) * 4 < (1-F(578,1000))**2
    assert 4*(F(25,1024)+F(1,100)) < F(1,4)
    assert 192**2 * 3**3 < 1000**2
    assert 3**5 > 192
    assert 125*1024**20 < 3**1024
    assert (8*1024**6)**2 < 3**1024
    assert 3**16 > 44*16 and 32*1024**2 < 3**1024
    assert (100*1024**7)**3 < 3**(1024-5)
    assert 1025**21 < 3*1024**21
    print("formal endpoint constants and growth bases PASS")


def cofactor_constants():
    def exp_lower(x):
        term = total = F(1)
        for i in range(1,22):
            term = term*x/i
            total += term
        return total

    # Every comparison below implies a strict bound on a natural logarithm.
    assert exp_lower(F(3))>19 and exp_lower(F(14,10))>4
    assert exp_lower(F(372,100))>41 and exp_lower(F(156,100))>F(472,100)
    assert exp_lower(F(5))>128 and exp_lower(F(2))>6
    assert 2*(F(1,3)+F(1,81))>F(69,100)  # ln(2) = 2 atanh(1/3)
    assert 100*13*2464*19*24<4*3**19 and (6**4)<3*(5**4)
    assert F(2304)*F(33,8)**2+160<40000 and F(6,5)**3<2
    assert (8000000*41**2*F(472,100)**3*F(256,100)**2)**3<3**82
    for k,power in ((64,2),(128,4)):
        assert (8000000*k*k*6**3*3**2)**power<3**k
    assert 42**28 < 3*41**28
    print("uniform post-(10c) cofactor floors and growth PASS")


def level_terms(h):
    j = h.bit_length() - 1
    L = 1 + j.bit_length()
    return j, L, (j + 1) * L**2


def quadratic_product(left, right):
    a, b = left
    c, d = right
    return a*c-2*b*d, a*d+b*c


def conductor_diagram():
    """Abstract 3-adic projective labels only. No candidate primes."""
    z, labels = 0,0
    for k in range(1,8):
        H = 3**k
        lifts = [u for u in (z,z+H//3,z+2*(H//3))
                 if u%3==2 and (u*u+2)%H == 0]
        assert len(lifts)==1
        z = lifts[0]
        pi_plus, pi_minus = [(1,0)], [(1,0)]
        for _ in range(k):
            pi_plus.append(quadratic_product(pi_plus[-1],(1,1)))
            pi_minus.append(quadratic_product(pi_minus[-1],(1,-1)))
        bases = {(u,v):quadratic_product(a,b) for u,a in enumerate(pi_plus)
                 for v,b in enumerate(pi_minus)}

        def valuation(n):
            s = 0
            while s<k and n%3==0:
                s += 1
                n //= 3
            return s

        charts = [(1,d) for d in range(H)] + [(d,1) for d in range(0,H,3)]
        for a,b in charts:
            labels += 1
            u,v = k-valuation(z*a+b),k-valuation(z*a-b)
            r = valuation(b*b+2*a*a)
            assert sorted((u,v)) == [k-r,k]

            def annihilates(i,j):
                x,y = bases[i,j]
                return (a*x+b*y)%H==0 and (-2*a*y+b*x)%H==0

            assert annihilates(u,v)
            assert u==0 or not annihilates(u-1,v)
            assert v==0 or not annihilates(u,v-1)
            # Exact binomial / cubic polynomial split in the first cell.
            x,y = bases[max(u-1,0),max(v-1,0)]
            first, second = a*x+b*y, -2*a*y+b*x
            order1, order2 = H//gcd(H,first), H//gcd(H,second)
            if u and v:
                assert sorted((order1,order2))==[1,3]
            else:
                assert order1==3 and order2==3
                assert (first+second if u else first-second)%H==0
    assert labels==4372
    print("split-ideal first appearances and exact order split for 4372 abstract charts PASS")


def native_depth(p, k):
    """Compute the quadratic pin with modular integer relations, without a log."""
    H = 3**k
    assert all(pow(base,H,p) == 1 for base in (9,25))
    full = [pow(base,H//3,p) != 1 for base in (9,25)]
    assert any(full)
    if not all(full):
        return 0

    def pinned(s):
        coefficient, power, n = (1,0), (1,1), s
        while n:
            if n % 2:
                coefficient = quadratic_product(coefficient, power)
            n //= 2
            if n:
                power = quadratic_product(power, power)
        a, b = coefficient
        scale = 3**(k-s)
        u, v = pow(9,scale*a,p), pow(25,scale*b,p)
        return u == v or u*v % p == 1

    lo, hi = 0, k+1
    while hi-lo > 1:
        mid = (lo+hi)//2
        if pinned(mid):
            lo = mid
        else:
            hi = mid
    return lo


def named_cell(p,k,base,d,expected):
    """Evaluate the first-cell binomial/cubic split at one archived prime."""
    z, modulus = 0,1
    for _ in range(k):
        z = next(t for t in (z,z+modulus,z+2*modulus)
                 if t%3==2 and (t*t+2)%(3*modulus)==0)
        modulus *= 3
    a,b = (1,d) if base==9 else (d,1)
    coordinates = []
    for n in (a*z+b,a*z-b):
        s = 0
        while s<k and n%3==0:
            n //= 3
            s += 1
        coordinates.append(k-s)
    u,v = coordinates
    g = (1,0)
    for length,pi in ((u-1,(1,1)),(v-1,(1,-1))):
        assert length>=0
        for _ in range(length):
            g = quadratic_product(g,pi)
    x,y = g
    first = pow(9,x,p)*pow(25,y,p)%p
    second = pow(9,-2*y,p)*pow(25,x,p)%p
    assert (u,v,first,second)==expected
    assert ((first==1 and (second*second+second+1)%p==0) or
            (second==1 and (first*first+first+1)%p==0))
    print("native first cell",p,u,v,first,second)


def named_control(p, k, k3, k5, base, d, x, y, entry):
    H, h3, h5 = 3**k, 3**k3, 3**k5
    other = 25 if base == 9 else 9
    assert p == 2*H + 1 and p > 10**7 and p % 4 == 3
    assert pow(base, H, p) == 1 and gcd(pow(base, H//3, p) - 1, p) == 1
    assert (H + 1)**2 > p
    for t, h in ((9, h3), (25, h5)):
        assert pow(t, h, p) == 1 and pow(t, h//3, p) != 1
    assert pow(9, (h3 + 1)//2, p) == p - 3
    assert F(min(h3, h5), h3*h5) == F(1, H)
    assert 0 <= d < H and pow(base, d, p) == other
    assert pow(9,x,p) * pow(25,y,p) % p == 1 and gcd(x,y) == 1
    rho = max(abs(x), abs(y))
    assert rho * (abs(x) + abs(y)) < H
    b = min(h3,h5)
    j, L, cost = level_terms(H)
    i, _, ci = level_terms(b)
    assert 5 <= isqrt(j+1) < 7
    def in_remainder(lam):
        T = lam*cost
        P = T*(1+(T-1)//2)   # Only q=3,5; their binary logs are 1,2.
        return (b>=2 and k<=max(9,lam) and T>H and
                H*(p.bit_length()-1)<b*lam*ci and
                2**j<lam*(j+1)**2*P and
                32*lam*L**2*rho**3>2**j)
    assert 2*5**9+1 <= 10**7 < 2*5**10+1
    assert not in_remainder(entry-1) and in_remainder(entry)
    t=d*d+2
    depth=0
    while t%3==0:
        depth+=1
        t//=3
    direct = native_depth(p,k)
    assert direct == (min(k,depth) if k3==k5 else 0)
    return p,(k3,k5),d,rho,entry,direct


def replay_frozen_controls():
    data=[
        (86093443,16,16,16,9,24212572,2737,-4450,45991),
        (258280327,17,15,17,25,104564853,3773,7596,132861),
        (411782264189299,30,30,30,9,84686327651192,387559,-13959020,87538746639)
    ]
    for row, expected in zip(data, (1,0,2)):
        control = named_control(*row)
        assert control[-1] == expected
        print("frozen named control", *control)
    cells = ((15,16,56412582,1),(17,17,1,216758952),
             (30,28,352317975155975,1))
    for row, cell in zip(data,cells):
        named_cell(row[0],row[1],row[4],row[5],cell)
    pairs=[]
    kept=[]
    for k in range(1,31):
        H=3**k
        m=1
        while m**8<=H:
            p=1+2*H*m
            if p>10**7:
                pairs.append(p)
                if all(pow(t,H,p)==1 for t in (9,25)) and any(
                        pow(t,H//3,p)!=1 for t in (9,25)):
                    kept.append((k,m,p))
            m+=2
    assert len(pairs)==217 and len(set(pairs))==154
    assert kept==[(r[1],1,r[0]) for r in data]
    cap1=3**32//level_terms(3**32)[2]
    cap8=3**31//(21*level_terms(3**31)[2])
    tail=sum(F(1,3**k) for k in (32,33,34,36,38,40,41,42))/(1-F(1,3**12))
    assert (cap1,cap8)==(741504677411,12005313824)
    assert tail==F(21529,27354695810095066140)
    plateaux = [F(0),F(1,3**16),F(1,3**16)+F(1,3**17)]
    plateaux.append(plateaux[-1]+F(1,3**30))
    assert plateaux == [F(0),F(1,43046721),F(4,129140163),
                        F(6377293,205891132094649)]
    assert 2**31 >= data[0][-1] and plateaux[1]>F(5,268435456)
    print("frozen panel",len(pairs),len(set(pairs)),kept)
    print("frozen endpoints",cap1,cap8,"unit tail",tail)



def check_reference_file(path):
    """Optional cross-check on the frozen named primes only."""
    expected = "ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674"
    with open(path, "rb") as source:
        assert hashlib.sha256(source.read()).hexdigest() == expected
    module_spec = importlib.util.spec_from_file_location("frozen_fibrekit",path)
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    for p,k3,k5 in ((86093443,16,16),(258280327,15,17),
                    (411782264189299,30,30)):
        assert module.is_inert(p) and module.top_prime(p)==3
        assert module.periods(p)==(3**k3,3**k5)
    print("frozen fibrekit hash, inert status, periods and top on three names PASS")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O; checks use assert.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fibrekit", help="optional path to the frozen reference")
    args = parser.parse_args()
    wall, cpu = time.perf_counter(), time.process_time()
    mixed_bridge()
    layer_certificate()
    sharpened_envelope()
    model_constants()
    cofactor_constants()
    conductor_diagram()
    replay_frozen_controls()
    if args.fibrekit:
        check_reference_file(args.fibrekit)
    print("PASS wall_seconds %.6f cpu_seconds %.6f" %
          (time.perf_counter()-wall, time.process_time()-cpu))
