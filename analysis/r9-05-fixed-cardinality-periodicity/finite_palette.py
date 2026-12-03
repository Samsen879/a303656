#!/usr/bin/env python3
"""Independent reference for a finite-prime, all-depth conductor theorem.

This never labels P-safe as a sum of two squares. Only standard library.
"""
from math import gcd, lcm, prod
import json


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def factors(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def order(a, m):
    if m == 1:
        return 1
    require(gcd(a, m) == 1, "order of nonunit")
    phi = prod((p-1)*p**(e-1) for p,e in factors(m).items())
    d = phi
    for p in factors(phi):
        while d % p == 0 and pow(a, d//p, m) == 1:
            d //= p
    require(pow(a,d,m)==1, "bad order")
    return d


def vp(n, p):
    if n == 0:
        return None
    n = abs(n)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def power_minus_one_vp(a, d, p):
    e, pk = 0, p
    while pow(a,d,pk)==1:
        e += 1
        pk *= p
    return e


def data(primes):
    primes = sorted(set(primes))
    require(all(p%4==3 and factors(p)=={p:1} for p in primes), "not inert primes")
    L0 = lcm(*(order(5,p) for p in primes)) if primes else 1
    h0 = {p:power_minus_one_vp(5,L0,p) for p in primes}
    L = L0 * prod(p for p in primes if h0[p]%2)
    h = {p:power_minus_one_vp(5,L,p) for p in primes}
    require(all(x>0 and x%2==0 for x in h.values()), "depth parity")
    h2 = 2+vp(L,2)
    require(power_minus_one_vp(5,L,2)==h2, "2-adic LTE")
    R = prod(primes)
    M = 2**h2 * prod(p**h[p] for p in primes)
    gamma = h.get(3,0)
    C = gamma + order(3,M//3**gamma)
    require(order(5,M)==L, "exact period")
    return {"P":primes,"L0":L0,"h0":h0,"L":L,"h":h,"h2":h2,
            "R":R,"M":M,"gamma":gamma,"C":C,"D":L,
            "c_max":C-1,"d_max":4*L*R-1}


def low_bad(r, a):
    k = vp(r,2)
    if k is not None and k <= a['h2']-2 and (r//2**k)%4==3:
        return True
    for p,h in a['h'].items():
        e = vp(r,p)
        if e is not None and e < h and e%2:
            return True
    return False


def q4_bad(r):
    k = vp(r,2)
    return k is not None and (r//2**k)%4==3


def full_bad(r, a):
    return q4_bad(r) or any((e:=vp(r,p)) is not None and e%2 for p in a['P'])


def smooth(n, c, d, a):
    """Construct the exact finite t promised by the proof, including r=0."""
    r = n-3**c-5**d
    require(not low_bad(r,a), "smoothing precondition")
    L = a['L']
    g = 5**L
    h2 = a['h2']
    u2 = ((g-1)//2**h2)%4
    k = vp(r,2)
    if k is not None and k <= h2-2:
        allowed2 = set(range(4))
    elif k == h2-1:
        z = (r//2**k)%4
        allowed2 = {t for t in range(4) if (z-2*u2*t)%4==1}
    else:
        z = (r//2**h2)%4
        allowed2 = {((z-1)*pow(u2,-1,4))%4}
    allowed = {}
    for p,h in a['h'].items():
        e = vp(r,p)
        if e is not None and e < h:
            allowed[p] = set(range(1,p))
        else:
            u = ((g-1)//p**h)%p
            z = (r//p**h)%p
            forbid = z*pow(pow(5,d,p)*u,-1,p)%p
            allowed[p] = set(range(1,p))-{forbid}
        require(allowed[p], "CRT residue empty")
    ts = [t for t in range(4*a['R']) if t%4 in allowed2 and
          all(t%p in allowed[p] for p in a['P'])]
    require(ts, "CRT failed")
    t = ts[0]
    d2 = d+L*t
    r2 = n-3**c-5**d2
    require(r2 != 0, "zero was not smoothed")
    require(not full_bad(r2,a), "smoothing conclusion")
    require(vp(r2,2)<=h2, "2-depth not bounded")
    require(all(vp(r2,p)<=h for p,h in a['h'].items()), "odd depth not bounded")
    return {"n":n,"c":c,"d":d,"r":r,"t":t,"new_d":d2,"new_r":r2,
            "old_valuations":{p:vp(r,p) for p in [2]+a['P']},
            "new_valuations":{p:vp(r2,p) for p in [2]+a['P']},
            "old_q4_bad":q4_bad(r),"new_q4_bad":q4_bad(r2),
            "active_after":3**c+5**d2<=n}


def finite_phase_classifier(a):
    """Full exponent set is generated modulo M; stop once safe residues cover M."""
    M = a['M']
    all_bits = (1<<M)-1
    good = sum(1<<r for r in range(M) if not low_bad(r,a))
    remaining = all_bits
    certificates = []
    seen_shifts = set()
    for c in range(a['C']):
        x = pow(3,c,M)
        for d in range(a['D']):
            s = (x+pow(5,d,M))%M
            if s in seen_shifts:
                continue
            seen_shifts.add(s)
            mask = ((good<<s)|(good>>(M-s)))&all_bits
            new = remaining & mask
            if new:
                certificates.append({"c":c,"d":d,"shift_mod_M":s,
                                     "new_residues":new.bit_count()})
                remaining ^= new
            if not remaining:
                return {"covered_classes":[],"escape_phase_certificates":certificates,
                        "processed_distinct_shifts":len(seen_shifts)}
    return {"covered_classes":[r for r in range(M) if (remaining>>r)&1],
            "escape_phase_certificates":certificates,
            "processed_distinct_shifts":len(seen_shifts)}


def replay():
    output = {"status":"PASS", "scope":"finite-palette conductor, not A303656 proof",
              "panels":[], "smoothing_cases":0}
    for ps in [[],[3],[7],[3,7],[3,11]]:
        a = data(ps)
        z = finite_phase_classifier(a)
        require(not z['covered_classes'], "unexpected genuine AP counterexample")
        output['panels'].append({"data":a,"classifier":z})
        # Covers positive, zero and signed residuals; no finite n conjecture scan.
        for c,d in [(0,0),(1,2),(3,0),(2,3)]:
            for r in range(-120,121):
                if not low_bad(r,a):
                    smooth(3**c+5**d+r,c,d,a)
                    output['smoothing_cases'] += 1
    a = data([3,7])
    n = 2+2**3*3**3*7**3*5**169
    output['high_depth_active_control'] = smooth(n,0,0,a)
    require(output['high_depth_active_control']['active_after'],"height control inactive")
    output['zero_control'] = smooth(28,1,2,a)
    output['duplicate_shift_control'] = smooth(28,3,0,a)
    # P+Q4 safe is NOT an actual sum of squares: both unselected inert primes are odd.
    r = 209
    require(not full_bad(r,a) and factors(r)=={11:1,19:1}, "outside-palette countercontrol")
    output['P_safe_not_norm'] = {"n":211,"c":0,"d":0,"residual":209,
                               "factorization":{"11":1,"19":1},
                               "original_representation":[3,14,0,1]}
    require(3**2+14**2+3**0+5**1==211, "positive control")
    return output


if __name__ == '__main__':
    result = replay()
    print(json.dumps(result,ensure_ascii=False,indent=2))
