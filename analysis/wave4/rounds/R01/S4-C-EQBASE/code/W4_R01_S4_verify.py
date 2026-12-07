#!/usr/bin/env python3
"""Exact EQBASE replay and fixed-target DIMACS emitter. Python 3.10+, standard library."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import importlib.util
import json
import time


def sieve(n):
    flags = bytearray([1]) * (n + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p * p::p] = bytes((n - p * p) // p + 1)
    return flags


@cache
def factors(n):
    """Unconditional, exact trial division."""
    assert n > 0
    result = []
    d = 2
    while d * d <= n:
        e = 0
        while n % d == 0:
            n //= d
            e += 1
        if e:
            result.append((d, e))
        d += 1 if d == 2 else 2
    if n > 1:
        result.append((n, 1))
    return tuple(result)


def divisors(n):
    a = [1]
    for p, e in factors(n):
        a = [d * p**j for d in a for j in range(e + 1)]
    return sorted(a)


def totient(n):
    return prod((q - 1) * q**(e - 1) for q, e in factors(n))


def order(b, p):
    m = p - 1
    for q, _ in factors(m):
        while m % q == 0 and pow(b, m // q, p) == 1:
            m //= q
    return m


def native(p, c, u, v):
    return (3**c[0] * pow(9, u, p) + 5**c[1] * pow(25, v, p)) % p


def sign(b, p):
    a = pow(b, (p - 1) // 2, p)
    assert a in (1, p - 1)
    return 1 if a == 1 else -1


def dlog(g, y, bound, p):
    """Least j in [0, bound) such that g**j=y modulo p, if one exists."""
    step = isqrt(bound) + 1
    baby = {}
    x = 1
    for j in range(step):
        baby.setdefault(x, j)
        x = x * g % p
    inv = pow(x, -1, p)
    for i in range(step + 1):
        if y in baby:
            j = i * step + baby[y]
            if j < bound:
                return j
        y = y * inv % p
    return None


def two_squares_obstruction(n, primes):
    """Return an inert 3 mod 4 prime of odd valuation, or None."""
    if n <= 0:
        return None
    rest = n
    for p in primes:
        if p * p > rest:
            break
        if rest % p:
            continue
        e = 0
        while rest % p == 0:
            rest //= p
            e += 1
        if p % 4 == 3 and e % 2:
            return p
    return rest if rest % 4 == 3 else None


def exceptions():
    result = []
    for n, weighted in ((18836421387, True), (1151121374334, False)):
        flags = sieve(isqrt(n))
        primes = [p for p in range(2, len(flags)) if flags[p]]
        powers = [1 << i for i in range(n.bit_length())]
        if weighted:
            residuals = [n - a - 5*b for a in powers for b in powers if a + 5*b <= n]
        else:
            residuals = [n] + [n - a for a in powers]
            residuals += [n - a - b for a in powers for b in powers if b < a and a + b <= n]
        seen = set()
        for r in residuals:
            p = two_squares_obstruction(r, primes)
            assert p and p % 4 == 3 and r > 0
            e, x = 0, r
            while x % p == 0:
                e, x = e + 1, x // p
            assert e % 2 and factors(p) == ((p, 1),)
            seen.add(r)
        result.append([n, len(residuals), len(seen), min(residuals)])
    n = 18836421387
    assert 2*n == 54103**2 + 186402**2 + 1 + 5*2**9
    assert 4*n == 23064**2 + 273521**2 + 1 + 5*2
    return result


def crt(a, m, b, n):
    """Combine compatible congruences, including non-coprime moduli."""
    d = gcd(m, n)
    assert (b-a) % d == 0
    reduced = n // d
    t = (b-a) // d * pow(m // d, -1, reduced) % reduced if reduced > 1 else 0
    return (a + m*t) % lcm(m, n), lcm(m, n)


def common_shift(T):
    """Compute the least positive first coordinate of a common scaling shift."""
    info = []
    for p in T:
        m, n = order(9, p), order(25, p)
        g = gcd(m, n)
        a, b = m // g, n // g
        j = dlog(pow(25, b, p), pow(9, a, p), g, p)
        assert j is not None
        info.append((m, n, a, b, j))
    R = lcm(*(row[2] for row in info))
    residues = [(b*j*(R//a), n) for m, n, a, b, j in info]
    L = 1
    for (x, n), (y, v) in combinations(residues, 2):
        g = gcd(n, v)
        L = lcm(L, g//gcd(g, x-y))
    s, N = 0, 1
    for x, n in residues:
        s, N = crt(s, N, L*x, n)
    N3 = lcm(*(row[0] for row in info))
    assert N3 % (R*L) == 0
    return R*L, s, N3//(R*L)


def controls(refpath=None):
    ref = None
    if refpath is not None:
        spec = importlib.util.spec_from_file_location("frozen_fibrekit", refpath)
        ref = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ref)
    primes = [p for p in range(7, 128, 4) if factors(p) == ((p, 1),)]
    count_points = count_fibres = 0
    for p in primes:
        m, n = order(9, p), order(25, p)
        if ref:
            assert ref.periods(p) == (m, n)
        for c in product(range(2), repeat=2):
            ep, et = sign(3, p)**c[0], sign(5, p)**c[1]
            T = defaultdict(list)
            for u, v in product(range(m), range(n)):
                x, y = (u+c[0]*pow(2,-1,m))%m, (v+c[1]*pow(2,-1,n))%n
                z = native(p, c, u, v)
                assert z == (ep*pow(9,x,p)+et*pow(25,y,p))%p
                assert (z == 0) == (ep == -et and pow(9,x,p) == pow(25,y,p))
                T[z].append((u,v))
                count_points += 1
            for z in range(p):
                pts = T[z]
                if ref:
                    assert set(ref.fibre(p,c,z)) == set(pts)
                if z:
                    diffs = {((a-u)%m,(b-v)%n) for a,b in pts for u,v in pts if (a,b)!=(u,v)}
                    assert len(diffs) == len(pts)*(len(pts)-1)
                    for r,s in diffs:
                        assert r and s and pow(9,r,p) != pow(25,s,p)
                count_fibres += 1
            ax = {(ep*pow(9,t,p)+et)%p for t in range(m) if gcd(t,m)==1}
            ay = {(ep+et*pow(25,t,p))%p for t in range(n) if gcd(t,n)==1}
            assert 0 not in ax|ay
            if ep == et:
                assert len(ax & ay) == (totient(m) if m == n else 0)
    sample = [7,11,19,31,43]
    tested = 0
    for r in range(1,len(sample)+1):
        for T in combinations(sample,r):
            m = lcm(*(order(9,p) for p in T))
            n = lcm(*(order(25,p) for p in T))
            d,s,size = common_shift(T)
            actual = {(i,j) for i,j in product(range(m),range(n))
                      if all(pow(9,i,p)==pow(25,j,p) for p in T)}
            assert actual == {(i*d%m,i*s%n) for i in range(size)}
            tested += 1
    assert common_shift((7,19)) == (3,3,3)
    assert all(any(native(p,(0,0),0,t)==z for p,z in ((7,5),(31,6)))
               for t in (1,2))
    assert all(native(p,(0,0),0,0)!=z for p,z in ((7,5),(31,6)))
    return dict(primes=primes, points=count_points, fibres=count_fibres,
                shift_subsets=tested, fibrekit_compared=ref is not None)


def catalogue(H):
    """All primes with either direction of alignment and max order <= odd H."""
    known = [[] for _ in range(H+1)]
    rows = []
    for h in range(1,H+1,2):
        residual = gcd(9**h-1,25**h-1)
        for q in known[h]:
            while residual % q == 0:
                residual //= q
        for p,_ in factors(residual):
            for odd_multiple in range(3*h,H+1,2*h):
                known[odd_multiple].append(p)
            if p <= 3 or p % 4 != 3:
                continue
            k = dlog(25%p,9%p,h,p)
            j = dlog(9%p,25%p,h,p)
            if k is not None:
                m, n = h//gcd(h,k), h
            elif j is not None:
                m, n = h,h//gcd(h,j)
            else:
                continue
            assert (m,n) == (order(9,p),order(25,p))
            rows.append((p,m,n,k,j))
    return rows


def top_peel(rows):
    """Each row (p,h) carries at most one forbidden unit modulo h."""
    trace = []
    while rows:
        groups = defaultdict(lambda: defaultdict(list))
        for p,h in rows:
            for q,e in factors(h):
                groups[q][e].append(p)
        removed = set()
        for q,levels in groups.items():
            e = max(levels)
            if len(levels[e]) < q-(e==1):
                removed.update(levels[e])
        if not removed:
            break
        trace.append(len(removed))
        rows = [(p,h) for p,h in rows if p not in removed]
    return rows,trace


def digit_certificate(rows):
    """Bind a single unit digit for selected rows. Bound the others by exact fractions."""
    digits = {p:tuple((q,j) for q,e in factors(h) for j in range(1,e+1)) for p,h in rows}
    free = {s:s[0]-(s[1]==1) for choice in digits.values() for s in choice}
    bound = {}
    for p,choice in digits.items():
        if len({q for q,j in choice}) == 1:
            s = choice[-1]
            bound[p] = s
            free[s] -= 1
    if min(free.values(),default=1)<1:
        return None
    while True:
        weight = {p:Fraction(1,prod(free[s] for s in choice))
                  for p,choice in digits.items() if p not in bound}
        sums = defaultdict(Fraction)
        for p,w in weight.items():
            for s in digits[p]:
                sums[s] += w
        gains = [(w-(sums[s]-w)/(free[s]-1),p,s)
                 for p,w in weight.items() for s in digits[p] if free[s]>1]
        if not gains:
            break
        gain,p,s = max(gains)
        if gain<=0:
            break
        bound[p] = s
        free[s] -= 1
    # Reconstruct the certificate independently of the greedy objective.
    cap = {s:s[0]-(s[1]==1) for s in free}
    for p,s in bound.items():
        assert s in digits[p]
        cap[s] -= 1
    assert min(cap.values(),default=1)>=1 and cap==free
    mass = sum((Fraction(1,prod(cap[s] for s in ch))
                for p,ch in digits.items() if p not in bound),Fraction())
    return mass,bound


def forward_panel(rows):
    pool = [(p,n) for p,m,n,k,j in rows if k is not None]
    core,peel = top_peel(pool)
    mass,bound = digit_certificate(core)
    assert (len(pool),len(core),len(bound),mass)==(3147,164,76,Fraction(1859,5760))
    return dict(pool=len(pool),peel=peel,core=len(core),bound=len(bound),mass=str(mass))


def mixed_candidate_gate(rows):
    """Lower bounds for the sum of the actual maximum single-prime fibre sizes, rounded down."""
    scale = 10**8
    floor_sums = []
    nonzero_sums = []
    for c in product(range(2),repeat=2):
        total = nonzero_total = 0
        for p,m,n,_,_ in rows:
            opposite = sign(3,p)**c[0] != sign(5,p)**c[1]
            zero_size = gcd(m,n) if opposite else 0
            nonzero_size = (m*n-zero_size+p-2)//(p-1)
            total += scale*max(zero_size,nonzero_size)//(m*n)
            nonzero_total += scale*nonzero_size//(m*n)
        floor_sums.append(total)
        nonzero_sums.append(nonzero_total)
    assert floor_sums == [106388798,163900247,170391683,150000096]
    assert nonzero_sums == [106388798,93842943,93674430,103896483]
    assert (32771,3277,16385,15880,None) in rows
    return dict(scale=scale,all_labels=floor_sums,nonzero_only=nonzero_sums)


def coherent(rows, reverse=False, K=10000):
    panels = [[] for _ in range(2*K+1)]
    for p,m,n,k,j in rows:
        log,h = (j,m) if reverse else (k,n)
        if log is not None:
            for a in range(-K+(K+log)%h,K+1,h):
                panels[a+K].append(h)
    assert prod((3,5,7,11,13,17,19,23))>10**8
    assert 4849845 < 3*1658880 and 25**10 < 2**47 and 9**5 < 2**16
    bounds = []
    for a,L in enumerate(panels,start=-K):
        safe,unaccounted,period = Fraction(1),Fraction(),1
        for h in sorted(L,key=lambda h:(totient(h),h)):
            w = Fraction(1,totient(h))
            if gcd(h,period)==1:
                safe *= 1-w
                period *= h
            else:
                unaccounted += w
        bits = ((16*abs(a)+4)//5+5) if reverse else ((47*abs(a)+9)//10+4)
        bounds.append(safe-unaccounted-Fraction(bits//16,10000))
    worst = min(bounds)
    where = bounds.index(worst)-K
    expected = (Fraction(82007,1260000),9968) if reverse else (Fraction(2837550313,913977120000),9962)
    assert (worst,where)==expected
    return dict(K=K,count=len(bounds),worst=str(worst),k=where)


def min_head(base,second,B,H,verbose=False):
 co={};pool=[]
 for h in range(1,H+1,2):
    co[h]=(base**h-1)//prod(co[d] for d in divisors(h)[:-1])
    Q=co[h];u=pow(second,h,Q);x=1;val=1
    for s in range(1,B+1):
       x=x*u%Q;val=val*(x-1)%Q
    anyp=gcd(Q,val)
    for p,e in factors(anyp):
       if p<=3 or p%4!=3 or any(pow(base,h//q,p)==1 for q,_ in factors(h)):continue
       lookup={pow(base,j,p):j for j in range(h)}
       pos=pow(second,-B,p);logs=[]
       for s in range(-B,B+1):
          if s and pos in lookup:logs.append((s,lookup[pos]))
          pos=pos*second%p
       pool.append((p,h,logs))
 assert len(pool)==(377 if base==9 else 378)
 return pool
def gap(hs):
    ans=Fraction(1);sub=Fraction();M=1
    for h in sorted(hs,key=lambda h:(totient(h),h)):
       w=Fraction(1,totient(h))
       if gcd(M,h)==1:ans*=1-w;M*=h
       else:sub+=w
    return ans-sub
def score_axis(base,second,B,H):
 pool=min_head(base,second,B,H)
 bins={}
 for p,h,lo in pool:
    for s,j in lo:
       for r in range(1+((j-1)%h),B+1,h):
          bins.setdefault((r,s),[]).append(h)
  # D<2^(4*r+5*|s|) on forward, swap the constants for reverse
 scores={}
 for r in range(1,B+1):
    for s in range(-B,B+1):
       if not s:continue
       bits=(4*r+5*abs(s) if base==9 else 5*r+4*abs(s))
       bound=gap(bins.get((r,s),()))-Fraction(bits//11,340)
       key=(r,s) if base==9 else (abs(s),r*(1 if s>0 else -1))
       scores[key]=bound
 return scores

def improve(hs):
    cl=defaultdict(list);cross=[]
    for h in hs:
       if len(factors(h))==1:cl[factors(h)[0][0]].append(h)
       else:cross.append(h)
    return prod(max(0,1-sum(Fraction(1,totient(h)) for h in g)) for g in cl.values())-sum(Fraction(1,totient(h)) for h in cross)

def bind(hs):
    ds=[tuple((q,i) for q,e in factors(h) for i in range(1,e+1)) for h in hs]
    alph={s:s[0]-(s[1]==1) for d in ds for s in d};free=alph.copy()
    used=set();mult=Fraction(1)
    def evaluate():
        return mult*(1-sum(Fraction(1,prod(free[s] for s in d)) for j,d in enumerate(ds) if j not in used))
    while True:
       old=evaluate();best=old;go=None
       for j,d in enumerate(ds):
          if j in used:continue
          for s in d:
             if free[s]<=1:continue
             pr=Fraction(free[s]-1,free[s]);mult*=pr;free[s]-=1;used.add(j)
             score=evaluate()
             mult/=pr;free[s]+=1;used.remove(j)
             if score>best:go=j,s;best=score
       if go is None:return old
       j,s=go;mult*=Fraction(free[s]-1,free[s]);free[s]-=1;used.add(j)

def full_head(D,b,H):
    points=[]; known=[set() for _ in range(H+1)]
    for h in range(1,H+1,2):
        y=gcd(pow(b,h,D)-1,D)
        for q in known[h]:
            while y%q==0:y//=q
        for p,_ in factors(y):
            for j in range(3*h,H+1,2*h):known[j].add(p)
            if p>3 and p%4==3:points.append((p,h))
    return points
def rtest(r,s,H=4095):
 D=abs(9**r-25**s) if s>0 else 9**r*25**(-s)-1
 z=[]
 for b in [9,25]:
    pp=full_head(D,b,H);hs=[h for p,h in pp]
    rest=D
    for p in [2,3,5]+[p for p,h in pp]:
       while rest%p==0:rest//=p
    tail=Fraction((rest.bit_length()-1)//13,1365)
    sc=[gap(hs),improve(hs),bind(hs)]
    z.append((b,max(sc)-tail,pp,sc,tail))
 return z

def common_relations():
    first=score_axis(9,25,100,1023)
    second=score_axis(25,9,100,1023)
    bounds={x:max(first[x],second[x]) for x in first}
    fallback=[x for x in bounds if bounds[x]<=0]
    for x in fallback:
        bounds[x]=max(row[1] for row in rtest(*x))
    worst=min(bounds,key=bounds.get)
    worst2=min(fallback,key=bounds.get)
    assert (len(bounds),len(fallback))==(20000,113)
    assert (worst,bounds[worst])==((55,77),Fraction(31,30600))
    assert (worst2,bounds[worst2])==((45,90),Fraction(24937,262080))
    return dict(total=len(bounds),fallback=len(fallback),worst=list(worst),bound=str(bounds[worst]),
                fallback_worst=list(worst2),fallback_bound=str(bounds[worst2]))


def historical_controls():
    congruences = [(0,3),(0,5),(1,9),(1,10),(8,12),(8,15),(4,18),(7,20),
                   (5,24),(29,30),(2,36),(14,36),(17,40),(34,45),(43,45),
                   (13,48),(37,48),(16,60),(19,60),(26,72),(62,72),(52,90),
                   (37,120),(49,144),(121,144),(103,180),(106,180),(229,360)]
    ps = [7,31,73,11,13,151,19,41,241,331,37,109,61681,631,23311,97,673,61,
          1321,433,38737,18837001,4562284561,577,487824887233,181,54001,168692292721]
    special = 8191
    assert len(set(ps+[special])) == 29
    assert all(factors(p)==((p,1),) for p in ps+[special])
    assert all(order(2,p)==m for p,(_,m) in zip(ps,congruences))
    assert all(any(i%m==a for a,m in congruences) for i in range(720))
    assert lcm(*(m for a,m in congruences))==720 and order(2,special)==13
    bad = {(p+pow(2,i,special))%special for p in ps for i in range(13)}
    center = next(i for i in range(special) if i not in bad)
    F10 = (1<<1024)+1
    keep = (1<<12)*11131+1
    G,rem = divmod(F10,keep)
    CRT_modulus = 16*special*prod(ps)
    assert rem==0 and keep%16==1 and 1<keep<F10 and CRT_modulus<G
    limit = 535903
    bits = bytearray(limit//8+1)
    for x in range(isqrt(limit//2)+1):
        for y in range(x,isqrt(limit-x*x)+1):
            n = x*x+y*y
            bits[n//8] |= 1<<(n%8)
    squares = int.from_bytes(bits,'little')
    powers = [0]+[1<<i for i in range(limit.bit_length())]
    sums = {a+b for a in powers for b in powers if a+b<=limit}
    represented = 0
    for shift in sums:
        represented |= squares<<shift
    missing = ((1<<(limit+1))-4) & ~represented
    assert missing == 1<<535903
    return dict(Crocker_modulus=720,Crocker_classes=len(ps),CRT_bits=CRT_modulus.bit_length(),
                G_bits=G.bit_length(),center=center,PT_first=535903)


@cache
def cyclo(h,b):
    return (b**h-1)//prod(cyclo(d,b) for d in divisors(h) if d<h)


def bounded_order_count(h, limit, prime_flags):
    """Upper bound number of inert primes of ord_p(9)=h for the small exceptional arms."""
    total = 0
    for b in (3,-3):
        residual = abs(cyclo(h,b))
        for q,_ in factors(h):
            while residual%q==0:
                residual//=q
        for p in range(2*h+1,limit+1,2*h):
            if prime_flags[p] and residual%p==0:
                if p%4==3:
                    total+=1
                while residual%p==0:
                    residual//=p
        step = 4*h
        candidate = 2*h+1
        candidate += step*max(0,(limit-candidate)//step+1)
        while residual>=candidate:
            residual//=candidate
            candidate+=step
            total+=1
    return total


def tower(D, scan_limit, flags):
    assert D in (3,5,7)
    # For every ell >= stop, 2*ell*(ell-1)/3 >= 9**D+1.
    stop = (1+isqrt(1+6*(9**D+1)))//2+2
    assert 2*stop*(stop-1)>=3*(9**D+1)
    small_primes = sieve(stop)
    root = bounded_order_count(D,len(flags)-1,flags)
    square = bounded_order_count(D*D,len(flags)-1,flags)
    blocked = root+square//D
    remainder = []
    product_pass = sieve_pass = 0
    for ell in range(3,stop,2):
        if not small_primes[ell] or ell==D:
            continue
        value = (9**(D*ell)-1)//(9**D-1)
        if prod(1+(4*j+2)*ell for j in range(ell-1))>value:
            product_pass+=1
            continue
        found = 0
        first,step = 2*ell+1,4*ell
        for p in range(first,scan_limit+1,step):
            if not flags[p] or pow(9,D*ell,p)!=1 or pow(9,D,p)==1:
                continue
            found+=1
            while value%p==0:
                value//=p
        needed = ell-1-found
        first += step*max(0,(scan_limit-first)//step+1)
        if needed>0 and value<prod(first+j*step for j in range(needed)):
            sieve_pass+=1
            continue
        a = bounded_order_count(ell,len(flags)-1,flags)
        b = bounded_order_count(D*ell,len(flags)-1,flags)
        assert a<ell-1
        lost = b//(ell-1-a)
        blocked+=lost
        remainder.append([ell,a,b,lost])
    assert blocked=={3:1,5:3,7:5}[D] and blocked<D-1
    return dict(D=D,stop=stop,root=root,square=square,product_pass=product_pass,
                sieve_pass=sieve_pass,remaining=remainder,blocked=blocked)


def power_rank_bound(h):
    """Upper bound a(h)/phi(h) for an odd prime power h, in thousandths."""
    lo,hi = 1,1000
    while lo < hi:
        j = (lo+hi)//2
        if (4*j*h*h)**j >= 10**1000 * 9000**j:
            hi = j
        else:
            lo = j+1
    return Fraction(lo,1000)


def prime_power_depths():
    limit = 2000000
    flags = sieve(limit)
    maxima = {}
    for q in range(3,1000,2):
        if not flags[q]:
            continue
        depth = 4 if q == 3 else 5 if q == 5 else 6 if q <= 11 else 8
        h = q
        bounds = []
        while h <= 30000:
            explicit = Fraction(bounded_order_count(h,limit,flags),totient(h))
            bounds.append(min(explicit,power_rank_bound(h)))
            h *= q
        # Further tail terms decrease, so none outranks all these depth terms.
        for _ in range(depth):
            bounds.append(power_rank_bound(h))
            h *= q
        score = sum(sorted(bounds,reverse=True)[:depth])
        maxima[depth] = max(maxima.get(depth,(Fraction(0),0)),(score,q))
    assert maxima == {4:(Fraction(26,27),3),5:(Fraction(223,250),5),
                      6:(Fraction(1231331,1331000),11),8:(Fraction(108743,115600),17)}
    assert sum(Fraction(1,j) for j in range(1,9)) == Fraction(761,280) < 3
    return {depth:[str(score),q] for depth,(score,q) in maxima.items()}


def three_periods():
    flags=sieve(10**6)
    computed=0
    ties=[]
    for h in range(5,5001,2):
        if h>499 and h%3:
            continue
        bound=Fraction(bounded_order_count(h,10**6,flags),totient(h))
        assert bound<Fraction(1,3)
        if h%3==0:
            assert bound<=Fraction(1,4)
            if bound==Fraction(1,4):
                ties.append(h)
        computed+=1
    assert (computed,ties)==(998,[15])
    return dict(orders=computed,quarter_ties_among_multiples_of_three=ties)


def polynomial_audit(H=32767):
    """A second arithmetic enumeration, using cyclotomic exact orders.
    Hashes refer to lexicographically sorted ASCII lines 'p m n' with a final LF.
    """
    polys={9:{},25:{}}
    out={9:set(),25:set()}
    highest=0
    for h in range(1,H+1,2):
        small=divisors(h)[:-1]
        powers={b:b**h-1 for b in polys}
        for base,other in ((9,25),(25,9)):
            denom=prod(polys[base][d] for d in small)
            cyc,rem=divmod(powers[base],denom)
            assert rem==0
            polys[base][h]=cyc
            candidates=gcd(cyc,powers[other])
            highest=max(highest,candidates.bit_length())
            for p,_ in factors(candidates):
                if p<=3 or p%4!=3 or any(pow(base,h//q,p)==1 for q,_ in factors(h)):
                    continue
                d=h
                for q,_ in factors(h):
                    while d%q==0 and pow(other,d//q,p)==1:
                        d//=q
                out[base].add((p,h,d) if base==9 else (p,d,h))
    expected={9:"8e76c00745edc15206a5e0da236e8830cb8a57dc999c357626d42645732e4047",
              25:"128f5f5679e3adcb7e7111d44965f7e5c0ceaff9cb9553aa06b179ae6b8563ac"}
    for b in out:
        assert row_hash(out[b])==expected[b]
    assert (len(out[9]),len(out[25]),len(out[9]&out[25]),highest)==(3140,3147,2493,67)
    return dict(reverse=len(out[9]),forward=len(out[25]),both=len(out[9]&out[25]),
                max_gcd_bits=highest,sha256=expected)


def row_hash(rows):
    raw="".join(f"{p} {m} {n}\n" for p,m,n in sorted(rows)).encode("ascii")
    return sha256(raw).hexdigest()


def inverse_panel(rows):
    pool = [(p,m) for p,m,n,k,j in rows if j is not None]
    core,trace = top_peel(pool)
    mass,bound = digit_certificate(core)
    assert (len(pool),len(core),mass)==(3140,127,Fraction(15647,21600))
    return dict(pool=len(pool),peel=trace,core=len(core),bound=len(bound),mass=str(mass))


def prime_supply(n3,n5):
    assert n3>0 and n5>0 and n3%2 and n5%2
    return [p for p,_ in factors(gcd(9**n3-1,25**n5-1)) if p>3 and p%4==3]


class Formula:
    """Literal names are kept in the output to support independent model decoding."""
    def __init__(self,kind="targets"):
        self.kind = kind
        self.names = {}
        self.clauses = []

    def var(self,name):
        if name not in self.names:
            self.names[name] = len(self.names)+1
        return self.names[name]

    def at_most_one(self,x,key):
        # Prefix encoding: the auxiliary flags may be chosen as exact prefix ORs.
        if len(x)<=1:
            return
        prev=None
        for i,v in enumerate(x):
            if prev is not None:
                self.clauses.append([-prev,-v])
            if i+1<len(x):
                current=self.var(f"aux,{key},{i}")
                self.clauses.append([-v,current])
                if prev is not None:
                    self.clauses.append([-prev,current])
                prev=current

    def dimacs(self):
        yield f"c kind {self.kind}"
        for name,v in self.names.items():
            yield f"c {v} {name}"
        yield f"p cnf {len(self.names)} {len(self.clauses)}"
        for clause in self.clauses:
            yield ' '.join(map(str,clause+[0]))


def eligible(mode,p,m,n,z,logs,zero_only=()):
    if z != 0 and p in zero_only:
        return False
    if z==0 or mode=="native":
        return True
    if mode=="forward":
        return n%m==0
    if mode=="reverse":
        return m%n==0
    if mode=="either":
        return n%m==0 or m%n==0
    if mode=="reverse-logs":
        return any(pow(9,k,p)==25%p for k in logs)
    return any(pow(25,k,p)==9%p for k in logs)


def classify_layout(n3,n5,layout):
    """Validate that the supplied affine cosets jointly exhaust the full torus."""
    cells = []
    total = set()
    for node in layout:
        a,b=node["point"]
        generators=[(i%n3,j%n5) for i,j in node.get("steps",[])]
        start=(a%n3,b%n5)
        points={start}
        queue=[start]
        while queue:
            u,v=queue.pop()
            for i,j in generators:
                other=((u+i)%n3,(v+j)%n5)
                if other not in points:
                    points.add(other)
                    queue.append(other)
        total.update(points)
        cells.append((start,generators,set(node["primes"]) if "primes" in node else None))
    if len(total)!=n3*n5:
        raise ValueError("layout leaves miss native cells")
    return cells


def contains_coset(p,z,steps):
    for r,s in steps:
        R,S=pow(9,r,p),pow(25,s,p)
        if (z==0 and R!=S) or (z!=0 and (R!=1 or S!=1)):
            return False
    return True


def verify_targets(n3,n5,c,table,cap):
    if n3<=0 or n5<=0 or n3%2==0 or n5%2==0 or n3*n5>cap:
        raise ValueError("invalid or over-budget torus")
    for p,z in table.items():
        if p<=3 or p%4!=3 or factors(p)!=((p,1),) or not 0<=z<p:
            raise ValueError("invalid inert prime or target")
        if n3%order(9,p) or n5%order(25,p):
            raise ValueError("incomplete native periods")
    first=None
    missed=0
    for u,v in product(range(n3),range(n5)):
        if all(native(p,c,u,v)!=z for p,z in table.items()):
            missed+=1
            if first is None:first=(u,v)
    return {"uncovered":missed,"first":first}


def make_formula(n3,n5,c,mode,logs,cap,listed=None,layout=None,zero_only=()):
    if n3<=0 or n5<=0 or n3%2==0 or n5%2==0:
        raise ValueError("periods must be positive and odd")
    if n3*n5>cap:
        raise ValueError("native torus exceeds --cell-limit; no coverage verdict")
    pool=prime_supply(n3,n5) if listed is None else sorted(set(listed))
    if set(zero_only)-set(pool):raise ValueError("zero-only prime missing from pool")
    formula=Formula()
    labelled={}
    for p in pool:
        if p<=3 or p%4!=3 or factors(p)!=((p,1),):
            raise ValueError("ineligible prime")
        m,n=order(9,p),order(25,p)
        if n3%m or n5%n:
            raise ValueError("supplied period does not include a prime's full period")
        image={native(p,c,i,j) for i in range(m) for j in range(n)}
        opts={}
        for z in sorted(image):
            if eligible(mode,p,m,n,z,logs,zero_only):
                opts[z]=formula.var(f"target,{p},{z}")
        formula.at_most_one(list(opts.values()),p)
        labelled[p]=opts
    cells = (classify_layout(n3,n5,layout) if layout is not None else
             (((u,v),(),None) for u,v in product(range(n3),range(n5))))
    for (u,v),steps,allowed in cells:
        clause=[]
        for p,opts in labelled.items():
            if allowed is not None and p not in allowed:
                continue
            z=native(p,c,u,v)
            if z in opts and contains_coset(p,z,steps):
                clause.append(opts[z])
        formula.clauses.append(clause)
    return formula


def axis_adverse():
    # (prime, axis: 0=alpha, 1=beta, native period, one reduced residue).
    table=[(7,0,3,2),(11,0,5,4),(19,0,9,4),(31,1,3,1),(43,0,21,13),
           (71,0,35,16),(127,1,21,8),(211,1,35,6),(271,0,15,13),(379,1,21,17),
           (547,0,7,5),(631,0,315,46),(883,0,63,25),(1051,0,105,1),(5167,1,9,8),
           (7603,1,21,5),(19531,1,7,4),(23311,1,315,83),(34651,1,315,209),
           (169831,1,45,2),(387631,0,45,7),(519499,1,21,2),(755551,0,45,37),
           (2161279,1,63,41),(2664097031,0,35,31)]
    assert len({r[0] for r in table})==len(table)
    for p,i,h,a in table:
        assert p%4==3 and p>3 and factors(p)==((p,1),)
        assert h==order((9,25)[i],p) and 315%h==0 and gcd(a,h)==1
    U=[t for t in range(315) if gcd(t,315)==1]
    assert len(U)==144
    for c in product(range(2),repeat=2):
        T={}
        for p,i,h,a in table:
            e,g=sign(3,p)**c[0],sign(5,p)**c[1]
            z=(e*(pow(9,a,p) if i==0 else 1)+g*(pow(25,a,p) if i==1 else 1))%p
            assert z and (9*e+25*g)%p!=z
            T[p]=(e,g,z)
        for i in (0,1):
            for t in U:
                assert any((T[p][0]*(pow(9,t,p) if i==0 else 1)
                            +T[p][1]*(pow(25,t,p) if i==1 else 1))%p==T[p][2]
                           for p,j,h,a in table if i==j)
    return dict(primes=len(table),axis_counts=[sum(r[1]==i for r in table) for i in (0,1)],
                unit_rows=len(U),parities=4,common_centered_avoider=[1,1])



# Directions are supplied as a certificate. Factoring A-B and A+B certifies them.
DIRECTIONS_315 = (
    (0,1),(1,0),(1,1),(1,3),(1,4),(1,9),(1,12),(1,15),
    (3,-17),(3,-10),(3,-2),(3,1),(3,2),(3,5),(3,7),
    (7,-2),(7,1),(7,3),(7,6),(7,10),(9,-7),(9,4),(9,7),
    (11,-1),(11,6),(13,-9),(13,4),(13,12),(15,2),(15,11),
    (15,14),(17,3),(17,12),
)


def verify_zero_safe_directions(directions):
    for r,s in directions:
        left = 3**max(r,0) * 5**max(-s,0)
        right = 3**max(-r,0) * 5**max(s,0)
        for value in (left+right, abs(left-right)):
            for p,_ in factors(value):
                if p > 3 and p%4 == 3:
                    assert sign(3,p) == sign(5,p) == 1


def collision_blocks(modulus, points):
    """Refine an integer's prime support until unequal residues differ by a unit."""
    if modulus == 1:
        return []
    arrays = [[(pow(9,r,modulus) + sign_choice*pow(25,s,modulus)) % modulus
               for r,s in points] for sign_choice in (1,-1)]
    for values in arrays:
        unique = sorted(set(values))
        for i,x in enumerate(unique):
            for j in range(i):
                divisor = gcd(x-unique[j],modulus)
                if divisor == 1:
                    continue
                saturated = divisor
                while True:
                    next_factor = gcd(modulus,saturated*saturated)
                    if next_factor == saturated:
                        break
                    saturated = next_factor
                if saturated == modulus:
                    # All primes persist in the smaller modulus. Its exponents may fall.
                    assert 1 < divisor < modulus
                    return collision_blocks(divisor,points)
                assert gcd(saturated,modulus//saturated) == 1
                return collision_blocks(saturated,points) + collision_blocks(modulus//saturated,points)
    return [(modulus,arrays)]


def period_line_supply(base, exponent, points, cutoff, prime_flags):
    value = base**exponent - 1
    known = set()
    for p in range(2,cutoff+1):
        if prime_flags[p] and value%p == 0:
            if p > 3 and p%4 == 3:
                known.add(p)
            while value%p == 0:
                value //= p
    blocks = []
    for root in (isqrt(base),-isqrt(base)):
        for h in divisors(exponent):
            part = gcd(value,abs(cyclo(h,root)))
            value //= part
            for block,arrays in collision_blocks(part,points):
                k = 0
                remaining = block
                while remaining >= cutoff+1:
                    remaining //= cutoff+1
                    k += 1
                blocks.append((block,k,arrays))
    assert value == 1
    return known,blocks


def trace_peak(values, positions):
    counts = Counter(values[i] for i in positions)
    return max(counts.values(), default=0)


def mixed_line_315():
    verify_zero_safe_directions(DIRECTIONS_315)
    points = [(r*t,s*t) for r,s in DIRECTIONS_315
              for j in range(8) for t in (2**j,-2**j)]
    cutoff = 10**6
    flags = sieve(cutoff)
    known = set()
    blocks = []
    for base in (9,25):
        primes,unknown = period_line_supply(base,315,points,cutoff,flags)
        known.update(primes)
        blocks.extend(unknown)
    assert len(points) == 528 and len(known) == 26
    results = []
    for c in product(range(2),repeat=2):
        values = {p:[centered_value(p,c,r,s) for r,s in points] for p in known}
        bounds = []
        for z in range(7):
            survivors = [i for i in range(len(points)) if values[7][i] != z]
            known_cost = sum(trace_peak(values[p],survivors) for p in known if p != 7)
            unknown_cost = sum(k*max(trace_peak(a,survivors) for a in arr)
                               for _,k,arr in blocks)
            bounds.append(len(survivors)-known_cost-unknown_cost)
        results.append(bounds)
    expected = [[118,118,118,3,118,7,42],[115,63,79,61,53,80,52],
                [116,48,91,51,70,81,63],[119,55,10,119,5,119,119]]
    assert results == expected
    return dict(directions=len(DIRECTIONS_315),points=len(points),known=len(known),
                block_count=len(blocks),margins=results)


def beta_line_315_axis():
    value = 25**315 - 1
    head = full_head(value,9,8191)
    for p in [2,3,5]+[p for p,_ in head]:
        while value%p == 0:
            value //= p
    head_bound = bind([h for _,h in head])
    cap = (value.bit_length()-1)//14
    result = head_bound - Fraction(cap,2730)
    assert (len(head),head_bound,cap,result) == (
        17,Fraction(61061,1036800),93,Fraction(2342471,94348800))
    return dict(head=len(head),head_bound=str(head_bound),tail_cap=cap,bound=str(result))



def search_controls():
    # Existentially quantify prefix auxiliaries by assigning actual prefix ORs.
    f=make_formula(3,3,(0,1),"forward",[],9,listed=[7])
    for mask in range(1<<7):
        chosen={z for z in range(7) if mask>>z&1 and f"target,7,{z}" in f.names}
        active={f.names[f"target,7,{z}"] for z in chosen}
        zs=sorted(z for z in range(7) if f"target,7,{z}" in f.names)
        for i in range(len(zs)-1):
            if any(z in chosen for z in zs[:i+1]):
                active.add(f.names[f"aux,7,{i}"])
        ok=all(any((abs(t) in active)==(t>0) for t in clause) for clause in f.clauses)
        expected=(len(chosen)<=1 and all(native(7,(0,1),u,v) in chosen
                                          for u,v in product(range(3),repeat=2)))
        assert ok==expected
    # Include a SAT variant of the same clauses on a proper subset of cells.
    checks=0
    for subset in ([(0,0)],[(0,0),(1,0)],list(product(range(3),repeat=2))):
        vals={native(7,(0,1),u,v) for u,v in subset}
        assert (len(vals)==1)==any(all(native(7,(0,1),u,v)==z for u,v in subset)
                                    for z in range(7))
        checks+=1
    # Verify the exact affine-leaf classification including a genuine zero line.
    p=7;c=(0,1)
    layout=[{"point":[j,0],"steps":[[2,1]]} for j in range(3)]
    for (u,v),steps,allowed in classify_layout(3,3,layout):
        z=native(p,c,u,v)
        direct=all(native(p,c,u+2*i,v+i)==z for i in range(3))
        assert direct==contains_coset(p,z,steps)
    assert verify_targets(3,3,c,{7:0},9)["uncovered"]==6
    return dict(mask_checks=128,cell_subset_controls=checks,affine_leaf_checks=len(layout))


def read_targets(path):
    def pairs(items):
        table={}
        for raw,z in items:
            p=int(raw)
            if p in table or p<=3 or p%4!=3 or factors(p)!=((p,1),) or type(z) is not int or not 0<=z<p:
                raise ValueError("repeated or invalid inert prime or target")
            table[p]=z
        return table
    table=json.loads(path.read_text(),object_pairs_hook=pairs)
    if not isinstance(table,dict):
        raise ValueError("target table must be a JSON object")
    return table


def survivor_formula(table,c):
    """SAT iff an uncovered point exists. Coordinates here are the original u,v."""
    result=Formula("point")
    periods={p:(order(9,p),order(25,p)) for p in table}
    maxima=[defaultdict(int),defaultdict(int)]
    for pair in periods.values():
        for d,h in enumerate(pair):
            for q,e in factors(h):
                maxima[d][q]=max(maxima[d][q],e)
    variables={}
    for d in (0,1):
        for q,exponent in sorted(maxima[d].items()):
            for j in range(exponent):
                bits=[result.var(f"digit,{d},{q},{j},{k}") for k in range(q)]
                variables[d,q,j]=bits
                result.clauses.append(bits)
                result.at_most_one(bits,f"digit,{d},{q},{j}")
    for p,z in table.items():
        m,n=periods[p]
        reverse={5**c[1]*pow(25,b,p)%p:b for b in range(n)}
        for a in range(m):
            b=reverse.get((z-3**c[0]*pow(9,a,p))%p)
            if b is None:
                continue
            forbidden=[]
            for d,coordinate,period in ((0,a,m),(1,b,n)):
                for q,e in factors(period):
                    for j in range(e):
                        digit=coordinate//(q**j)%q
                        forbidden.append(-variables[d,q,j][digit])
            result.clauses.append(forbidden)
    return result


def sample_formula(primes,c,mode,logs,points,zero_only=()):
    """Master relaxation over a list of sampled original-coordinate pairs."""
    if set(zero_only)-set(primes):raise ValueError("zero-only prime missing from pool")
    if len(set(primes))!=len(primes):
        raise ValueError("primes must be distinct")
    f=Formula()
    by_prime={}
    for p in primes:
        if p<=3 or p%4!=3 or factors(p)!=((p,1),):
            raise ValueError("ineligible prime")
        by_prime[p]={}
        m,n=order(9,p),order(25,p)
        for u,v in points:
            z=native(p,c,u,v)
            if eligible(mode,p,m,n,z,logs,zero_only):
                by_prime[p][z]=f.var(f"target,{p},{z}")
        f.at_most_one(list(by_prime[p].values()),p)
    for u,v in points:
        f.clauses.append([by_prime[p][z] for p in primes
                          for z in [native(p,c,u,v)] if z in by_prime[p]])
    return f


def solve_clauses(clauses,node_limit):
    """Small deterministic DPLL with explicit UNKNOWN at the node limit."""
    stack = [({},clauses)]
    nodes = 0
    while stack:
        if nodes >= node_limit:
            return "UNKNOWN",None,nodes
        assignment,remaining = stack.pop()
        nodes += 1
        while remaining:
            clause = min(remaining,key=len)
            if not clause:
                break
            if len(clause) != 1:
                lit = clause[0]
                stack.append((assignment.copy(),remaining+[[-lit]]))
                stack.append((assignment,remaining+[[lit]]))
                break
            lit = clause[0]
            assignment[abs(lit)] = lit > 0
            remaining = [[x for x in row if x != -lit] for row in remaining if lit not in row]
        else:
            active = {v for v,selected in assignment.items() if selected}
            assert all(any((abs(x) in active)==(x>0) for x in row) for row in clauses)
            return "SAT",active,nodes
    return "UNSAT",None,nodes


def model_payload(names,active,kind):
    targets = {}
    digits = defaultdict(dict)
    for name,index in names.items():
        if index not in active:
            continue
        items=name.split(",")
        if items[0]=="target":
            p,z=map(int,items[1:])
            if p in targets:raise ValueError("multiple labels for a prime")
            targets[p]=z
        if items[0]=="digit":
            ax,q,j,k=map(int,items[1:])
            if j in digits[ax,q]:raise ValueError("multiple values for a digit")
            digits[ax,q][j]=k
    if kind=="targets":
        return targets
    coordinates=[(0,1),(0,1)]
    for (ax,q),values in digits.items():
        if set(values)!=set(range(len(values))):raise ValueError("incomplete digit sequence")
        value=sum(k*q**j for j,k in values.items())
        coordinates[ax]=crt(*coordinates[ax],value,q**len(values))
    return [v for v,_ in coordinates]


def ce_search(primes,c,mode,logs,round_cap,node_cap,native_cap,zero_only=()):
    """Master and survivor decision with finite native-row and DPLL budgets."""
    points=[(0,0)]
    visits=0
    for i in range(1,round_cap+1):
        formula=sample_formula(primes,c,mode,logs,points,zero_only)
        state,model,nodes=solve_clauses(formula.clauses,node_cap)
        visits+=nodes
        if state!="SAT":
            return dict(verdict="NO" if state=="UNSAT" else "UNKNOWN",
                        phase="master",rounds=i,nodes=visits)
        table=model_payload(formula.names,model,formula.kind)
        assert all(any(native(p,c,u,v)==z for p,z in table.items()) for u,v in points)
        if sum(order(9,p)+order(25,p) for p in table)>native_cap:
            return dict(verdict="UNKNOWN",phase="oracle native-row limit",rounds=i,nodes=visits)
        formula=survivor_formula(table,c)
        state,model,nodes=solve_clauses(formula.clauses,node_cap)
        visits+=nodes
        if state=="UNKNOWN":
            return dict(verdict=state,phase="oracle",rounds=i,nodes=visits)
        if state=="UNSAT":
            return dict(verdict="COVER",targets=table,rounds=i,nodes=visits)
        point=tuple(model_payload(formula.names,model,formula.kind))
        assert point not in points and all(native(p,c,*point)!=z for p,z in table.items())
        points.append(point)
    return dict(verdict="UNKNOWN",phase="round limit",rounds=round_cap,nodes=visits)


def decoded_model(path,solver_output):
    """Decode positive DIMACS v-lines or a plain assignment line in common solvers' model files."""
    model=set()
    raw_model=solver_output.read_text()
    if not raw_model.strip() or any(word in raw_model.upper() for word in ("UNSAT","UNKNOWN")):
        raise ValueError("a satisfying model is required")
    for line in raw_model.splitlines():
        fields=line.split()
        if not fields:continue
        if fields[0]=="v":fields=fields[1:]
        elif not fields[0].lstrip("-").isdigit():continue
        model.update(int(v) for v in fields if int(v)>0)
    lines=path.read_text().splitlines()
    kind="targets"
    for line in lines:
        if line.startswith("c kind "):
            kind=line.split()[2]
        if line and line[0] not in "cp":
            clause=[int(v) for v in line.split() if v != "0"]
            if not any((abs(v) in model)==(v>0) for v in clause):
                raise ValueError("supplied model fails a DIMACS clause")
    names={}
    for line in lines:
        fields=line.split()
        if len(fields)==3 and fields[0]=="c" and fields[1].isdigit():
            names[fields[2]]=int(fields[1])
    return model_payload(names,model,kind)


def centered_value(p,c,r,s):
    return (sign(3,p)**c[0]*pow(9,r,p)+sign(5,p)**c[1]*pow(25,s,p))%p


def centered_miss(table,c,params,cell_cap):
    for p in table:
        if p not in params:
            params[p] = (order(9,p),order(25,p))
    n3 = lcm(*(params[p][0] for p in table))
    n5 = lcm(*(params[p][1] for p in table))
    def misses(point):
        return all(centered_value(p,c,*point) != z for p,z in table.items())
    probes = ((1,0),(0,1),(1,1),(1,2),(2,1),(-1,1),(1,-1))
    witness = next((pt for pt in probes if misses(pt)),None)
    if witness is not None:
        return "MISS",witness
    if n3*n5 > cell_cap:
        return "UNKNOWN",None
    witness = next((pt for pt in product(range(n3),range(n5)) if misses(pt)),None)
    if witness == (0,0):
        witness = (n3,0)
    return ("COVER",None) if witness is None else ("MISS",witness)


def possible_zero_primes(table,c,witness,factor_bits):
    r,s = witness
    size = max(4*max(r,0)+5*max(-s,0),4*max(-r,0)+5*max(s,0)) + 1
    if size > factor_bits:
        return None,None
    left = 9**max(r,0)*25**max(-s,0)
    right = 9**max(-r,0)*25**max(s,0)
    delta = abs(left-right)
    assert delta > 0
    choices = [p for p,_ in factors(delta) if p > 3 and p%4 == 3 and p not in table
               and centered_value(p,c,r,s) == 0]
    return delta,choices


def zero_closure(c,start,round_cap,cell_cap,factor_bits):
    table = start.copy()
    history = []
    params = {}
    for current in range(round_cap+1):
        state,witness = centered_miss(table,c,params,cell_cap)
        if state == "UNKNOWN":
            return dict(verdict=state,reason="native torus limit",history=history)
        if state == "COVER":
            return dict(verdict=state,targets=table,history=history)
        delta,choices = possible_zero_primes(table,c,witness,factor_bits)
        if choices is None:
            return dict(verdict="UNKNOWN",reason="factor bit budget",point=witness,history=history)
        history.append(dict(point=witness,delta=delta,eligible=choices))
        if not choices:
            return dict(verdict="NO",reason="point admits no additional zero prime",history=history)
        if current == round_cap:
            return dict(verdict="UNKNOWN",reason="round limit",history=history)
        table.update({p:0 for p in choices})


def zero_completion(c,start,k,cell_cap,factor_bits,node_cap):
    """Search for at most k *additional* zero targets. UNKNOWN preserves resource limits."""
    params={p:(order(9,p),order(25,p)) for p in start}
    nodes=0
    def visit(table,budget):
        nonlocal nodes
        nodes+=1
        if node_cap is not None and nodes>node_cap:
            return {"verdict":"UNKNOWN","reason":"node limit"}
        state,witness = centered_miss(table,c,params,cell_cap)
        if state == "UNKNOWN":
            return {"verdict":state,"reason":"native torus limit"}
        if state == "COVER":
            return {"verdict":state,"targets":table}
        r,s = witness
        if budget==0:
            return {"verdict":"NO","point":[r,s],"reason":"zero-prime budget exhausted"}
        delta,candidates = possible_zero_primes(table,c,witness,factor_bits)
        if candidates is None:
            return {"verdict":"UNKNOWN","point":[r,s],"reason":"factor bit budget"}
        branches={}
        for p in candidates:
            child=visit(dict(table)|{p:0},budget-1)
            if child["verdict"]=="COVER":return child
            branches[p]=child
        result="UNKNOWN" if any(b["verdict"]=="UNKNOWN" for b in branches.values()) else "NO"
        return {"verdict":result,"point":[r,s],"delta":delta,"branches":branches}
    result=visit(start,k)
    return {"nodes":nodes,"result":result}


def symbolic_controls():
    # Check existential auxiliaries by a constructive satisfying assignment for each one-hot digit choice.
    checked=0
    for c in product(range(2),repeat=2):
        for table in ({7:0},{7:2},{7:0,11:2},{7:3,19:2}):
            f=survivor_formula(table,c)
            n3=lcm(*(order(9,p) for p in table))
            n5=lcm(*(order(25,p) for p in table))
            for u,v in product(range(n3),range(n5)):
                assignment=set()
                for name,index in f.names.items():
                    bits=name.split(",")
                    if bits[0]=="digit":
                        d,q,j,k=map(int,bits[1:])
                        if (u,v)[d]//q**j%q==k:assignment.add(index)
                    elif bits[:2]==["aux","digit"]:
                        d,q,j,k=map(int,bits[2:])
                        if (u,v)[d]//q**j%q<=k:assignment.add(index)
                ok=all(any((abs(lit) in assignment)==(lit>0) for lit in clause) for clause in f.clauses)
                assert ok==all(native(p,c,u,v)!=z for p,z in table.items())
                checked+=1
    c=(0,1)
    table={p:centered_value(p,c,*point) for p,point in zip((19,23,67),((1,0),(0,1),(1,1)))}
    result=zero_completion(c,table,2,30000,40,1000)
    assert result["result"]["verdict"]=="NO" and result["nodes"]>1
    simple=zero_completion((0,0),{},1,1000,40,1000)
    assert simple["result"]["verdict"]=="NO" and not simple["result"]["branches"]
    closure = zero_closure(c,table,3,30000,40)
    assert closure["verdict"] == "NO" and closure["history"][0]["eligible"] == [7]
    limited = zero_closure(c,table,0,30000,40)
    assert limited["verdict"] == "UNKNOWN"
    searches=[target_search([7,19],q,"either",[],100,200) for q in product(range(2),repeat=2)]
    assert all(job["verdict"]=="NO" for job in searches)
    typed=make_formula(3,3,(0,1),"either",[],9,listed=[7],zero_only={7})
    assert {k for k in typed.names if k.startswith("target,")} == {"target,7,0"}
    assert ce_search([7],(0,1),"either",[],20,1000,100,zero_only={7})["verdict"]=="NO"
    cegars=[ce_search([7,19],q,"either",[],100,10000,1000) for q in product(range(2),repeat=2)]
    assert all(job["verdict"]=="NO" for job in cegars)
    assert ce_search([7,19],c,"either",[],0,100,100)["verdict"]=="UNKNOWN"
    return dict(survivor_assignments=checked,zero_branch_control=result,zero_closure=closure,cegar=cegars,
                target_search_controls=searches)


def target_search(primes,c,mode,logs,cell_limit,node_limit,zero_only=()):
    """Exact finite-support witness branching. Large verification obligations give UNKNOWN."""
    if set(zero_only)-set(primes):raise ValueError("zero-only prime missing from pool")
    if len(set(primes)) != len(primes):
        raise ValueError("primes must be distinct")
    periods = {}
    for p in primes:
        if p <= 3 or p%4 != 3 or factors(p) != ((p,1),):
            raise ValueError("invalid prime")
        periods[p] = (order(9,p),order(25,p))
    # Centered coordinates define the same integer witness for every candidate prime.
    def children(table,point):
        for p in primes:
            if p in table:
                continue
            z = centered_value(p,c,*point)
            if eligible(mode,p,*periods[p],z,logs,zero_only):
                yield dict(table) | {p:z}

    nodes = 0
    incomplete = False
    stack = [iter([{}])]
    while stack:
        table = next(stack[-1],None)
        if table is None:
            stack.pop()
            continue
        if nodes >= node_limit:
            return {"verdict":"UNKNOWN","reason":"node limit","nodes":nodes,"targets":None}
        nodes += 1
        state,point = centered_miss(table,c,periods,cell_limit)
        if state == "COVER":
            return {"verdict":state,"nodes":nodes,"targets":table}
        if state == "UNKNOWN":
            incomplete = True
        else:
            stack.append(children(table,point))
    return {"verdict":"UNKNOWN" if incomplete else "NO","nodes":nodes,"targets":None}


def choose_pool(args):
    if args.pool_file is not None:
        return json.loads(args.pool_file.read_text())
    return args.primes


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="action",required=True)
    run=sub.add_parser("verify")
    run.add_argument("--part",choices=["all","history","controls","panel","towers","audit","relations","lines"],default="all")
    run.add_argument("--fibrekit",help="optional path to the unmodified frozen fibrekit.py")
    cnf=sub.add_parser("cnf")
    cnf.add_argument("--periods",type=int,nargs=2,required=True,metavar=("N3","N5"))
    cnf.add_argument("--parity",choices=["00","01","10","11"],required=True)
    cnf.add_argument("--mode",choices=["native","forward","reverse","either","logs","reverse-logs"],default="forward")
    cnf.add_argument("--logs",type=int,nargs="*",default=[])
    cnf.add_argument("--primes",type=int,nargs="*",default=None,help="optional explicit pool restriction")
    cnf.add_argument("--cell-limit",type=int,default=100000)
    cnf.add_argument("--layout",type=Path,help="JSON array of affine leaves, each certified by one prime")
    check=sub.add_parser("check")
    check.add_argument("--periods",type=int,nargs=2,required=True)
    check.add_argument("--parity",choices=["00","01","10","11"],required=True)
    check.add_argument("--targets",type=Path,required=True,help='JSON object {"prime": target, ...}')
    check.add_argument("--cell-limit",type=int,default=100000)
    oracle=sub.add_parser("oracle",help="survivor CNF; UNSAT certifies the supplied fixed targets cover")
    oracle.add_argument("--targets",type=Path,required=True)
    oracle.add_argument("--parity",choices=["00","01","10","11"],required=True)
    sample=sub.add_parser("samples",help="target master CNF over an explicitly sampled set of cells")
    sample_pool=sample.add_mutually_exclusive_group(required=True)
    sample_pool.add_argument("--primes",type=int,nargs="+")
    sample_pool.add_argument("--pool-file",type=Path,help="JSON list of inert primes")
    sample.add_argument("--parity",choices=["00","01","10","11"],required=True)
    sample.add_argument("--points",type=Path,required=True)
    sample.add_argument("--mode",choices=["native","forward","reverse","either","logs","reverse-logs"],default="forward")
    sample.add_argument("--logs",type=int,nargs="*",default=[])
    dec=sub.add_parser("decode",help="decode positive literals of a satisfying solver model")
    dec.add_argument("--cnf",type=Path,required=True)
    dec.add_argument("--model",type=Path,required=True)
    zero=sub.add_parser("zero-search",help="exact branching over unrestricted inert zero primes, given depth")
    zero.add_argument("--targets",type=Path,required=True)
    zero.add_argument("--parity",choices=["00","01","10","11"],required=True)
    zero.add_argument("--max-zeros",type=int,required=True)
    zero.add_argument("--cell-limit",type=int,default=100000)
    zero.add_argument("--factor-bits",type=int,default=40)
    zero.add_argument("--node-limit",type=int,default=10000)
    closure=sub.add_parser("zero-closure",help="saturate missed cells with all possible zero primes")
    closure.add_argument("--targets",type=Path,required=True)
    closure.add_argument("--parity",choices=["00","01","10","11"],required=True)
    closure.add_argument("--max-rounds",type=int,default=20)
    closure.add_argument("--cell-limit",type=int,default=100000)
    closure.add_argument("--factor-bits",type=int,default=40)
    pool=sub.add_parser("pool",help="emit a complete bounded alignment supply as a JSON prime list")
    pool.add_argument("--max-period",type=int,required=True)
    pool.add_argument("--mode",choices=["forward","reverse","either"],default="either")
    job=sub.add_parser("search",help="pure Python fixed-target search with explicit resource limits")
    group=job.add_mutually_exclusive_group(required=True)
    group.add_argument("--primes",type=int,nargs="+")
    group.add_argument("--pool-file",type=Path)
    job.add_argument("--parity",choices=["00","01","10","11"],required=True)
    job.add_argument("--mode",choices=["native","forward","reverse","either","logs","reverse-logs"],default="either")
    job.add_argument("--logs",type=int,nargs="*",default=[])
    job.add_argument("--cell-limit",type=int,default=100000)
    job.add_argument("--node-limit",type=int,default=10000)
    ce=sub.add_parser("cegar",help="built-in exact master/survivor loop for a specified prime pool")
    group=ce.add_mutually_exclusive_group(required=True)
    group.add_argument("--primes",type=int,nargs="+")
    group.add_argument("--pool-file",type=Path)
    ce.add_argument("--parity",choices=["00","01","10","11"],required=True)
    ce.add_argument("--mode",choices=["native","forward","reverse","either","logs","reverse-logs"],default="either")
    ce.add_argument("--logs",type=int,nargs="*",default=[])
    ce.add_argument("--max-rounds",type=int,default=50)
    ce.add_argument("--node-limit",type=int,default=1000,help="per master or oracle formula")
    ce.add_argument("--native-limit",type=int,default=100000,help="sum of the two orders over the oracle support")
    for action in (cnf,sample,job,ce):
        action.add_argument("--zero-only",type=int,nargs="*",default=[],help="restrict these listed primes to target zero")
    args=parser.parse_args()
    if args.action=="cegar":
        result=ce_search(choose_pool(args),tuple(map(int,args.parity)),args.mode,args.logs,
                         args.max_rounds,args.node_limit,args.native_limit,set(args.zero_only))
        print(json.dumps(result))
        return
    if args.action=="pool":
        if args.max_period<1:raise ValueError("positive maximum period required")
        rows=catalogue(args.max_period)
        primes=[p for p,m,n,k,j in rows if args.mode=="either"
                or (args.mode=="forward" and k is not None) or (args.mode=="reverse" and j is not None)]
        print(json.dumps(sorted(primes)))
        return
    if args.action=="search":
        data=target_search(choose_pool(args),tuple(map(int,args.parity)),args.mode,args.logs,
                           args.cell_limit,args.node_limit,set(args.zero_only))
        print(json.dumps(data))
        return
    if args.action=="decode":
        print(json.dumps(decoded_model(args.cnf,args.model)))
        return
    if args.action in ("oracle","samples"):
        c=tuple(map(int,args.parity))
        f=(survivor_formula(read_targets(args.targets),c) if args.action=="oracle" else
           sample_formula(choose_pool(args),c,args.mode,args.logs,json.loads(args.points.read_text()),set(args.zero_only)))
        for line in f.dimacs():print(line)
        return
    if args.action=="zero-closure":
        if args.max_rounds<0:raise ValueError("negative round budget")
        print(json.dumps(zero_closure(tuple(map(int,args.parity)),read_targets(args.targets),
                                      args.max_rounds,args.cell_limit,args.factor_bits)))
        return
    if args.action=="zero-search":
        if args.max_zeros<0:raise ValueError("negative depth")
        print(json.dumps(zero_completion(tuple(map(int,args.parity)),read_targets(args.targets),
                                         args.max_zeros,args.cell_limit,args.factor_bits,args.node_limit)))
        return
    if args.action=="check":
        table=read_targets(args.targets)
        print(json.dumps(verify_targets(*args.periods,tuple(map(int,args.parity)),table,args.cell_limit)))
        return
    if args.action=="cnf":
        f=make_formula(*args.periods,tuple(map(int,args.parity)),args.mode,args.logs,
                       args.cell_limit,args.primes,json.loads(args.layout.read_text()) if args.layout else None,set(args.zero_only))
        for line in f.dimacs():
            print(line)
        return
    def event(name,fun):
        start=time.perf_counter()
        data=fun()
        print(json.dumps({"part":name,"result":data,"seconds":round(time.perf_counter()-start,6)},
                         ensure_ascii=False),flush=True)
        return data
    if args.part in ("all","history"):
        event("historical_seeds",exceptions)
        event("historical_congruences_and_minimum",historical_controls)
    if args.part in ("all","controls"):
        event("native_geometry",lambda:controls(args.fibrekit))
        event("cnf_controls",search_controls)
        event("simultaneous_unit_axes",axis_adverse)
        event("symbolic_and_zero_search_controls",symbolic_controls)
    if args.part in ("all","towers"):
        def all_arms():
            flags=sieve(10000000)
            return [tower(d,b,flags) for d,b in ((3,10000),(5,1000000),(7,10000000))]
        event("unbounded_period_towers",all_arms)
        event("at_most_three_periods",three_periods)
        event("prime_power_product_depths",prime_power_depths)
    if args.part in ("all","panel"):
        start=time.perf_counter()
        rows=catalogue(32767)
        assert len(rows)==3794
        assert row_hash([(p,m,n) for p,m,n,k,j in rows if k is not None])=="128f5f5679e3adcb7e7111d44965f7e5c0ceaff9cb9553aa06b179ae6b8563ac"
        assert row_hash([(p,m,n) for p,m,n,k,j in rows if j is not None])=="8e76c00745edc15206a5e0da236e8830cb8a57dc999c357626d42645732e4047"
        print(json.dumps({"part":"complete_alignment_catalogue","count":len(rows),
                          "seconds":round(time.perf_counter()-start,6)}),flush=True)
        event("forward",lambda:forward_panel(rows))
        event("reverse",lambda:inverse_panel(rows))
        event("residual_input_necessary_gate",lambda:mixed_candidate_gate(rows))
        event("coherent_forward",lambda:coherent(rows))
        event("coherent_reverse",lambda:coherent(rows,True))
    if args.part in ("all","lines"):
        event("mixed_315_line_supply",mixed_line_315)
        event("beta_315_axis",beta_line_315_axis)
    if args.part in ("all","relations"):
        event("two_exponent_scaling_relations",common_relations)
    if args.part in ("all","audit"):
        event("second_arithmetic_enumeration",polynomial_audit)


if __name__=="__main__":
    main()
