#!/usr/bin/env python3
"""Native zero-phase quotient gaps for the simultaneous D13 norms."""

from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
from sys import argv
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
PINS = loads((HERE / "sources.json").read_bytes())


def need(p, why):
    if not p:
        raise ValueError(why)


def read_pin(role, path):
    data = Path(path).read_bytes()
    need(sha256(data).hexdigest() == PINS["inputs"][role]["sha256"], role + " changed")
    return data


def hx(x):
    return sha256(format(x, "x").encode("ascii")).hexdigest()


def exact(x, n):
    q, r = divmod(x, n)
    need(r == 0, "nonintegral literal quotient")
    return q


def ceil(x, n):
    return -((-x)//n)


class Contract(NamedTuple):
    U: int
    B: int
    g: int
    A: int
    S: int
    F: int
    G: int
    N: int
    L0: int
    L1: int
    t0: int
    t1: int

    @property
    def D(self):
        return exact(self.B, self.g)


def rboxes(C, j):
    def radical(L, sign, d):
        n = L*L + 52*C.A
        x = isqrt(n)
        return (x+sign*L)//d, ceil(x+(x*x!=n)+sign*L, d)
    f_a = radical(C.L1,-1,26*j)[1], radical(C.L0,-1,26*j)[0]
    f_d = ceil(C.S,j*C.t1), C.S//(j*C.t0)
    g_b = radical(C.L0,1,2*j)[1], radical(C.L1,1,2*j)[0]
    g_t = ceil(C.t0,j), C.t1//j
    f = tuple(x*x+y*y for x,y in zip(f_a,f_d))
    g = tuple(x*x+y*y for x,y in zip(g_b,g_t))
    return ((C.U-13*j*j*f[1], C.U-13*j*j*f[0]),
            (ceil(j*j*g[0],13)-C.U, j*j*g[1]//13-C.U))


def directed_w(W, P, Q, D, F, G, slot):
    """Check the two prescribed stock residues with one bounded residue."""
    need(slot in ("F","G") and W > 0 and min(P,Q) > 0 and gcd(P,Q) == 1,
         "wrong slot or normalized norm")
    if slot == "F":
        big, small, sign = 2*F*Q, 2*G*P, -1
    else:
        big, small, sign = 2*F*P, 2*G*Q, 1
    need(big > W, "stock modulus too small for unique bounded root")
    w = (sign*D*W) % big
    need(0 < w < W and (w+sign*D*W) % small == 0, "signed stock residue")
    return w


def restore(re, im, W, w):
    # First two arguments are literal normalized A and S.
    lo, hi = exact(W-w,2), exact(W+w,2)
    return gcd(re,hi), gcd(re,lo), gcd(im,lo), gcd(im,hi)


def lift_zero(C, slot, R, W):
    """Lift one proposed norm representation only when the literal domain holds."""
    j = 3**22609
    need(slot in ("F","G"), "invalid original label")
    lo,hi = rboxes(C,j)[slot=="G"]
    sigma = 1 if slot=="F" else -1
    need(lo <= R <= hi and (R-sigma*C.U) % (j*j) == 0
         and W > 0 and W % 3 != 0 and R*R+(j*W)**2 == C.U*C.U-C.g*C.g,
         "wrong original phase, arc or first norm")
    if slot == "F":
        P,Q = exact(C.U-R,13*j*j),13*(C.U+R)
    else:
        P,Q = exact(C.U-R,13),exact(13*(C.U+R),j*j)
    need(P*Q == W*W+9 and gcd(P*Q,6) == 1 and gcd(P,Q) == 1,
         "wrong primitive norm allocation")
    w = directed_w(W,P,Q,C.D,C.F,C.G,slot)
    need(R*R+(j*w)**2 == C.U*C.U-C.B*C.B and (w-sigma*W)%9 == 0
         and (w-sigma*W)%27 != 0 and (5*W-3)%13 == 0, "second square or orientation")
    a,b,d,t = restore(exact(C.A,j),exact(C.S,j),W,w)
    if slot == "F":
        a,d = j*a,j*d
        e,k = exact(d,C.g*C.F),exact(t,C.G)
        need(a % (3*j) != 0 and b % 3 == 0 and b % 9 != 0,
             "wrong F minus phase")
        need(k%96 == 1,"wrong F stock head")
    else:
        b,t = j*b,j*t
        e,k = exact(d,C.G),exact(t,C.g*C.F)
        need(a%3 == 0 and a%9 != 0 and b%(3*j) != 0,"wrong G minus phase")
    need(a*b==C.A and d*t==C.S and e*k==C.N and W*j==a*t+b*d and w*j==a*t-b*d,
         "literal stock and cross products")
    L,M,T,V = b-13*a,b+13*a,t-13*d,t+13*d
    need(C.L0 <= L <= C.L1 and C.t0 <= t <= C.t1 and T>0 and V>T
         and L*L+T*T==26*(C.U-C.B) and M*M-L*L==52*C.A and V*V-T*T==52*C.S,
         "original signed squares or physical endpoints")
    x,y = exact(3*L+2*T,26),exact(3*T-2*L,26)
    return a,b,d,t,e,k,x,y


def verify_gap(C, slot, bounds, j):
    lo,hi = bounds
    total = C.U*C.U-C.g*C.g
    need(C.U < 5*lo < 5*hi and 3*hi < C.U and hi*hi<C.U*C.U-C.B*C.B
         and 7*C.U<10*C.B and 10*total>9*C.U*C.U and j>3120, "original arc constants")
    sigma = 1 if slot == "F" else -1
    off,step = sigma*(C.U-j*j),3*j*j
    k0,k1 = ceil(lo-off,step),(hi-off)//step
    center = (k0+k1)//2
    radius = C.F//(4 if slot=="F" else 16)
    a,b = center-radius,center+radius
    need(k0<=a<b<=k1, "real mid-gap endpoints")

    def parts(R):
        if slot == "F":
            return C.D*C.D*(total-R*R),13*j*(C.U+R)
        return (13*C.D)**2*(total-R*R),j*(C.U-R)

    x,y = parts(off+step*center)
    q_step = 2*C.F
    left_q = (isqrt(x)//y//q_step)*q_step
    right_q = left_q+q_step
    need(left_q > 0,"nontrivial adjacent stock multiples")
    ends = off+step*a,off+step*b
    for R in ends:
        x,y = parts(R)
        need(((left_q+1)*y)**2 <= x < ((right_q-1)*y)**2, "exact quotient gap edge")

    # A subset also passes the two local square gates at 2 and 13.
    target = C.U+13
    target += 169*((2-target)%4)
    idx = ((target-off)*pow(step,-1,676))%676
    a_local,b_local = ceil(a-idx,676),(b-idx)//676
    count,both_local = b-a+1,b_local-a_local+1
    need(both_local > 0 and total%32==8 and (C.U*C.U-C.B*C.B)%32==8
         and C.D%13==1 and C.U%13, "nonempty extra-local coset")
    local_ends = [off+step*(idx+676*k) for k in (a_local,b_local)]
    for R in local_ends:
        need(R%4==2 and (R-C.U)%169==13, "local coset endpoints")
        for n in (total,C.U*C.U-C.B*C.B):
            rad = exact(n-R*R,j*j)
            need(rad>0 and rad%3==1 and rad%32==4 and rad%13==4,
                 "the two radicands on all three local cosets")
    return {"slot":slot, "R_end_sha256":list(map(hx,ends)),
            "global_R_end_sha256":list(map(hx,bounds)),
            "q_neighbors_sha256":list(map(hx,(left_q,right_q))),
            "index_ends_sha256":list(map(hx,(a,b))),
            "count_bits":count.bit_length(), "count_sha256":hx(count),
            "local_2_3_13_subcount_bits":both_local.bit_length(),
            "local_2_3_13_subcount_sha256":hx(both_local),
            "local_R_end_sha256":list(map(hx,local_ends))}


def replay(axes, bridge, phase_path, upstream):
    phase = run_path(str(phase_path))
    g,B = 3**22610,3**92378
    A,S = (B-g)//2,(B+g)//2
    F,G = phase["cyclo"](15504),exact(phase["cyclo"](139536),5302369)
    N = exact(S,g*F*G)
    U,L,M,T,V,d,t,a,b = phase["anchor"](axes[0],A,S,B,g)
    need(hx(U)==upstream["U_h"] and U%2**32==1694572635, "frozen receiver")
    L0,L1 = (int(s,16) for s in bridge["bridge"])
    beta = 26*(U-B)
    t0 = phase["bound_t"](beta-L0*L0,S)[1]
    t1 = phase["bound_t"](beta-L1*L1,S)[0]
    C = Contract(U,B,g,A,S,F,G,N,L0,L1,t0,t1)
    cuts = {"L":list(map(hx,(L0,L1))),"t":list(map(hx,(t0,t1)))}
    need(cuts==upstream["original_cuts"] and L<L0 and t<t0, "original signed endpoints")
    boxes = rboxes(C,g//3)
    for bounds, row in zip(boxes,upstream["Y_and_R_directed_bounds"]):
        need(list(map(hx,bounds))==row["R_h"], "original R endpoints")

    # Authentic positive-depth F anchor. Its smaller raw Q suffices once
    # multiplied by the genuine stock factor 2F.
    s = 3**3124
    c = exact(g,s)
    e,k = exact(d,c*F),exact(t,s*G)
    need(e*k==N and a*b==A and d*t==S and L<0<T<V, "literal source factors")
    aa,bb,dd,tt = a,exact(b,s),d,exact(t,s)
    P,Q = aa*aa+dd*dd,bb*bb+tt*tt
    W,w = exact(a*t+b*d,s),exact(a*t-b*d,s)
    R = exact(b*b+t*t-169*(a*a+d*d),26)
    need(P*Q==W*W+c*c and R*R+(s*W)**2==U*U-g*g
         and R*R+(s*w)**2==U*U-B*B and gcd(P,F)==gcd(Q,G)==1,
         "literal simultaneous norms and owner gcds")
    need(directed_w(W,P,Q,C.D,F,G,"F")==w and (C.D*W)%(2*F*Q)>W,
         "true sign and opposite-residue adverse")
    need(restore(exact(A,s),exact(S,s),W,w)==(aa,bb,dd,tt),
         "ordinary gcd recovery of four exact coordinates")
    rows = [verify_gap(C,slot,bounds,g//3) for slot,bounds in zip(("F","G"),boxes)]
    return {"source_head":PINS["published_upstream_head"],"receiver_sha256":hx(U),
            "original_cuts":cuts,"gaps":rows,
            "native_anchor":{"tau":3124,"exact_ek_N":True,"same_positive_w":hx(w),
                             "wrong_residue_outside":True,"ordinary_gcd_readback":True}}


if __name__ == "__main__":
    if len(argv)!=5:
        raise SystemExit("usage: replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json")
    read_pin("phase",argv[3])
    out = replay(loads(read_pin("axes",argv[1])),loads(read_pin("bridge",argv[2])),
                 argv[3],loads(read_pin("upstream_receipt",argv[4])))
    print(dumps(out,sort_keys=True,separators=(",",":")))
