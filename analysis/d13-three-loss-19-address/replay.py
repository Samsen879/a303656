#!/usr/bin/env python3
"""Read the native three-loss h at 19 and join the original exponent classes."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

DYAD = "a303656-r7-02-three-loss-dyadic"
DYAD_PY = "2f9f4af04c6fbbb89d7d38470a2e33e60dc3f20768c8a806817e045af145d516"
DYAD_JSON = "7a129955e08091a61cb64ccc559175f43e08a15a9897e57da5e496cbc13f001a"
P = 19
PHASE = 11305


def need(ok, message):
    if not ok:
        raise ValueError(message)


def pin(path, digest):
    raw = path.read_bytes()
    need(sha256(raw).hexdigest() == digest, f"wrong SHA at {path.name}")
    return raw


def vp(x, p):
    need(x != 0, "zero has no finite valuation")
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def power_on_inverse_x(w, m, c2, c4, mod):
    """Use the ratio 1/(19²*x) and fixed-difference x-only addition."""
    A, B = P**2*c2 % mod, P**4*c4 % mod
    need(w % P and m >= 0, "bad fixed difference")
    below, above = 0, w % mod
    for bit in bin(m)[2:]:
        middle = (below-above)**2*pow(w*(1-B*below*above)**2 % mod,-1,mod) % mod
        u = below if bit == "0" else above
        doubled = 4*u*(1+A*u+B*u*u)*pow((1-B*u*u) % mod,-2,mod) % mod
        if bit == "0":
            below, above = doubled, middle
        else:
            below, above = middle, doubled
    return below


def model_at_19(a, b, V, C, D, r):
    need(r >= 1 and vp(V,P) == 1 and vp(C,P) == 3
         and gcd(P, D*a*b*(a+b)) == 1, "wrong retained-place data")
    mod = P**(r+1)
    c2, c4 = (2*a+b) % mod, a*(a+b) % mod
    wp = -(V//P)**2*pow(c4,-1,mod) % mod
    kappa = (C//P**3)*D**2*pow(c4,-1,mod) % mod
    return mod,c2,c4,wp,kappa


def address_19(a, b, V, C, D, m, r):
    mod,c2,c4,wp,kappa = model_at_19(a,b,V,C,D,r)
    need(m % P in (1,P-1), "wrong sign phase at 19")
    wr = power_on_inverse_x(wp,pow(m,-1,mod),c2,c4,mod)
    need((wp-wr) % P == 0, "wrong retained ordinate phase")
    return ((wp-wr)//P)*pow(kappa,-1,mod//P) % (mod//P)


def log19_class(a, b, W_signed, T, V, C, D, h, sigma, r):
    """Recover the signed multiplier mod 19^(r+1) from h mod 19^r."""
    need(sigma in (-1,1), "bad phase sign")
    mod,c2,c4,wp,kappa = model_at_19(a,b,V,C,D,r)
    wr = (wp-P*kappa*h) % mod
    anchor_t = -(V//P)*pow((W_signed*T) % mod,-1,mod) % mod
    depth = r+1

    # If f(z²)=z²*g(z²), g=1+c2*z²*g+c4*z⁴*g². The invariant
    # differential is the reciprocal of 1-c2*z²-2*c4*z⁴*g(z²).
    g, denominator, differential = [1], [1], [1]
    for n in range(1,depth):
        convolution = sum(g[j]*g[n-2-j] for j in range(n-1))
        g.append((c2*g[n-1]+c4*convolution) % mod)
        denominator.append((-c2 if n == 1 else -2*c4*g[n-2]) % mod)
        differential.append(-sum(denominator[j]*differential[n-j]
                                 for j in range(1,n+1)) % mod)

    def z_square(w):
        A = P**2*w
        return w*pow((1+c2*A+c4*A*A) % mod,-1,mod) % mod

    need(anchor_t**2 % mod == z_square(wp), "wrong original signed parameter")
    target = z_square(wr)
    hidden_t = sigma*anchor_t % P
    current = P
    for _ in range(1,depth):
        need((target-hidden_t**2) % current == 0, "wrong root digit")
        digit = ((target-hidden_t**2)//current)*pow(2*hidden_t,-1,P) % P
        hidden_t += current*digit
        current *= P
    need(hidden_t**2 % mod == target, "bad exact square-root lift")

    def scaled_log(t):
        answer = t
        for n in range(1,depth):
            k = 2*n+1
            den_depth = vp(k,P)
            answer += (differential[n]*P**(2*n-den_depth) *
                       pow(t,k,mod)*pow(k//P**den_depth,-1,mod))
        return answer % mod

    return scaled_log(anchor_t)*pow(scaled_log(hidden_t),-1,mod) % mod


def phase_order(base):
    # 11305 = 5*7*17*19, with unit-group exponent 144.
    need(gcd(base,PHASE) == 1, "base is not a unit at the inherited phase")
    u, at_minus = 1,None
    for j in range(1,145):
        u = u*base % PHASE
        if u == PHASE-1:
            at_minus = j
        if u == 1:
            return j,at_minus
    raise ValueError("false phase period")


def principal_log(base, target, p, depth):
    """Exact exponent class for powers of base in a principal unit group."""
    mod = p**depth
    base, target = base % mod, target % mod
    need(base % p == 1 and (p != 2 or base % 4 == 1),
         "unsupported principal unit")
    v = depth if base == 1 else vp(base-1,p)
    if (target-1) % p**v:
        return None
    if v == depth:
        return 0,1
    first = ((base-1)//p**v) % p
    exp,step = 0,1
    for k in range(v,depth):
        place = p**k
        modulus = p*place
        u = target*pow(pow(base,exp,modulus),-1,modulus) % modulus
        need((u-1) % place == 0, "wrong principal unit prefix")
        digit = ((u-1)//place)*pow(first,-1,p) % p
        exp += step*digit
        step *= p
    need(pow(base,exp,mod) == target, "unverified principal unit answer")
    return exp,step


def crt(left, right):
    a,n = left
    b,m = right
    g = gcd(n,m)
    if (b-a) % g:
        return None
    k = (((b-a)//g)*pow(n//g,-1,m//g)) % (m//g)
    return (a+n*k) % (n*(m//g)), n*(m//g)


def exponent_class(ell, m2, m19, sigma, r2, r19):
    """Return exact j progression for the two local tests and phase."""
    period,minus = phase_order(ell)
    residue = 0 if sigma == 1 else minus
    if residue is None:
        return None
    need(m19 % P == sigma % P, "incorrect signed 19 witness")
    e2 = principal_log(ell**2,m2*m2,2,r2+3)
    d = next(d for d in (1,3,9) if pow(ell,2*d,P) == 1)
    e19 = principal_log(ell**(2*d),m19*m19,P,r19+1)
    need(residue % d == period % d == 0, "phase lost the mod-19 order")
    if e2 is None or e19 is None:
        return None
    pair = crt((residue,period),e2)
    return None if pair is None else crt(pair,(d*e19[0],d*e19[1]))


def bounded(progression, bound):
    if progression is None:
        return None,0
    a,n = progression
    first = a or n
    return (first,1+(bound-first)//n) if first <= bound else (None,0)


def run(root):
    prev = root/DYAD
    pin(prev/"replay.py",DYAD_PY)
    dyad_receipt = loads(pin(prev/"receipt.json",DYAD_JSON))
    dyad = run_path(str(prev/"replay.py"))
    src3 = root/dyad["THREE"]
    pin(src3/"replay.py",dyad["THREE_PY"])
    three_receipt = loads(pin(src3/"receipt.json",dyad["THREE_JSON"]))
    three = run_path(str(src3/"replay.py"))
    pins = three["PINS"]
    up_key, odd_key, _, keep_key, phase_key = pins.keys()

    def payload(folder,name):
        return pin(root/folder/name,pins[folder][name])

    payload(up_key,"replay.py")
    payload(odd_key,"replay.py")
    up = run_path(str(root/up_key/"replay.py"))
    odd = run_path(str(root/odd_key/"replay.py"))
    odd_receipt = loads(payload(odd_key,"receipt.json"))
    phase = loads(payload(phase_key,"receipt.json"))
    keep = loads(payload(keep_key,"receipt.json"))
    raw = {name:pin(root/up_key/"fixed_inputs"/name,up["PINS"][name])
           for name in ("axes.json","bridge_case.json")}
    exact,hx,C = three["exact"],three["hx"],three["C"]
    B,g = 3**92378,3**22610
    A,S = exact(B-g,2),exact(B+g,2)
    F,G = up["cyclo"](15504),exact(up["cyclo"](139536),5302369)
    H,N = F*G,exact(S,g*F*G)
    anchors = [up["reconstruct"](row,B,g,A,S,H,F) for row in loads(raw["axes.json"])]
    U,(L,T,M,V),(_,_,d,t),tau = anchors[0]
    tags = [row[0] % 2**32 for row in anchors]
    e,k = exact(d,3**(22610-tau)*F),exact(t,3**tau*G)
    need(e*k == N and k == exact(N,e) and
         tags == dyad_receipt["anchors"] == [1694572635,337744603],
         "original quotient or anchor")
    a,alpha,b2 = 52*S,52*A,26*(U-B)
    b4 = b2+alpha
    part = 17*3**3124
    Wg2,Tg,Wg4,Vg = exact(-L,2),exact(T,116*part),exact(M,34),exact(V,38*part)
    need(all(hx(n) == keep["good_packets"][name]["hex_sha256"]
             for name,n in zip(("L","T","M","V"),(Wg2,Tg,Wg4,Vg),strict=True)),
         "wrong native packets")
    L0,L1 = [int(z,16) for z in loads(raw["bridge_case.json"])["bridge"]]
    _,t0,_ = up["tbound"](b2-L0*L0,S)
    t1,_,_ = up["tbound"](b2-L1*L1,S)
    cuts = dict(L=[hx(L0),hx(L1)],t=[hx(t0),hx(t1)])
    need(cuts == phase["original_cuts"] == three_receipt["original_cuts"] ==
         dyad_receipt["original_cuts"],"changed original endpoints")
    need(phase["odd_component_order_divisor"] == PHASE and
         hx(C) == three_receipt["phase_coefficient_sha256"] and
         all(row["p"] == 19 and row["group"] == 28 and row["anchor_order"] == 2
             for row in odd_receipt["bounds"] if row["i"] in (2,4)),
         "bad phase, coefficient or reduction order")
    controls = [odd["stock_control"](A,S,F,G,N,alpha,b2,b2+a,t0,t1,L0,L1,state)
                for state in ((F,4717,"k",23229617,31,(11,29)),
                              (G,17895,"e",5410369,37,(2,2)))]
    need(controls == odd_receipt["exact_quotient_real_controls"],"stock controls changed")

    bound = odd_receipt["known_plane"]["upper_exponent_v_ell_for_all_ell_ge_37"]
    r2,r19 = 12,5
    step2,step19 = 2**r2,P**r19
    j_exceptional,_ = phase_order(10831)
    tests = [(37,48,1,False),(67829,1,-1,False),(10831,j_exceptional,1,True)]
    for ell,j,sigma,_ in tests:
        need(all(ell % d for d in range(2,isqrt(ell)+1))
             and pow(ell,j,PHASE) == sigma % PHASE,"bad fixed prime or phase")
    results = []
    for i,W,b,scale,groups,locks in (
        (2,L,b2,2,(Wg2,Tg,Vg),(three["L_LOCK"],three["T_LOCK"],1)),
        (4,M,b4,34,(Wg4,Tg,Vg),(1,three["T_LOCK"],1)),
    ):
        a0,b0 = exact(a,scale**2),exact(b,scale**2)
        need(W*W+T*T == b and V*V-T*T == a and
             all(n % d == 0 for n,d in zip(groups,locks,strict=True)),
             "changed root or mandatory stock")
        D = prod(locks)
        cd = C*D*D
        lo,hi = -((L0*L0-L*L)//cd),(L*L-L1*L1)//cd
        for ell,j,sigma,exceptional in tests:
            m = ell**j
            h2 = dyad["address"](T,scale,a0,b0,C,D,m,r2)
            h19 = address_19(a,b,V,C,D,m,r19)
            lane,step = crt((h2,step2),(h19,step19))
            h = lo+(lane-lo) % step
            adverse_h = h+step2*(1 if exceptional else P)
            need(0 < lo <= h < adverse_h <= hi and h-step < lo,"bad physical cut")
            m2 = dyad["inverse_m_class"](T,scale,a0,b0,C,D,h,r2)
            need(m2 == dyad["inverse_m_class"](T,scale,a0,b0,C,D,adverse_h,r2),
                 "19 mutation changed the dyadic class")
            m19 = log19_class(a,b,W,T,V,C,D,h,sigma,r19)
            bad_m19 = log19_class(a,b,W,T,V,C,D,adverse_h,sigma,r19)
            mod19 = P**(r19+1)
            need(m19 == m % mod19 and bad_m19 != m19 and
                 log19_class(a,b,W,T,V,C,D,h,-sigma,r19) == -m19 % mod19,
                 "signed log did not distinguish the mutation")
            progression = exponent_class(ell,m2,m19,sigma,r2,r19)
            bad = exponent_class(ell,m2,bad_m19,sigma,r2,r19)
            need(bounded(progression,bound) == (j,1) and bounded(bad,bound) == (None,0),
                 "false bounded exponent count")
            v = vp(ell**18-1,P)
            vh = vp(h,P)
            delta_unit = (h//P**vh) % P
            m_unit = ((m-sigma)//P**(vh+1)) % P
            predicted = (-2*sigma*(V//P)**2*m_unit *
                         pow((C//P**3)*D*D,-1,P)) % P
            need(vh == vp(m*m-1,P)-1 and delta_unit == predicted and
                 v == 1+int(exceptional) and
                 (bad is None) == exceptional and
                 vp(adverse_h,P) == (0 if exceptional else vh),
                 "wrong leading unit or reachable subgroup")
            results.append(dict(curve=i,ell=ell,j=j,sigma=sigma,h19=h19,
                                h_valuation_19=vh,m19=m19,adverse_m19=bad_m19,
                                h_odd_place_unit=delta_unit,
                                exponent_progression=list(progression),
                                adverse_exponent_progression=None if bad is None else list(bad),
                                bounded_exponents=[j],adverse_bounded_exponents=[],
                                source_cuts_preserved=True,local_only=True))
    return dict(anchors=tags,phase=PHASE,digits_2=r2,digits_19=r19,
                original_cuts=cuts,max_j=bound,controls=results,
                genuine_stock_controls=controls,dyadic_input_sha=DYAD_JSON)


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("dependencies",type=Path)
    cli.add_argument("--brief",action="store_true")
    args=cli.parse_args()
    receipt=run(args.dependencies)
    print(dumps(receipt["controls"] if args.brief else receipt,
                sort_keys=True,separators=(",",":")))
