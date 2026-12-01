#!/usr/bin/env python3
"""Exact arithmetic replay of the N1 real-window gate, conditional on its lemmas."""
import argparse
import json
from bisect import bisect_right
from copy import deepcopy
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt, lcm

G, SCALE = 10**12, 10**18
BASE, TARGET = 224201585006408, 224202369437801
D, H = 10**6, 2**29
PANEL = 2**34
PI_INV2 = Q(2500, 24649)
C_RATE = Q(693147, 10**6)
EPS, F = Q(1, 2**220), 1+Q(1, SCALE)
RULE = "floor(2X)-floor(X)"
A = 1/(1-Q(291803558458345998, 10**24))
BETA = A*Q(271772074279126736580-759407019371064967, 10**24)

# name, log2(X0)=(mantissa << shift), w, recipe, expected total ticks
SAMPLES = (
    ("2177", 11, 72, "43/250", "old76", 781527900),
    ("2181-before", 1334, 65, "1721/10000", "old-log", 784744738),
    ("2181", 1335, 65, "1721/10000", "old-log", 784379618),
    ("2186-s75", 1, 75, "1735/10000", "overlap", 862623018),
    ("2186-before", 149, 68, "172/1000", "overlap", 786716743),
    ("2186", 75, 69, "172/1000", "overlap", 783532513),
    ("2193-s75", 1, 75, "1735/10000", "two-panel", 829877690),
    ("2193-before", 140, 68, "1727/10000", "two-panel", 785387582),
    ("2193", 141, 68, "863/5000", "two-panel", 781957879),
)
POLICY = {
    "old76": (Q("50.8"), Q("12.6"), 10**6),
    "old-log": (Q("51.13"), Q("15.56"), G),
    "overlap": (Q("50.8"), Q("15.5"), G),
    "two-panel": (Q("50.8"), Q("15.5"), G),
    "refund": (Q("50.8"), Q("12.6"), 1),
}


def need(test, what):
    if not test:
        raise ValueError(what)


def floor(x):
    return x.numerator//x.denominator


def ceil(x):
    return -floor(-x)


def grid(bounds, den):
    return Q(floor(bounds[0]*den), den), Q(ceil(bounds[1]*den), den)


@lru_cache(maxsize=1024)
def log_bounds(x):
    """Scale by 2**k first, then sum atanh with a geometric tail bound."""
    x = Q(x)
    need(x > 0, "log domain")
    k = x.numerator.bit_length()-x.denominator.bit_length()
    scale = Q(2)**k
    if x < scale:
        k, scale = k-1, scale/2
    lo, hi = atanh_log(x/scale)
    a, b = atanh_log(Q(2))
    if k < 0:
        a, b = b, a
    return lo+k*a, hi+k*b


@lru_cache(maxsize=1024)
def atanh_log(x):
    need(1 <= x <= 2, "atanh scale")
    u = (x-1)/(x+1)
    n = 36
    a = 2*sum(u**(2*j+1)/(2*j+1) for j in range(n))
    return a, a+2*u**(2*n+1)/((2*n+1)*(1-u*u))


def root_upper(x, den):
    need(x >= 0 and den > 0, "square-root domain")
    return Q(isqrt(floor(x*den**2))+1, den)


def root_lower_integer(z, a, b):
    r = z**a
    for _ in range(b):
        r = isqrt(r)
    need(r > 0 and r**(2**b) <= z**a < (r+1)**(2**b), "integer root")
    return r


def enclose(bounds, proven, what):
    lo, hi = bounds
    need(lo <= proven[0] <= proven[1] <= hi, what)
    return lo, hi


def power_ceiling(x, upper, what, k=2):
    need(upper >= 0 and upper**k >= x >= 0, what)
    return upper


