#!/usr/bin/env python3
"""Joint 19-adic secant and signed eigenphase for native D13."""
from argparse import ArgumentParser
from hashlib import sha256
from itertools import product
from json import dumps, loads
from math import comb, isqrt
from pathlib import Path
from runpy import run_path

P = 19
DIGITS = 12
MOD = P**DIGITS
PHASE_SHA = "302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"
RECT_SHA = "4dd990e6080b5956c81cb20e32674cbcef5341ca29629ad862d578aa1c539488"
OUTSIDE_SHA = "fd5a1fe0e7226552f2fb65221b0a61207de56835a2b8338ad6435ebe5a8f68ee"
BOUND_SHA = "7963c8beef278fb1f040aee28b3533063de1554bd54fbcbf92dcf2c2b7e1a220"

def need(ok, detail):
    if not ok:
        raise ValueError(detail)

def pin(path, digest):
    raw = path.read_bytes()
    need(sha256(raw).hexdigest() == digest, "wrong input SHA: " + path.name)
    return raw

def module(path, digest):
    pin(path, digest)
    return run_path(str(path))

def vp(n, p=P):
    need(n != 0, "valuation of zero")
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count

def divide(n, d):
    q, r = divmod(n, d)
    need(r == 0, "inexact division")
    return q

def series(w, a, c):
    # The coefficient of w**n is a central binomial convolution
    # divided by 2*n+1. Cancel its 19-part against w**n first.
    weights = [comb(2*j, j)*pow(4, -j, MOD) % MOD for j in range(DIGITS)]
    left = [v*pow(a, -j, MOD) % MOD for j, v in enumerate(weights)]
    right = [v*pow(c, -j, MOD) % MOD for j, v in enumerate(weights)]
    u = divide(w, P**2) % MOD
    total = 0
    for n in range(DIGITS):
        coefficient = sum(left[j]*right[n-j] for j in range(n+1))
        d = 2*n+1
        h = vp(d)
        total += coefficient * P**(2*n-h) * pow(u, n, MOD) * pow(d//P**h, -1, MOD)
    return total % MOD

def hensel_root(rad, residue):
    root, power = residue % P, P
    for _ in range(1, DIGITS):
        digit = divide(rad-root*root, power)*pow(2*root, -1, P) % P
        root += digit*power
        power *= P
    need((root*root-rad) % MOD == 0, "bad Hensel square root")
    return root

def secant_controls(a, c2, c4, v, t, l, m, alpha):
    w0 = v*v
    f0, g0 = series(w0, a, c2), series(w0, a, c4)
    rows = []
    for depth in (3, 4, 6):
        vv = v + P**(depth-1)
        w = vv*vv
        delta = w-w0
        f, g = series(w, a, c2), series(w, a, c4)
        u2 = divide(v, P)*pow(divide(vv, P), -1, MOD)*f0*pow(f, -1, MOD) % MOD
        u4 = divide(v, P)*pow(divide(vv, P), -1, MOD)*g0*pow(g, -1, MOD) % MOD
        ratio = u2*pow(u4, -1, MOD) % MOD
        need(vp(delta) == depth, "wrong formal depth")
        need(vp(u2*u2-1) == vp(u4*u4-1) == depth-2, "bad individual depth")
        need(vp(ratio-1) == vp(ratio*ratio-1) == depth+2, "bad joint depth")
        unit = divide((ratio-1) % MOD, P**(depth+2))
        cofactor = divide(alpha*delta, P**(depth+2))
        need(unit*pow(cofactor, -1, P**2) % P**2 == 212, "bad signed digit")

        # Actual roots of the two local equations in one formal fibre.
        # These are formal controls over the fixed coefficients.
        tt = hensel_root(w-a, t)
        ll = hensel_root(c2-w, l)
        mm = hensel_root(c4-w, m)
        signs = []
        for s2, s4 in product((1, -1), repeat=2):
            L, M = s2*ll, s4*mm
            sigma2, sigma4 = s2*(u2 % P), s4*(u4 % P)
            sheet = 1 if (L+M) % P == 0 else -1
            need(tt%P == t%P and sigma2*sigma4 == sheet == s2*s4, "bad signed sheet")
            need((L*L+tt*tt-(c2-a)) % MOD == 0
                 and (M*M-L*L-alpha) % MOD == 0, "bad common local fibre")
            two_root_depth = vp((L+M if sheet == 1 else M-L) % MOD)
            need(two_root_depth == 2, "19 not wholly in one correct factor")
            signs.append([s2, s4, sheet, two_root_depth])
        rows.append(dict(delta_depth=depth, individual=depth-2, joint=depth+2,
                         signed_digit_mod361=212, sheets=signs))
    return rows

def main(raw, phase, rect, outside, bound):
    previous = outside["main"](raw, phase, rect)
    bounds = {row["i"]:row["upper_v_ell_for_all_ell_ge_37"] for row in bound["bounds"]}
    anchors = previous["anchors"]
    need(bound["receiver"] == anchors[0] == 1694572635 and bound["anchors"] == anchors
         and bound["original_cuts"] == previous["original_cuts"]
         and bounds[2] == bounds[4] == 14054 < P**4, "wrong known-line bound")
    axes = loads(raw["axes.json"])
    phase_word = loads(raw["r7_phase.json"])["odd_component_order_divisor"]
    need(phase_word == 11305 == 5*7*17*19 and previous["phase"] == 19486,
         "wrong phase sources")
    B, g = 3**92378, 3**22610
    A, S = divide(B-g, 2), divide(B+g, 2)
    U, L, M, T, V, d, t, a_axis, b_axis = phase["anchor"](axes[0], A, S, B, g)
    a, alpha, b2 = 52*S, 52*A, 26*(U-B)
    b4 = b2+alpha
    c2, c4 = a+b2, a+b4
    need((L*L+T*T, M*M-L*L, V*V-T*T) == (b2,alpha,a)
         and L < 0 < M and 0 < T < V and vp(V) == 1
         and (L%P, M%P, T%P, V%(P**2)) == (1,18,11,114),
         "wrong signed native anchor")
    need(vp(alpha) == 2 and vp(M+L) == 2 and vp(M-L) == 0
         and (a%(P**2), c2%(P**2), c4%(P**2)) == (12,96,96)
         and pow(3*c2*c4,-1,P**2) == 298 and pow(-6*c2*c4,-1,P**2) == 212,
         "wrong native secant constants")
    groups = []
    for b, W in ((b2,L),(b4,M)):
        x, y = -T*T, W*T*V
        need(y*y == x*(x-a)*(x+b) and (x%P,y%P) == (a%P,0)
             and a*b*(a+b)%P != 0, "wrong good-reduction anchor")
        q = 1 + sum((y0*y0-x0*(x0-a)*(x0+b))%P == 0
                    for x0 in range(P) for y0 in range(P))
        need(q == 28, "wrong reduction group order")
        groups.append(q)

    need((vp(a_axis,3),vp(b_axis,3),vp(a_axis),vp(b_axis)) == (0,22610,0,2)
         and (L%3,M%3) == (2,1), "wrong co-owned receiver")
    component_checks = []
    for tau in (3124,19486):
        for s2,s4 in product((1,-1),repeat=2):
            residues = []
            for anchor_component, sigma in ((6248,s2),(-6248,s4)):
                values = [e for e in (1,-1)
                          if (-2*tau*e*sigma-anchor_component) % 45220 == 0]
                need(len(values)==1, "wrong signed native ternary component")
                residues.append(values[0])
            need(residues[0]*residues[1] == -s2*s4, "co-ownership sign")
            component_checks.append([tau,s2,s4,*residues,"b" if s2*s4==1 else "a"])

    native_controls = []
    F = phase["cyclo"](15504)
    G = divide(phase["cyclo"](139536),5302369)
    N = divide(S,g*F*G)
    high, low = 3**19486*F, 3**3124*G
    ks = divide(t,low)
    L0, L1 = (int(x,16) for x in loads(raw["bridge_case.json"])["bridge"])
    t0 = phase["bound_t"](b2-L0*L0,S)[1]
    t1 = phase["bound_t"](b2-L1*L1,S)[0]
    for row in previous["plus"]:
        n, den = (int(x,16) for x in row["ratio_parts_hex"])
        e = n*divide(ks,den)
        k = divide(N,e)
        d1, t1a = low*e, high*k
        T1,V1 = t1a-13*d1,t1a+13*d1
        delta = V1*V1-V*V
        need(d1*t1a == S and e*k == N and t0 <= t1a <= t1
             and 0<T1<V1 and L1*L1 <= b2-T1*T1 <= L0*L0
             and delta == T1*T1-T*T and phase["hx"](delta)==row["delta_h"]
             and vp(delta,17)==3 and vp(V1)==vp(delta)==0,
             "depth-three native control unexpectedly in the joint formal ball")
        native_controls.append(dict(surplus=row["surplus"], exact_quotient=True,
                                    delta_h=row["delta_h"], delta_v17=3,
                                    delta_v19=0, V_v19=0))

    # Two actual integer minus axes. Only their own signed square equations
    # are used. The independent plus equations have no integer roots.
    qs = divide(M+L,g)
    a0 = divide(alpha,g)
    minus_controls = []
    high_q = next(row for row in previous["minus"] if row["surplus"]=="high")
    rows = (("same_owner",*high_q["ratio_parts"],[0,22610,0,2]),
            ("opposite_owners",36730,26353,[0,22610,2,0]))
    for label,num,den,expected in rows:
        q = num*divide(qs,den)
        a1,b1 = divide(divide(a0,q),26),divide(g*q,2)
        L1a,M1 = b1-13*a1,b1+13*a1
        delta = L*L-L1a*L1a
        rT,rV = T*T+delta,V*V+delta
        real_t = phase["bound_t"](rT,S)
        places = [vp(a1,3),vp(b1,3),vp(a1),vp(b1)]
        need(a1*b1==A and L0<=L1a<=L1<0<M1 and q%3==2 and delta>0
             and M*M-M1*M1==delta and rV-rT==a and
             t0<=real_t[0]<=real_t[1]<=t1 and places==expected and
             isqrt(rT)**2!=rT and isqrt(rV)**2!=rV,
             "wrong physical minus ownership control")
        if label=="same_owner":
            want = (q//P**2)**2-(qs//P**2)**2
            need(q % P**2 == qs % P**2 == 0 and
                 vp(delta)==vp(want), "bad reduced q depth")
        else:
            need(phase["hx"](L1a) ==
                 "9a8caad9e384a2ff02c5ad17eec67e354376e95704a47e5bb05585a57ab36e78",
                 "unexpected original minus adverse")
        minus_controls.append(dict(label=label,ratio=[num,den],a3_b3_a19_b19=places,
                                   delta_v3=vp(delta,3),delta_v17=vp(delta,17),
                                   delta_v19=vp(delta),literal_plus_squares=False,
                                   signed_L_sha256=phase["hx"](L1a)))

    # Arithmetic near miss: an exponent difference at the exact threshold
    # does meet the two depth constraints; it is outside the inherited bound.
    ell = 229
    need(all(ell%r for r in range(2,isqrt(ell)+1)), "not a prime control")
    jm, jp = 1, 1+P**4
    xm, xp = [pow(ell,2*j,P**7) for j in (jm,jp)]
    need(vp(xm-1) == vp(xp-1) == 1 and vp(xp-xm)==5, "bad exponent threshold control")
    parity = [[epsilon, sheet, -epsilon*sheet, -epsilon*sheet==-1]
              for epsilon, sheet in product((1,-1),repeat=2)]
    return dict(receiver=U%2**32, anchors=anchors, original_cuts=previous["original_cuts"],
                E4_reduction_at_17=previous["scaled_E4"], orders_at_19=groups,
                alpha_depth=2, anchor_V_depth=1, c_mod361=[96,96],
                formal_fibres=secant_controls(a,c2,c4,V,T,L,M,alpha),
                exact_native_plus_adverses=native_controls, depth3_parity=parity,
                ternary_component_signs=component_checks, minus_controls=minus_controls,
                parity_columns=["epsilon4","sheet","sigma2","j2_odd_required"],
                shared_prime=dict(exponent_bound_each=14054, required_gap_min=P**4,
                                  threshold_control=[ell,jm,jp]),
                scope="common literal point with both known-line divisions")

if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    for name in ("inputs", "phase", "rectangle", "outside17", "odd_bound"):
        cli.add_argument(name,type=Path)
    args = cli.parse_args()
    phase = module(args.phase, PHASE_SHA)
    rect = module(args.rectangle, RECT_SHA)
    outside = module(args.outside17, OUTSIDE_SHA)
    raw = {n:pin(args.inputs/n,d) for n,d in phase["PINS"].items()}
    bound = loads(pin(args.odd_bound, BOUND_SHA))
    print(dumps(main(raw,phase,rect,outside,bound),sort_keys=True,separators=(",",":")))
