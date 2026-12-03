#!/usr/bin/env python3
"""Order and packed-congruence certificates for a proposed D13 loss packet."""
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



def common_large_prime(orders, L, budget):
    """Fully identify the only possible ell>L when the short cofactors fit."""
    need(all(n > 0 and n % 4 == 0 for n in orders), "wrong full-2 order")
    g = gcd(*(n//4 for n in orders))
    while g % 2 == 0:
        g //= 2
    need(g < (L+1)**2, "upper Hasse premise failed")
    if g <= L:
        return g,0,None,"excluded"
    f = g//(L+1)
    if f > budget:
        return g,f,None,"cofactor-budget"
    small = 1
    for d in range(2,f+1):
        small = small*d % g
    q = g//gcd(g,small)
    if q <= L:
        return g,f,None,"excluded"
    # A remaining composite q can only give an allowed ell if q itself is prime.
    return g,f,q,"certify-prime"


def crt_value(residues, primes):
    mod = prod(primes)
    return sum(r*(mod//p)*pow(mod//p,-1,p)
               for r,p in zip(residues,primes,strict=True)) % mod


def packed_multiple(base, a, b, k, modulus):
    """x-only ladder over a product of good odd fields, without inversion."""
    A,B = (b-a) % modulus,-a*b % modulus

    def dbl(P):
        x,z = P
        return ((x*x-B*z*z)**2 % modulus,
                4*x*z*(x*x+A*x*z+B*z*z) % modulus)

    def da(P, Q):
        x,z = P
        y,w = Q
        u,v = base
        return (v*(x*y-B*z*w)**2 % modulus,
                u*(x*w-y*z)**2 % modulus)

    below,above = (1,0),base
    for digit in bin(k)[2:]:
        middle = da(below,above)
        if digit == "0":
            below,above = dbl(below),middle
        else:
            below,above = middle,dbl(above)
    need(gcd(*below,modulus) == 1, "base point in the packed chart")
    return below


def packed_point(a, b, K, h, primes):
    """Make the x-chart for Q=R-tau, with actual W,T,V labels."""
    P = prod(primes)
    e = (-b,0,a)
    d = (b*(a+b),-a*b,a*(a+b))
    z = -K*h % P
    need(gcd(z,P) == 1,"a purported lost prime was retained")
    x = crt_value([(u*z+v) % p for u,v,p in zip(e,d,primes,strict=True)],primes)
    for p in primes:
        xf = x*pow(z,-1,p) % p
        f = xf*(xf-a)*(xf+b) % p
        need(pow(f,(p-1)//2,p) == 1, "missing non-2-torsion field point")
    return x,z


def field_add(R, S, a, b, p):
    if R is None:
        return S
    if S is None:
        return R
    x,y = R
    u,v = S
    if x == u and (y+v) % p == 0:
        return None
    if x == u:
        slope = (3*x*x+2*(b-a)*x-a*b)*pow(2*y,-1,p) % p
    else:
        slope = (v-y)*pow(u-x,-1,p) % p
    x3 = (slope*slope-(b-a)-x-u) % p
    return (x3,(slope*(x-x3)-y) % p)


def field_mul(R, k, a, b, p):
    S = None
    while k:
        if k & 1:
            S = field_add(S,R,a,b,p)
        R = field_add(R,R,a,b,p)
        k >>= 1
    return S


def field_data(a,b,p):
    a,b = a % p,b % p
    need(a*b*(a+b) % p != 0,"bad reduction in native control")
    roots = {y*y % p:y for y in range((p+1)//2)}
    group = 1+sum(1 if f == 0 else 2*(f in roots) for x in range(p)
                  for f in (x*(x-a)*(x+b) % p,))
    return a,b,roots,group


def sample_order(q,p,field):
    a,b,roots,n = field
    need(n % q == 0,"order seed unavailable")
    m=n
    while m % q == 0:
        m//=q
    for x in range(32):
        f=x*(x-a)*(x+b) % p
        if f not in roots:
            continue
        point=field_mul((x,roots[f]),m,a,b,p)
        if point is None:
            continue
        nxt=field_mul(point,q,a,b,p)
        while nxt is not None:
            point,nxt=nxt,field_mul(nxt,q,a,b,p)
        need(point is not None and field_mul(point,q,a,b,p) is None,"bad order seed")
        return point
    raise ValueError("no seed among the fixed prefixes")


def local_h(a,b,K,primes,fields,targets):
    e = (-b,0,a)
    residues,pts=[],[]
    for p,f,q,tau in zip(primes,fields,targets,e,strict=True):
        P=sample_order(q,p,f)
        R=field_add(P,(tau % p,0),a % p,b % p,p)
        need(R is not None,"unexpected infinity")
        residues.append((tau-R[0])*pow(K,-1,p) % p)
        pts.append(P)
    return crt_value(residues,primes),pts

PIN19 = "49d8103d04bce6e52d481765a577151388b0ee6b3ccd7eb9ecdb50b4bd3783f8"
DIR19 = "a303656-r7-02-three-loss-19"


def run(root):
    prev=root/DYAD
    pin(prev/"replay.py",DYAD_PY)
    dyad_receipt=loads(pin(prev/"receipt.json",DYAD_JSON))
    dyad=run_path(str(prev/"replay.py"))
    path19=root/DIR19/"replay.py"
    pin(path19,PIN19)
    p19=run_path(str(path19))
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


    from math import factorial
    # A single bounded smooth-content extraction supplies the E4 and V controls.
    fac = factorial(65536)
    need([gcd(n,fac) for n in (Wg2,Tg,Wg4,Vg)] == [1,1839109,10477,9187],
         "wrong small stock content")
    need(all(all(p%d for d in range(2,isqrt(p)+1))
             for p in (101,139,9187,10477,244843,1327)), "wrong control primes")

    cases = (
        (2,b2,(Wg2,Tg,Vg),(244843,101,9187),[244168,112,9164]),
        (4,b4,(Wg4,Tg,Vg),(10477,101,9187),[10368,120,9000]),
        (4,b4,(Wg4,Tg,Vg),(10477,139,9187),[10368,124,9000]),
    )
    rows=[]
    for curve,b,stocks,primes,expected in cases:
        need(all(F%p == 0 and F%(p*p) != 0 for F,p in zip(stocks,primes,strict=True)),
             "wrong owner or valuation of a lost prime control")
        fields=[field_data(a,b,p) for p in primes]
        orders=[f[3] for f in fields]
        need(orders == expected, "wrong exact point counts")
        L_large=max(36,isqrt(max(stocks)))
        g,_,candidate,status=common_large_prime(orders,L_large,0)
        need(status=="excluded" and candidate is None,"unexpected large candidate")
        D=prod(exact(F,p) for F,p in zip(stocks,primes,strict=True))
        K=C*D*D
        need(gcd(K,prod(primes)) == 1, "bad loss scale")
        lo,hi= -((L0*L0-L*L)//K),(L*L-L1*L1)//K
        need((lo,hi) == (1,0),"expected empty physical h interval")
        rows.append(dict(curve=curve,primes=list(primes),orders=orders,odd_gcd=g,
                         height_h=[lo,hi],large_status=status))
        if curve == 2:
            recover=common_large_prime(orders[:1],isqrt(primes[0]),61)
            no_budget=common_large_prime(orders[:1],isqrt(primes[0]),60)
            need(recover==(30521,61,1327,"certify-prime") and
                 no_budget==(30521,61,None,"cofactor-budget"),
                 "wrong one-component recovery")
            qpoint=sample_order(1327,primes[0],fields[0])
            rows[-1]["one_component_recovery"]=[30521,61,1327,list(qpoint)]
            continue
        P=prod(primes)
        if primes[1] == 139:
            h,pts=local_h(a,b,K,primes,fields,(3,31,3))
            q=packed_point(a,b,K,h,primes)
            for n in (3,9):
                Z=packed_multiple(q,a,b,n,P)[1]
                independent=prod(p for pt,p in zip(pts,primes,strict=True)
                                 if field_mul(pt,n,a % p,b % p,p) is None)
                need(gcd(Z,P) == independent == primes[0]*primes[2],
                     "wrong adverse denominator support")
            rows[-1].update(h_mod_packet=h,support_at_3=primes[0]*primes[2])
            continue

        h_odd,pts=local_h(a,b,K,primes,fields,(3,3,3))
        r2,r19=2,1
        j1,_=p19["phase_order"](3)
        m=3**j1
        h2=dyad["address"](T,34,exact(a,34**2),exact(b,34**2),C,D,m,r2)
        h19=p19["address_19"](a,b,V,C,D,m,r19)
        h=crt_value((h_odd,h2,h19),(P,2**r2,19**r19))
        m2=dyad["inverse_m_class"](T,34,exact(a,34**2),exact(b,34**2),C,D,h,r2)
        m19=p19["log19_class"](a,b,M,T,V,C,D,h,1,r19)
        period=p19["exponent_class"](3,m2,m19,1,r2,r19)
        need(period is not None and j1 % period[1] == period[0],
             "bad local progression")
        q=packed_point(a,b,K,h,primes)
        masks=[]
        for j,accepted in ((j1,True),(j1+period[1],True),(2*j1,False)):
            m_j=3**j
            need(m_j % PHASE == 1,"wrong original phase class")
            S=packed_multiple(q,a,b,m_j,P)
            independent=prod(p for pt,p in zip(pts,primes,strict=True)
                             if field_mul(pt,m_j,a % p,b % p,p) is None)
            need(gcd(S[1],P) == independent == P,"wrong packed finite support")
            passed=(m_j*m_j-m2*m2) % 2**(r2+3) == 0 and m_j % 19**(r19+1) == m19
            need(passed==accepted and (j % period[1] == period[0]) == accepted,
                 "exponent class and native finite test disagree")
            masks.append([j,independent,accepted])
        rows[-1].update(h_mod_joint_control=h,signed_j_class=list(period),
                        finite_then_joint=masks,control_ell=3,local_only=True)

    return dict(anchors=tags,original_cuts=cuts,phase=PHASE,controls=rows,
                original_stock_controls=controls)

if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("dependencies",type=Path)
    print(dumps(run(cli.parse_args().dependencies),sort_keys=True,separators=(",",":")))
