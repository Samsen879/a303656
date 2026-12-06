#!/usr/bin/env python3
"""Independent closed-height capacity audit. This program does no native search."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from itertools import combinations, combinations_with_replacement
from json import loads, dumps
from lzma import decompress
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from zipfile import ZipFile
import sys

ORDERS = {29:2448, 30:2736, 31:5168, 32:7344, 33:8208, 35:46512}
P = 32*3**17
M = 279072
OLD_FLOOR = 373968869179217
SOURCE = {
    "order-caps.zip":"0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957",
    "projection.xz":"c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144",
    "stocks.json":"4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
    "handoff.json":"06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65",
    "signed-bounds.json":"3ae22285b41ccd1cd280a9a6d2657f60447c1a10f927375d51c738ca83cbd0ec",
    "block33-scope.json":"461e32f9a5433f6ad75f6c8b3988419414116877a7d1f10f1c14494b1f819c6e",
    "block33-fold.json":"a0bb357eb751973d1b291b3f405669a180d9ecb7b478993f784d1f035cd7eb37",
}
CAP_FILES = {
    "README.md":"684411ab7fe41a0963f4772466806a294a15b4ef4447457bf4746155be0c783c",
    "replay.py":"5bc668644af81808b1698fd9936916c53a10be50a081d069837c194f85a4f740",
    "verify_cap.py":"7639dc3938d1e52413c6d99dc6cc1d78c1a84a728f880062f2969eb46ba5647a",
    "receipt.json":"b985f44fa2c1de17d9f3027c37fdd3b5efdaac59bd9e98c1eaf364a0282be63c",
}
ARCHIVE_CHAIN = (
    "mixed_p2p3_low_complete", "interpolated_phases", "mixed_and_phase49",
    "residual_classes", "inverse_square_axis", "signed_height_phase",
    "weighted_complement", "192bit_order_factors", "primitive_divisor_gap",
    "common_order_bridge", "shallow_top_complement",
)


def read(path, pin):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == pin, path.name
    return raw


def exact_div(n,d):
    q,r = divmod(n,d)
    assert r == 0
    return q


def prime_factors(n):
    factors = []
    for d in range(2,isqrt(n)+1):
        if n%d==0:
            factors.append(d)
            while n%d==0:
                n//=d
    return factors + ([n] if n>1 else [])


def cyclotomic(n):
    # Evaluate the cyclotomic Möbius product directly.
    factors, top, bottom = prime_factors(n), 1, 1
    for depth in range(len(factors)+1):
        for ds in combinations(factors,depth):
            value = 3**(n//prod(ds))-1
            if depth%2:
                bottom *= value
            else:
                top *= value
    return exact_div(top,bottom)


def native(raw):
    for name in ARCHIVE_CHAIN:
        with ZipFile(BytesIO(raw)) as z:
            raw = z.read(f"D13_fixed_U_{name}.zip")
    with ZipFile(BytesIO(raw)) as z:
        data = z.read("axes.json")
    assert sha256(data).hexdigest()=="9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"
    f = loads(data)[0]
    g, b = 3**22610, 3**92378
    a0, d0 = (b-g)//2, (b+g)//2
    a = int(f["a_hex"],16)
    d = f["q"]*3**f["ell"]*prod(cyclotomic(j) for j in f["J"])
    x,y = exact_div(a0,a),exact_div(d0,d)
    u = exact_div(169*(a*a+d*d)+x*x+y*y,26)
    assert u%2**32==1694572635
    assert sha256(format(u,"x").encode()).hexdigest()==f["expected_U_hex_sha256"]
    h = cyclotomic(15504)*exact_div(cyclotomic(139536),5302369)
    n = exact_div(d0,g*h)
    return g,h,n,a0,26*(u-b)


def gate_rows(E, parms):
    g,h,n,a,sigma = parms
    sq17,sq19 = ({k*k%p for k in range(p)} for p in (17,19))
    def accepts_unit(k):
        e = E*k
        tr = (g*n*pow(e,-1,19)-13*h*e)%19
        return (sigma-tr*tr)%19 in sq19 and (sigma+52*a-tr*tr)%19 in sq19
    assert E%289==0 and E%4913 and n%289==0 and n%4913
    def accepts_nonunit(k):
        # E has depth two at 17: cancel both factors in N/(E*k).
        tr = g*(n//289)*pow((E//289)*k,-1,17)%17
        return (sigma-tr*tr)%17 in sq17 and (sigma+52*a-tr*tr)%17 in sq17
    return ({k for k in range(1,17) if accepts_nonunit(k)},
            {k for k in range(1,19) if accepts_unit(k)})


def merge(a,m,b,n):
    d = gcd(m,n)
    assert (b-a)%d==0
    return (a+m*((b-a)//d*pow(m//d,-1,n//d)%(n//d)))%lcm(m,n)


def cuts(lo,hi,residue,step):
    first,last = lo+(residue-lo)%step, hi-(hi-residue)%step
    return first,last,max(0,1+(last-first)//step)


def numeric_x(r19):
    return merge(1,2*ORDERS[32],r19,19)


def numeric_y(r17):
    return merge(1,2*ORDERS[33],r17,17)


def layers(bands, floor, x_small):
    # Independently populate the complete fixed-slot rectangle and transpose it.
    smaller, larger = defaultdict(list), defaultdict(list)
    for r,lo,hi in bands:
        x,y = numeric_x(r%19),numeric_y(r%17)
        p,q = (x,y) if x_small else (y,x)
        smaller[p].append((q,lo,hi))
        larger[q].append((p,lo,hi))
    hp,hq = (17*P,19*P) if x_small else (19*P,17*P)
    layer_total = [0,0,0]
    for p, partners in smaller.items():
        low = min(lo for _,lo,_ in partners)
        high = max(hi for _,_,hi in partners)
        gap = min((q-p-1)%M+1 for q,_,_ in partners)
        pmin = floor+(p-floor)%M
        for k in range((high-low)//(pmin*hq)+1):
            minimum_q_shift = gap+k*hq
            root = (isqrt(minimum_q_shift**2+4*high)-minimum_q_shift)//2
            assert root*(root+minimum_q_shift)<=high<(root+1)*(root+1+minimum_q_shift)
            cap = root if k==0 else min(root,(high-low)//(k*hq))
            layer_total[k] += cuts(floor,cap,p,M)[2]
    columns = 0
    for q, partners in larger.items():
        low = min(lo for _,lo,_ in partners)
        high = max(hi for _,_,hi in partners)
        gap = min((q-p-1)%M+1 for p,_,_ in partners)
        pmin = min(floor+(p-floor)%M for p,_,_ in partners)
        root = (isqrt(gap**2+4*low)+gap)//2
        threshold = root+(root*(root-gap)<low)
        first,last,count = cuts(max(floor,threshold),high//pmin,q,M)
        assert count and first*(first-gap)>=low and (high-low)<first*hp
        columns += count
    return layer_total, columns


def main(root, cap, previous):
    inputs = {name:read(root/name,pin) for name,pin in SOURCE.items()}
    receipt = loads({name:read(cap/name,pin) for name,pin in CAP_FILES.items()}["receipt.json"])
    prior = loads(read(previous/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    data = decompress(inputs["projection.xz"])
    assert sha256(data).hexdigest()=="82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034"
    proj = loads(data)
    handoff = loads(inputs["handoff.json"])
    stock = {i:int(x,16) for i,x in loads(inputs["stocks.json"])}
    all_stock = prod(stock.values())
    assert list(sorted(stock))==list(ORDERS)
    for i,order in ORDERS.items():
        m = stock[i]
        assert gcd(m,all_stock//m)==1 and pow(3,order,m)==1
        assert all(gcd(pow(3,order//p,m)-1,m)==1 for p in prime_factors(order))
    F,B = handoff["denominator"],handoff["prime_floor"]
    E = F*55777
    el,eu = handoff["e_inclusive"]
    L,U = -(-el//E),eu//E
    assert E<el and F*B**3>eu and gcd(E,all_stock)==1
    assert (L,U)==(2454565786328463820568365,2507354555711169472599774)
    g,h,n,a,sigma = parms = native(inputs["order-caps.zip"])
    assert n%(E*all_stock)==0 and sha256(format(n,"x").encode()).hexdigest()==handoff["original_N_sha256"]
    assert 0 < g*n-13*h*eu**2
    assert (g*n-13*h*el**2)**2 < sigma*el**2
    rho = proj["root"]["1"]
    assert g%3**17==0 and (sigma-(13*h*rho)**2)%3**17==0
    t = merge(rho*(1+3**16)*pow(E,-1,3**17)%3**17,3**17,pow(E,-1,32),32)
    assert t==2394525889 and t%864==1
    s17,s19 = gate_rows(E,parms)
    w = next(w for w in proj["windows"] if (w["s"],w["phase"])==(55777,1))
    assert w["physical"]==[L,U]
    states = {row[0]:row for row in w["states"]}
    assert set(states)=={merge(u,17,v,19) for u in s17 for v in s19} and len(states)==112

    bounds = loads(inputs["signed-bounds.json"])
    assert bounds["block31_floor"]==OLD_FLOOR
    cap30 = bounds["factor_intervals"]["30"]["last"]
    cap33 = {r["x_mod17"]:r["last"] for r in loads(inputs["block33-scope.json"])["lanes"]}
    covered33 = loads(inputs["block33-fold.json"])
    assert gcd(int(covered33["covered_product_hex"],16),stock[33])==1
    prior_w = next(w for w in prior["phases"][7]["windows"] if w["key"]==[55777,1])
    floors = {i:B+(1-B)%o for i,o in ORDERS.items()}
    allocations = [(29,30),(29,33),(30,32),(32,33)]
    total, live, orientations = 0,[],[]
    for r,row in sorted(states.items()):
        address = merge(t,P,r,323)
        lo,hi,count = cuts(L,U,address,323*P)
        assert L<=lo<L+323*P and U-323*P<hi<=U
        assert count == row[-1][7]
        total += count
        assert all(address%o!=1 or hi<floors[i] for i,o in ORDERS.items())
        labels = [(i,j) for i,j in combinations_with_replacement(ORDERS,2)
                  if address%gcd(ORDERS[i],ORDERS[j])==1 and hi>=floors[i]*floors[j]]
        assert labels==allocations and labels==[tuple(a) for a,_ in row[4][1]]
        assert all(L>=floors[i]*floors[j] for i,j in labels)
        remaining = []
        for i,j in labels:
            for p,q in ((i,j),(j,i)):
                slot_bounds = {p:min(isqrt(U),U//floors[q]),q:U//floors[p]}
                if 30 in slot_bounds:
                    assert slot_bounds[30]<=cap30
                elif r%17 in cap33:
                    assert slot_bounds[33]<=cap33[r%17]
                else:
                    remaining.append([p,q])
        assert remaining==([[29,33],[33,29],[32,33],[33,32]]
                           if r%17 in (7,8,9,10) else [])
        if remaining:
            live.append((r,lo,hi))
            orientations.extend([r,role] for role in remaining)
    assert len(live)==56 and total==4429408447586
    assert sum((hi-lo)//(323*P)+1 for _,lo,hi in live)==prior_w["refined"]==2214704223792
    code = (dumps(orientations,sort_keys=True,separators=(",",":"))+"\n").encode()
    assert sha256(code).hexdigest()==prior_w["open_orientation_sha256"]
    assert live==[(r["r"],r["first"],r["last"]) for r in receipt["live_bands"]]
    assert lcm(2*ORDERS[29],27)==2*ORDERS[32]==14688
    assert lcm(14688,19)==lcm(16416,17)==M
    assert lcm(P,14688)==17*P and lcm(P,16416)==19*P

    one,two = layers(live,B,True),layers(live,B,False)
    assert one==([64550653,18842066,1978150],98659680)
    assert two==([18443043,6517156,1132040],345308840)
    bound = min(sum(one[0]),one[1])+min(sum(two[0]),two[1])
    assert bound==111463108==receipt["all_numeric_pairs_cap"]
    # Sharpen just the X-smaller family using the actual live band alphabet.
    y_residues = {r%17 for r,_,_ in live}
    possible_differences = {(hi-lo)%17 for lo in y_residues for hi in y_residues}
    assert y_residues=={7,8,9,10}
    assert all((k*19*P)%17 not in possible_differences for k in (1,2))
    assert U-L < B*3*19*P
    refined = one[0][0] + min(sum(two[0]),two[1])
    assert refined==90642892

    # A new three-partner column, distinct from both draft controls.
    p = 296729886817
    qs, labels = (8276393417473,8346645666145,8416897914817), (213,179,145)
    bands = {r:(lo,hi) for r,lo,hi in live}
    assert qs[2]-qs[1]==qs[1]-qs[0]==17*P and (qs[1]-qs[0])%(323*P)!=0
    for q,state in zip(qs,labels,strict=True):
        u,e = p*q,E*p*q
        lo,hi = bands[state]
        assert B<=p<q<OLD_FLOOR and lo<=u<=hi and el<=e<=eu
        assert u%323==state and u%P==t and e%32==1
        assert p%M==numeric_y(state%17) and q%M==numeric_x(state%19)
        assert all(gcd(x,stock[j])==1 for x,j in ((p,33),(q,29),(q,32)))
        assert (sigma-(13*h*e)**2)%3**17==3**16 and n%e!=0
    for row in receipt["integer_pair_controls"]:
        p0,q0,u,e = (row[key] for key in ("p","q","u","e"))
        state = row["r"]
        lo,hi = bands[state]
        p_class,q_class = numeric_x(state%19),numeric_y(state%17)
        if row["smaller_block"]==33:
            p_class,q_class = q_class,p_class
        assert (p0%M,q0%M)==(p_class,q_class)
        assert u==p0*q0 and e==E*u and lo<=u<=hi and el<=e<=eu
        assert B<=p0<q0<OLD_FLOOR and (u%P,u%323,e%32)==(t,state,1)
        assert (sigma-(13*h*e)**2)%3**17==3**16 and n%e==row["N_mod_e"]!=0
        assert gcd(p0,stock[row["smaller_block"]])==gcd(q0,stock[row["larger_block"]])==1
    print("112 original bands, 56 live, four retained stock orientations verified")
    print("layer totals and larger-column caps:",one,two,"combined:",bound)
    print("one fixed 33 slot:",p,"partner states",labels,"gap:",qs[1]-qs[0])
    print("live-band-spacing refinement:",refined)


if __name__=="__main__":
    assert len(sys.argv)==4, "give native-inputs, capacity-package, predecessor-package"
    main(*(Path(s) for s in sys.argv[1:]))