def nth_root_upper(x, k, den):
    v = floor(x*den**k)
    lo, hi = 0, 1 << ((v.bit_length()+k-1)//k)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**k > v:
            hi = mid
        else:
            lo = mid
    return Q(hi, den)


def two_band(total_x, total_y, cap_x_last, cap_y_first):
    """Return the two squared summands for the corner regime."""
    x, y, a, b = map(Q, (total_x, total_y, cap_x_last, cap_y_first))
    need(x > 0 and y > 0 and a >= 0 and b >= 0 and a*y+b*x <= x*y,
         "capped norm fractions exceed 1 or outside domain")
    return (x-a)*b, a*(y-b)


def fill(weights, caps, total):
    """Solve sum min(cap_i, rate*weight_i)=total using exact rationals."""
    remaining, mass = total, sum(weights)
    for cap, w in sorted(zip(caps, weights), key=lambda pair: pair[0]/pair[1]):
        if remaining*w <= cap*mass:
            return tuple(min(b, a*remaining/mass) for a, b in zip(weights, caps))
        remaining, mass = remaining-cap, mass-w
    raise ValueError("infeasible clipped sum")


def band_max(total_x, total_y, x_caps, y_caps):
    """Exact maximum as a sum of square roots, one radicand per band."""
    x, y = Q(total_x), Q(total_y)
    a, b = tuple(map(Q, x_caps)), tuple(map(Q, y_caps))
    need(len(a) == len(b) and min((x, y, *a, *b)) >= 0, "band cap domain")
    active = [i for i, (s, t) in enumerate(zip(a, b)) if s*t > 0]
    aa, bb = [a[i] for i in active], [b[i] for i in active]
    x, y = min(x, sum(aa)), min(y, sum(bb))
    out = [Q(0)]*len(a)
    if x*y == 0:
        return tuple(out)
    common = [min(s, t*x/y) for s, t in zip(aa, bb)]
    overlap = sum(common)
    if overlap >= x:
        # A proportional feasible allocation saturates Cauchy–Schwarz.
        xx = [c*x/overlap for c in common]
        yy = [s*y/x for s in xx]
    else:
        xx, yy = fill(bb, aa, x), fill(aa, bb, y)
    for i, s, t in zip(active, xx, yy):
        out[i] = s*t
    return tuple(out)


def pi_audit():
    def partial(q, n):
        return sum(Q((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(n))
    # Machin and alternating remainders. Even term count gives a lower sum.
    lo = 16*partial(5, 8)-4*partial(239, 3)
    need(lo > Q(157, 50) and PI_INV2*Q(157, 50)**2 == 1, "inverse pi")
    need(Q(155939737338825054521745, 695533608) < BASE, "base ticks")


def overlap_constants():
    # H_Z - H_floor(Z/2)/2 + 3 H_floor(Z/4)/2 exceeds
    # 2 log Z - (1/2 + 5 log(2)/2) for Z>=4.
    need(Q(1, 2)+Q(5, 2)*log_bounds(2)[1] < Q(9, 4), "harmonic subtraction")
    need(2*Q(10, 9)**2+2*Q(3, 8)*Q(5, 3)**2 == Q(1475, 324), "3,5 transients")
    # For L=log C>1 and C >= 2Z the numerator 2 Sy-2 log Z+9/4
    # exceeds 4a, an upper bound for its derivative w.r.t. L.
    a = Q(891, 500)
    need(4*a > 2 and 4*a-2+Q(9, 4) > 4*a, "overlap monotonicity")


def window_size(x):
    return floor(2*x)-floor(x)


def window_gate(x, z, rule, head_sup=1):
    need(rule == RULE, "wrong window endpoints")
    # From log q < (26/25)Z and log 2 > 69/100.
    need(Q(104, 69)*z+230 < Q(x, 2), "q/sqrt(X) endpoint")
    need(Q(x, 32) > 10*2**33+320, "shared-clock endpoint")
    need(1000*(1+Q(1, 2**230)) < 1024, "lattice endpoint")
    # N(X)>X-1, so X/N(X)<F if X>1+SCALE. Use a small comparison.
    need(2**min(x, 64) > SCALE+1 and head_sup**2*F/2**230 < Q(1, SCALE),
         "two window ticks")


@lru_cache(maxsize=1)
def inert_primes():
    prime = bytearray(b'\1')*(D+1)
    for p in range(2, isqrt(D)+1):
        if prime[p]:
            prime[p*p:D+1:p] = b'\0'*((D-p*p)//p+1)
    return tuple(p for p in range(7, D+1, 4) if prime[p])


@lru_cache(maxsize=1)
def panel_audit():
    """Numerical parts of the tilt and order estimates in #2193."""
    dl = grid(log_bounds(D), G)[0]
    bl, bh = grid(log_bounds(PANEL), G)
    small = sum(ceil((nth_root_upper(Q(p), 10, 10**6)-1)*G/p)
                for p in inert_primes())
    need(small < 928000000000, "tilted one-million mass")
    lo, hi = dl/10, bh/10
    integ = sum((hi**n-lo**n)/(n*factorial(n)) for n in range(1, 25))
    integ += hi**25/(factorial(25)*(1-hi/26))
    e = Q(3, 125)/dl
    v = Q(12, 5)
    need(Q(928, 1000)+(Q(1, 2)+e)*integ+6*e/dl < v, "tilted AP tail")
    exp_up = sum(v**j/factorial(j) for j in range(25))
    exp_up += v**25/(factorial(25)*(1-v/26))
    need(exp_up < Q(111, 10), "tilted exponential")
    u, v = [nth_root_upper(Q(p), 10, 10**6) for p in (2, 3)]
    need((1+u**2+u**3/2)/Q(5, 2)*sum((v/3)**j for j in range(4))/Q(40, 27)
         < Q(7, 6), "tilted 2,3 weights")
    need(0 < bl <= bh and Q(761, 100)*bh < Q(67, 5)**2 and
         Q(67, 5)*Q(111, 10)*Q(7, 6) < 174 and Q(67, 5) < 14 and
         Q(4, 3)*52 < 9**2,
         "tilted and ordinary mass caps")
    ell = 1
    for n in range(1, 32):
        ell = lcm(ell, 3**n-1)
        if n >= 20:
            need(log_bounds(ell)[1] < Q(9*n*n, 25), "finite lcm order bridge")
    need(3**20 < PANEL and Q(61, 100)**2 > Q(18, 49), "order cutoff")
    need(18*Q(1000001, 1000000)**2*Q(51, 50)*Q(22, 7)*Q(61, 100) < 36,
         "order bridge constant")
    return small


@lru_cache(maxsize=1)
def finite_masses():
    ps = inert_primes()
    clock = sorted((a*3**j, 1 if a == 1 else 4)
                   for a in (1, 4, 8) for j in range(4))
    bins, number, small, small_number = [0]*30, 0, 0, 0

    def visit(d, start):
        # Visit each square-free product of primes >=7 once, then add its
        # admissible 2,3 powers, rather than walking twelve copies of the tree.
        nonlocal number, small, small_number
        for mult, weight in clock:
            t = mult*d
            if t > H:
                break
            v = G*weight//t
            bins[(t-1).bit_length()] += v
            number += 1
            if t <= D:
                small += v
                small_number += 1
        for i in range(start, bisect_right(ps, H//d, start)):
            visit(d*ps[i], i+1)

    visit(1, 0)
    need((number, sum(bins)) == (32296486, 9582433514834), "core census")
    need((small_number, small) == (177500, 8462460465035), "one-million census")
    return bins, Q(small, G)


def ap_mass(left, right_lower, on):
    """Lower bound for reciprocal inert primes, using BMOR as input."""
    a, b = left
    if right_lower <= b:
        return Q(0)

    def error(v):
        return (Q(1, 840) if v >= on else Q(3, 125))*(1/v+Q(3, 2)/v**2)

    lower = log_bounds(right_lower/b)[0]/2-error(a)-error(right_lower)
    return Q(max(0, floor(lower*G)), G)


@lru_cache(maxsize=1)
def mass_audit():
    bins, small = finite_masses()
    dlo, dhi = map(Q, ("13.815510", "13.815511"))
    enclose((dlo, dhi), log_bounds(D), "million log")
    one = ap_mass((dlo, dhi), Q("50.8")-dhi, 10**6)
    need(one > Q("0.4897") and small*(1+one) > Q("12.6"), "single extensions")
    dl, dh = grid(log_bounds(D), G)
    a, b = grid(log_bounds(2), G)
    onset = grid(log_bounds(8*10**9), G)[1]
    totals = []
    for logz, goal in [(Q("51.13"), Q("15.5716")), (Q("50.8"), Q("15.5"))]:
        total = Q(0)
        for k, ticks in enumerate(bins):
            u = logz-k*b
            mult = 1+ap_mass((dl, dh), u, onset)
            j = 0
            while True:
                al, ah = dl+j*a, dh+j*b
                bl, bh = dl+(j+2)*a, dh+(j+2)*b
                if 2*bh > u:
                    break
                m = ap_mass((al, ah), bl, onset)
                mult += m*(ap_mass((bl, bh), u-bh, onset)+max(0, m-Q(1, D))/2)
                j += 2
            total += Q(ticks, G)*mult
        need(total > goal, "disjoint two-prime extensions")
        totals.append(floor(total*G))
    return floor(one*G), *totals


def gates(mantissa, shift, w, recipe, witness=None, rule=RULE):
    need(type(mantissa) is int and type(shift) is int and
         0 < mantissa <= 2**100 and 0 <= shift <= 10000, "binary onset")
    x, w = mantissa << shift, Q(w)
    need(recipe in POLICY and BETA < w < 1, "window recipe or threshold")
    unclipped = recipe == "two-panel"
    minlog, mlower, den = POLICY[recipe]
    z, c0 = 21*x//64, C_RATE*x
    window_gate(x, z, rule, 128 if unclipped else 1)
    need(C_RATE < log_bounds(2)[0] and z >= 3**31 and c0 >= max(140, 2*z),
         "left endpoint or domain")
    computed = grid(log_bounds(z), den)
    if recipe == "refund":
        computed = Q(50), Q(51)
        need(x == 2**75 and w == Q("0.17"), "historical refund parameters")
    record = {} if witness is None else witness
    seen = set()

    def read(name, candidate):
        seen.add(name)
        if witness is None:
            record[name] = str(candidate)
        need(type(record[name]) is str, "rounding value must be a rational string")
        return Q(record[name])

    lower, upper = enclose((read("logZ-lo", computed[0]), read("logZ-hi", computed[1])),
                           log_bounds(z), "inward log Z rounding")
    need(log_bounds(z)[0] > minlog and (recipe == "refund" or lower >= minlog),
         "short mass applies at left endpoint")
    computed = grid(log_bounds(c0), G)
    if recipe in ("old76", "refund"):
        clock = 76 if recipe == "old76" else 75
        need(x <= 2**clock and log_bounds(c0)[1] < Q(25*clock, 36), "rough log clock")
        computed = computed[0], Q(25*clock, 36)
    # Adopt the old-log script's ungridded upper evaluation up to a fine grid.
    if recipe == "old-log":
        computed = grid(log_bounds(c0), 10**24)
    lc, uc = enclose((read("logC0-lo", computed[0]), read("logC0-hi", computed[1])),
                     log_bounds(c0), "inward log C0 rounding")
    need(lc > 1, "prefix decreases after C0")

    top_w, top_g = Q(761, 100)*upper, Q(301, 500)*upper
    W = power_ceiling(top_w, read("W-up", root_upper(top_w, G)), "inward W root")
    default_g = Q(111, 20) if recipe == "refund" else root_upper(top_g, 10**6)
    g = power_ceiling(top_g, read("split-up", default_g), "inward split root")
    S = Q(891, 500)*(upper+1/(2*lower))
    full = Q(50, 9)/c0*(Q(3, 2)*(S-lower)+Q(8, 5))
    full += Q(325, 108)*z/c0**2+Q(775, 72)*S/c0**2
    inert = Q(50, 9)/c0*(W-mlower)+Q(325, 108)*z/c0**2+Q(80, 27)*W/c0**2
    need(W > mlower and 0 < inert < full < Q(1, 16), "projection ordering")

    tail = Q(12, root_lower_integer(z, 3, 2))+Q(168, root_lower_integer(z, 7, 3))
    tail += (6019+10*upper+37/lower)/z
    T = (24*tail+Q(3936, 25*z))*PI_INV2
    sy = Q(891, 500)*(2*uc+1/(4*lc))
    if recipe == "overlap" or unclipped:
        need(2*sy-2*lower+Q(9, 4) > 0, "omitted mass")
        E = 4*PI_INV2*(Q(50, 9)/c0*(2*sy-2*lower+Q(9, 4))
                       +Q(1475, 324)/c0**2*(2*sy))
        e_root, t_root = root_upper(E, 2**300), root_upper(T, 2**300)
        raw = {"conductor": t_root**2, "omitted_prefix": e_root**2,
               "hilbert_overlap": 2*t_root*e_root}
        rough = Q(208, 3)
    else:
        raw, rough = {"conductor_times_1.01": Q(101, 100)*T}, 20000
    raw.update(rough=rough*(1+2*uc)/c0, equal_labels=Q(512)/c0)

    k = Q(8, 225)
    t = k*w/g
    delta = Q(15, 2)*Q(4*11**11, 13**13)*(w-BETA)**13/(A**12*w*w)
    test = (g/k)**2/A**3*((A-1)*Q(7, 20)+BETA*Q(31, 100))+delta/t**2
    square_eps = 4 if recipe == "refund" else 3
    endpoint_factor = Q(1)
    if unclipped:
        endpoint_factor = read("signed-endpoint-factor", 128)
        need(endpoint_factor == 128 and 1+18/w < endpoint_factor, "unclipped endpoint factor")
    terms = {"soft_head": delta, "full_prefix": F*full/t**2,
             "raw_endpoints": square_eps*F*EPS/t**2,
             "signed_endpoints": 6*F*endpoint_factor*EPS/t}
    terms.update(("raw_"+name, F*v/t**2) for name, v in raw.items())
    bare = sum(terms.values())
    if unclipped:
        need(PANEL < z and upper < 52, "projection analytic domain")
        bl = grid(log_bounds(PANEL), G)[0]
        ratio = Q(13, 36)/c0
        tilt = power_ceiling(ratio, read("tilt-up", nth_root_upper(ratio, 10, 10**30)),
                             "inward tilt root", 10)
        pb = Q(50, 9)*174*tilt/c0+Q(80, 27)*14/c0**2
        psi = (g/k)**2*Q(31, 100)*36/(2**17*bl)
        pb_up, psi_up = read("panel-norm-up", pb), read("remainder-norm-up", psi)
        need(pb_up >= pb > 0 and psi_up >= psi > 0, "inward norm cap")
        radicands = two_band(test, inert, psi_up, pb_up)
        need(radicands == band_max(test, inert, (test, psi_up), (pb_up, inert)),
             "multiband cross-check")
        for label, r in zip(("coarse", "remainder"), radicands):
            root = power_ceiling(r, read("signed-"+label+"-up", root_upper(r, 2**300)),
                                 "inward signed "+label+" root")
            terms["signed_"+label] = 2*F*root
    else:
        terms["signed_inert"] = 2*F*root_upper(inert*test, 2**300)
    need(set(record) == seen, "rounding fields")
    if recipe == "refund":
        need(witness is None, "diagnostic only")
        room = Q(TARGET-BASE-2, SCALE)
        return tuple((bare+2*F*root_upper(v*test, 2**300)-room)*t*t/F
                     for v in (full, inert))
    return record, terms, ceil(SCALE*bare)


def certificate(m, s, w, recipe):
    r, terms, bare = gates(m, s, w, recipe)
    pay = ceil(SCALE*sum(terms.values()))
    return {"binary_onset": [m, s], "w": w, "recipe": recipe, "window": RULE,
            "rounding": r, "term_ticks": {k: ceil(SCALE*v) for k, v in terms.items()},
            "sum_ticks": pay, "cap_ticks": BASE+pay+2, "diagnostic_bare": bare}


def check(cert):
    need(set(cert) == {"binary_onset", "w", "recipe", "window", "rounding", "term_ticks",
                       "sum_ticks", "cap_ticks", "diagnostic_bare"}, "certificate fields")
    m, s = cert["binary_onset"]
    need(type(cert["w"]) is str, "threshold must be a rational string")
    need(cert["recipe"] != "refund", "historical refund is diagnostic only")
    _, terms, bare = gates(m, s, cert["w"], cert["recipe"], cert["rounding"], cert["window"])
    ticks = {k: ceil(SCALE*v) for k, v in terms.items()}
    need(type(cert["term_ticks"]) is dict and
         all(type(v) is int for v in cert["term_ticks"].values()) and
         all(type(cert[k]) is int for k in ("sum_ticks", "cap_ticks", "diagnostic_bare")),
         "ticks must be integers")
    need(cert["term_ticks"] == ticks, "missing or changed ledger term")
    payment = ceil(SCALE*sum(terms.values()))
    cap = BASE+payment+2
    need((payment, cap, bare) == (cert["sum_ticks"], cert["cap_ticks"],
                                cert["diagnostic_bare"]), "payment, reserve or bare ticks")
    return payment, cap, bare


def mutations(c):
    cases = []

    def changed(test, edit):
        d = deepcopy(c)
        edit(d)
        cases.append((test, d))

    r = c["rounding"]
    changed("inward log Z", lambda d: d["rounding"].update({"logZ-hi": str(Q(r["logZ-hi"])-Q(1, G))}))
    changed("inward split sqrt", lambda d: d["rounding"].update({"split-up": str(Q(r["split-up"])-Q(1, 10**6))}))
    changed("lost overlap", lambda d: d["term_ticks"].pop("raw_hilbert_overlap"))
    changed("lost signed endpoint", lambda d: d["term_ticks"].pop("signed_endpoints"))
    changed("lost signed ledger", lambda d: d["term_ticks"].pop("signed_inert"))
    changed("raw full prefix replaced", lambda d: d["term_ticks"].update(full_prefix=d["term_ticks"]["signed_inert"]))
    changed("right endpoint log", lambda d: d["rounding"].update({"logC0-lo": str(Q(r["logC0-lo"])+Q(1, 2)),
                                                                   "logC0-hi": str(Q(r["logC0-hi"])+Q(1, 2))}))
    changed("wrong integer endpoints", lambda d: d.update(window="ceil(2X)-ceil(X)"))
    changed("lost reserve", lambda d: d.update(cap_ticks=d["cap_ticks"]-1))
    for label, bad in cases:
        try:
            check(bad)
        except ValueError as err:
            print(f"rejected {label}: {err}")
        else:
            raise ValueError(f"accepted mutation: {label}")
    # At X=5/2 the actual window is {3,4,5}; ceiling both counts only two.
    need(window_size(Q(5, 2)) == 3 and ceil(Q(5))-ceil(Q(5, 2)) == 2,
         "noninteger window control")


def samples():
    result = {}
    for name, m, s, w, recipe, p in SAMPLES:
        c = certificate(m, s, w, recipe)
        need(c["sum_ticks"] == p, f"upstream receipt {name}")
        result[name] = c
    return result


def json_object(pairs):
    obj = dict(pairs)
    need(len(obj) == len(pairs), "duplicate JSON field")
    return obj


def reject_non_integer_json(_):
    raise ValueError("use integer JSON tokens or rational strings")


def load_exact(path):
    with open(path, encoding="utf-8") as src:
        return json.load(src, object_pairs_hook=json_object,
                         parse_float=reject_non_integer_json,
                         parse_constant=reject_non_integer_json)


def check_bands(cert):
    keys = ("x_total", "y_total", "x_caps", "y_caps", "roots_up")
    need(set(cert) == set(keys), "band certificate fields")
    radicands = band_max(*(cert[k] for k in keys[:-1]))
    roots = tuple(map(Q, cert["roots_up"]))
    need(len(radicands) == len(roots), "band root count")
    return sum(power_ceiling(r, u, "inward band root") for r, u in zip(radicands, roots))


def projection_tests(certs):
    c = certs["2193"]
    for name, expected in [("2193-s75", 54801531), ("2193", 52145805)]:
        d = certs[name]
        m, s = d["binary_onset"]
        r, terms, _ = gates(m, s, d["w"], d["recipe"], d["rounding"])
        signed = terms["signed_coarse"]+terms["signed_remainder"]
        need(ceil(SCALE*signed) == expected, "combined signed ticks")
        t = Q(8, 225)*Q(d["w"])/Q(r["split-up"])
        eps_unit = F*EPS/t
        need(terms["signed_endpoints"] == 768*eps_unit, "exact endpoint amount")
        need(ceil(SCALE*6*eps_unit) == ceil(SCALE*768*eps_unit) == 1,
             "endpoint mutation must be invisible at individual tick scale")
        print(f"{name}: signed {expected} ticks, exact endpoint multiplier 128")

    r = c["rounding"]
    cases = (
        ("remainder-norm-up", "1000000", "capped norm fractions"),
        ("panel-norm-up", "1", "capped norm fractions"),
        ("panel-norm-up", "0", "inward norm cap"),
        ("signed-coarse-up", str(Q(r["signed-coarse-up"])-Q(1, 2**300)),
         "inward signed coarse root"),
        ("signed-remainder-up", str(Q(r["signed-remainder-up"])-Q(1, 2**300)),
         "inward signed remainder root"),
        ("tilt-up", str(Q(r["tilt-up"])-Q(1, 10**30)), "inward tilt root"),
        ("signed-endpoint-factor", "1", "unclipped endpoint factor"),
    )
    for field, value, reason in cases:
        bad = deepcopy(c)
        bad["rounding"][field] = value
        try:
            check(bad)
        except ValueError as err:
            need(reason in str(err), f"wrong mutation rejection: {err}")
            print(f"rejected projection {field} mutation: {err}")
        else:
            raise ValueError(f"accepted projection mutation: {field}")

    need(two_band(10, 10, 4, 6) == (36, 16), "closed corner boundary")
    need(band_max(10, 10, (2, 4, 6), (6, 4, 2)) == (8, 16, 8), "three-band maximum")
    need(band_max(10, 5, (10, 2, 3), (2, 5, 0)) == (16, 6, 0), "zero and unequal budgets")
    need(band_max(10, 10, (4, 7), (6, 6)) == (16, 36), "proportional allocation")
    print("multiband exact controls pass")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--emit", action="store_true")
    mode.add_argument("--verify", metavar="JSON")
    mode.add_argument("--bands", metavar="JSON")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    pi_audit()
    overlap_constants()
    if args.bands:
        print("multiband arithmetic upper bound:", check_bands(load_exact(args.bands)))
        return
    if args.emit:
        need(not args.self_test, "--emit and --self-test")
        print(json.dumps(samples(), indent=2))
        return
    if args.verify:
        certs = load_exact(args.verify)
        need(isinstance(certs, dict) and certs, "empty certificate set")
    else:
        certs = samples()
    results = {name: check(c) for name, c in certs.items()}
    print("analytic lemmas are inputs; this runs the exact arithmetic replay")
    print("one-prime and two-prime lower ticks:", mass_audit())
    if any(c["recipe"] == "two-panel" for c in certs.values()):
        print("tilted one-million upper ticks:", panel_audit())
    for name, (pay, cap, bare) in results.items():
        print(f"{name}: {pay} ticks, cap {cap}, {'PASS' if cap < TARGET else 'FAIL'}, bare {bare}")
    if args.self_test:
        old, new = gates(1, 75, "0.17", "refund")
        need(Q(4703904, 10**22) < old < Q(4703905, 10**22) and
             Q(2112885, 10**22) < new < Q(2112886, 10**22), "historical refund")
        need(results["2186-s75"][2] == 775076160, "s75 bare control")
        print("historical #2177 refund intervals and #2186 s75 bare control match")
        mutations(certs["2186"])
        projection_tests(certs)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, KeyError, OverflowError, ZeroDivisionError) as err:
        raise SystemExit(f"REJECT: {err}")
