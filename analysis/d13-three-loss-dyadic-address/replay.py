#!/usr/bin/env python3
"""Exact dyadic address for the R7-02 three-loss integer h."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import prod
from pathlib import Path
from runpy import run_path

THREE = "a303656-r7-02-three-loss-compatibility"
THREE_PY = "fd39aa5840e14f3a30ce6470a5385d32e67de57586756d6020ffd8778c786a0d"
THREE_JSON = "589816b036acf3555ac1f29f4294cc9e8ebda2eb4e2c316cf22b6822f5810cb5"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pin(path, expected):
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == expected, f"bad digest: {path.name}")
    return raw


def v2(x):
    require(x != 0, "zero has no finite valuation")
    return (x & -x).bit_length() - 1


def inverse_x_multiple(w, m, c2, c4, mod):
    """Return 1/(4*x([m]Q)) mod mod, with w=1/(4*x(Q)) odd."""
    require(w % 2 and m >= 0 and mod > 1 and mod & (mod-1) == 0,
            "nonunit Kummer input")
    a, b = 4*c2 % mod, 16*c4 % mod

    def double(u):
        return 4*u*(1+a*u+b*u*u)*pow((1-b*u*u) % mod, -2, mod) % mod

    def different(u, v):
        den = w*(1-b*u*v)**2 % mod
        return (u-v)**2*pow(den, -1, mod) % mod

    below, above = 0, w % mod
    for digit in bin(m)[2:]:
        middle = different(below, above)
        if digit == "0":
            below, above = double(below), middle
        else:
            below, above = middle, double(above)
    return below


def address(T, scale, a0, b0, C, D, m, r):
    """Required h mod 2^r, via inverse odd multiplication on the anchor."""
    require(r >= 1 and m >= 1 and m % 2 and D % 2 and scale % 2 == 0
            and v2(scale) == 1 and v2(T) == 2 and v2(C) == 7
            and a0 % 8 == b0 % 8 == 5, "scaled phase premises")
    mod = 1 << (r+3)
    u = (scale//2)**2*a0*b0
    wp = (T//4)**2 * pow(u, -1, mod) % mod
    n = pow(m, -1, mod)
    wr = inverse_x_multiple(wp, n, b0-a0, -a0*b0, mod)
    require((wr-wp) % 8 == 0, "odd multiplication changed the shallow class")
    inv_kappa = u * pow((C//128)*D**2, -1, mod//8)
    h = ((wr-wp)//8)*inv_kappa % (mod//8)
    return h


def forward(T, scale, a0, b0, C, D, m, h, r):
    """Forward x test, independently using the proposed signed difference."""
    mod = 1 << (r+3)
    u = (scale//2)**2*a0*b0
    wp = (T//4)**2*pow(u, -1, mod) % mod
    wr = ((T//4)**2+(C//16)*D**2*h)*pow(u, -1, mod) % mod
    return inverse_x_multiple(wr, m, b0-a0, -a0*b0, mod) == wp


def inverse_m_class(T, scale, a0, b0, C, D, h, r):
    """Return one sign of m mod 2^(r+2) using the formal logarithm."""
    depth = r+3
    mod = 1 << depth
    c2, c4 = (b0-a0) % mod, -a0*b0 % mod
    u = (scale//2)**2*a0*b0
    wp = (T//4)**2*pow(u, -1, mod) % mod
    wr = wp+(C//16)*D**2*h*pow(u, -1, mod) % mod
    # f(z²)=z²*g(z²) and g=1+c2*z²*g+c4*z⁴*g².
    nmax = depth//2
    g = [1]
    q = [1]
    diff = [1]
    for n in range(1,nmax+1):
        conv = sum(g[j]*g[n-2-j] for j in range(n-1))
        g.append((c2*g[n-1]+c4*conv) % mod)
        q.append((-c2 if n == 1 else -2*c4*g[n-2]) % mod)
        diff.append(-sum(q[j]*diff[n-j] for j in range(1,n+1)) % mod)

    def log_from_inverse_x(w):
        Z = 4*w
        square = w*pow((1+c2*Z+c4*Z**2) % mod, -1, mod) % mod
        require(square % 8 == 1, "missing formal square root")
        root = 1
        for bit in range(3,depth):
            if ((root*root-square) >> bit) & 1:
                root += 1 << (bit-1)
        require((root**2-square) % mod == 0 and root % 4 == 1,
                "wrong formal branch")
        z = 2*root
        factor = sum(coef * pow(2*n+1,-1,mod) * pow(z,2*n,mod)
                     for n,coef in enumerate(diff)) % mod
        return root*factor % (mod//2)

    p, q = log_from_inverse_x(wp), log_from_inverse_x(wr)
    return p*pow(q,-1,mod//2) % (mod//2)


def shifted(lo, hi, lane, step):
    return -((lane-lo)//step), (hi-lane)//step


def native(root):
    pin(root/THREE/"replay.py", THREE_PY)
    three_receipt = loads(pin(root/THREE/"receipt.json", THREE_JSON))
    three = run_path(str(root/THREE/"replay.py"))
    pinned = three["PINS"]
    up_key, _, _, keep_key, phase_key = pinned.keys()
    up_path = root/up_key/"replay.py"
    pin(up_path, pinned[up_key]["replay.py"])
    up = run_path(str(up_path))
    phase = loads(pin(root/phase_key/"receipt.json", pinned[phase_key]["receipt.json"]))
    require(phase["tested_3_adic_class"] == "m = sigma modulo 11305, sigma in {+1,-1}",
            "wrong phase")
    retention = loads(pin(root/keep_key/"receipt.json", pinned[keep_key]["receipt.json"]))
    raw = {name:pin(root/up_key/"fixed_inputs"/name,digest)
           for name,digest in up["PINS"].items()}
    exact = three["exact"]
    hx = three["hx"]
    B, g = 3**92378, 3**22610
    A, S = exact(B-g,2), exact(B+g,2)
    F, G = up["cyclo"](15504), exact(up["cyclo"](139536),5302369)
    H, N = F*G, exact(S,g*F*G)
    anchors = [up["reconstruct"](row,B,g,A,S,H,F) for row in loads(raw["axes.json"])]
    U,(L,T,M,V),axes,tau = anchors[0]
    _,_,d,t = axes
    e,k = exact(d,3**(22610-tau)*F), exact(t,3**tau*G)
    require(e*k == N and k == exact(N,e), "original N/e")
    tags = [row[0] % 2**32 for row in anchors]
    require(tags == three_receipt["anchors"] == [1694572635,337744603],
            "wrong anchors")
    a, b2 = 52*S, 26*(U-B)
    b4 = b2+52*A
    part = 17*3**3124
    Wg2,Tg,Wg4,Vg = exact(-L,2),exact(T,116*part),exact(M,34),exact(V,38*part)
    C = three["C"]
    require(hx(C) == three_receipt["phase_coefficient_sha256"] and
            all(hx(z) == retention["good_packets"][name]["hex_sha256"]
                for name,z in zip(("L","T","M","V"),(Wg2,Tg,Wg4,Vg),strict=True)),
            "incorrect original factor")
    L0,L1 = [int(z,16) for z in loads(raw["bridge_case.json"])["bridge"]]
    _,t0,_ = up["tbound"](b2-L0*L0,S)
    t1,_,_ = up["tbound"](b2-L1*L1,S)
    cuts = dict(L=[hx(L0),hx(L1)],t=[hx(t0),hx(t1)])
    require(cuts == phase["original_cuts"] == three_receipt["original_cuts"],
            "wrong physical cuts")

    r = 24
    controls = []
    for i,W,b,scale,stock,locks in [
        (2,-L,b2,2,(Wg2,Tg,Vg),(three["L_LOCK"],three["T_LOCK"],1)),
        (4,M,b4,34,(Wg4,Tg,Vg),(1,three["T_LOCK"],1)),
    ]:
        a0,b0 = exact(a,scale**2),exact(b,scale**2)
        require(W*W+T*T == b and V*V-T*T == a and
                all(n % d == 0 for n,d in zip(stock,locks,strict=True)),
                "bad scaled curve or mandatory supports")
        D = prod(locks)
        unit = C*D*D
        lo, hi = -((L0*L0-L*L)//unit), (L*L-L1*L1)//unit
        require(0 < lo < hi, "bad bridge interval")
        for ell,j,leading in ((37,48,3),(139,144,5)):
            m = ell**j
            require(m % 11305 == 1, "control outside the 11305 phase")
            lane = address(T,scale,a0,b0,C,D,m,r)
            k = v2(lane)
            d_m = m*m-1
            require(k == v2(d_m)-3 == 4 and (lane>>k)%8 == leading ==
                    -(d_m>>v2(d_m))%8, "dyadic valuation or leading unit")
            step = 1 << r
            left,right = shifted(lo,hi,lane,step)
            h = lane + step*left
            h_bad = h+(2 << k)
            require(lo <= h <= h_bad <= hi and h-step < lo and
                    lane+step*right <= hi < lane+step*(right+1),
                    "physical endpoint control")
            require(forward(T,scale,a0,b0,C,D,m,h,r) and
                    not forward(T,scale,a0,b0,C,D,m,h_bad,r),
                    "changed leading unit passed the forward test")
            m_class = inverse_m_class(T,scale,a0,b0,C,D,h,r)
            m_bad = inverse_m_class(T,scale,a0,b0,C,D,h_bad,r)
            m_mod = 1 << (r+2)
            require(m % m_mod in (m_class, -m_class % m_mod) and
                    m % m_mod not in (m_bad, -m_bad % m_mod),
                    "formal logarithm and ladder disagree")
            require((h_bad>>k)%8 == (leading+2)%8 and v2(h_bad) == k and
                    (h>>k)%8 != 1 and (h_bad>>k)%8 != 1,
                    "expected distinct nonsquare 2-adic classes")
            controls.append(dict(curve=i,ell=ell,j=j,h_residue_mod_2_pow_r=lane,
                                 h_valuation=k,h_odd_part_mod_8=leading,
                                 changed_odd_part_mod_8=(h_bad>>k)%8,
                                 forward_accepted=True,changed_forward_accepted=False,
                                 log_m_one_sign_mod_2_pow_r_plus_2=m_class,
                                 changed_log_m_one_sign_mod_2_pow_r_plus_2=m_bad,
                                 in_original_signed_delta_cut=True,
                                 local_only=True))
    return dict(anchors=tags,original_cuts=cuts,phase=11305,dyadic_digits=r,
                source_three_loss_receipt=THREE_JSON,controls=controls)


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("dependencies",type=Path)
    print(dumps(native(cli.parse_args().dependencies),sort_keys=True,separators=(",",":")))
