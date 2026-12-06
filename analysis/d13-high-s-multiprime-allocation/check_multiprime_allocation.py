#!/usr/bin/env python3
"""Reconstruct marked-stock multiprime allocation bounds on the original bridge."""
import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations_with_replacement
from json import dumps,loads
from math import gcd,isqrt,lcm,prod
from pathlib import Path

import check_owner35 as frozen

COVER_SHA = "8944b90f280512b1628003aa3729dc4fdda99d6b55ca5ed9c7f54224f4c97871"
RAW_Q_CONTROL = 6171786074026104821148274869221093214129258578226949286593
PROJECTED_PRIMES = (296990282881,325062414433,606544519393)


def prime_from_archived_children(p, children):
    product = prod(children)
    frozen.check(len(children) == len(set(children)) and all(frozen.trial_prime(q) for q in children)
                 and product*product > p and (p-1) % product == 0 and pow(2,p-1,p) == 1
                 and all(gcd(pow(2,(p-1)//q,p)-1,p) == 1 for q in children),
                 f"archived marked primality proof failed for {p}")


def marked_stock(caps,N,P,R,height_e):
    packets,_,_ = frozen.unpack(caps)
    f = [p**a for p,a in packets]
    q,p2,p3 = frozen.MARKS
    mark = q*p2*p3
    raw = {i:frozen.exact_div(f[i],prod(frozen.SMALL.get(i,()))) for i in frozen.ORDERS}
    frozen.check(frozen.trial_prime(q),"wrong literal q primality")
    prime_from_archived_children(p2,(14022781,7717664509))
    prime_from_archived_children(p3,(269572596143,))
    frozen.check(f[28] > height_e[1] and N == f[28]*P*mark*prod(R.values()) and
                 prod(raw.values()) == mark*prod(R.values()) and
                 gcd(mark,prod(R.values())) == gcd(P,mark*prod(R.values())) == 1,
                 "wrong exact marked/unmarked source stock")
    owners = [29,29,32]
    for p,i in zip(frozen.MARKS,owners):
        order = frozen.ORDERS[i]
        frozen.check([b for b in raw if raw[b] % p == 0] == [i] and raw[i] % p**2 != 0
                     and p % order == 1 and pow(3,order,p) == 1
                     and all(pow(3,order//ell,p) != 1 for ell in (2,3,17)),
                     f"wrong native marker owner, order or multiplicity for {p}")
    return f[28],raw,owners


def allocation_rows(F,m,packets,height_e,native,roots,floors):
    cap = height_e[1]//(F*frozen.FLOOR**m)
    menu = frozen.bounded_menu(packets,frozen.LOW_S+1,cap)
    frozen.check(menu == [s for s in frozen.bounded_products(packets,cap) if s > frozen.LOW_S],
                 "the two exact known-divisor traversals differ")
    stats = Counter()
    branches = []

    @lru_cache(maxsize=None)
    def forced_read(s,ell):
        return frozen.local_read(F*s,1,ell,*native)

    for owners in combinations_with_replacement(sorted(frozen.ORDERS),m):
        orders = [frozen.ORDERS[i] for i in owners]
        floor_product = prod(floors[i] for i in owners)
        common = gcd(*orders)
        compat = gcd(common,frozen.MODULUS)
        forced = tuple(ell for ell in (17,19) if all(order % ell == 0 for order in orders))
        for tag,target in roots.items():
            active = []
            for s in menu:
                E = F*s
                lo,hi = max(floor_product,frozen.ceil_div(height_e[0],E)),height_e[1]//E
                if lo > hi or gcd(E,frozen.MODULUS) != 1:
                    continue
                stats["height"] += 1
                if (target-E) % compat:
                    continue
                stats["phase_compat"] += 1
                if not all(forced_read(s,ell) for ell in forced):
                    continue
                # Clip the product progression itself. Both physical cuts
                # are already represented in [lo,hi].
                product_class = target*pow(E,-1,frozen.MODULUS) % frozen.MODULUS
                residue,step = frozen.join(product_class,frozen.MODULUS,1,common)
                first = lo+(residue-lo) % step
                if first > hi:
                    continue
                active.append(s)
                stats["live"] += 1
            if active:
                branches.append((len(active),owners,tag,active))
    branches.sort()
    n,owners,tag,first_rows = branches[0]
    first = (n,owners,tag,first_rows if n <= 10 else [first_rows[0],first_rows[-1]])
    return dict(F=F,unmarked_multiplicity=m,known_divisor_cap=cap,known_divisors=len(menu),
                minimum_row_count_ties=sum(b[0] == n for b in branches),
                branch_count=len(branches),stages=stats,first_by_row_count=first,
                branch_fingerprint_sha256=sha256(dumps(branches,separators=(",",":")).encode()).hexdigest()), menu


def last_prime_chart(E,prefix,owner,last_min,tag,height_e,roots):
    W = prod(prefix)
    EW = E*W
    order = frozen.ORDERS[owner]
    lo,hi = max(last_min,frozen.ceil_div(height_e[0],EW)),height_e[1]//EW
    residue,step = frozen.join(roots[tag]*pow(EW,-1,frozen.MODULUS) % frozen.MODULUS,
                               frozen.MODULUS,1,order)
    first = lo+(residue-lo) % step
    return lo,hi,first,step


def cube_floor(n):
    lo,hi = 0,1 << ((n.bit_length()+2)//3)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    return lo


def projected_control(p3,P,R,native,height_e,height_k,roots,floors):
    N,_,H,_,sigma = native
    s = 1893137
    E = p3*s
    p1,p2,p3_candidate = PROJECTED_PRIMES
    p = p1*p2*p3_candidate
    e = E*p
    m = frozen.ORDERS[29]
    lo,hi,first,step = last_prime_chart(E,(p1,p2),29,max(floors[29],p2),17,height_e,roots)
    frozen.check(P % s == 0 and floors[29] <= p1 <= p2 <= p3_candidate and
                 all(t % m == 1 and frozen.trial_prime(t) for t in PROJECTED_PRIMES) and
                 lo <= first <= p3_candidate <= hi and (p3_candidate-first) % step == 0
                 and e % frozen.MODULUS == roots[17] and e % 96 == 17
                 and height_e[0] <= e <= height_e[1] and height_k[0]*e <= N <= height_k[1]*e
                 and (sigma-(13*H*e)**2) % frozen.PHASE == 3**18,
                 "wrong physical/phase prime projection")
    local = [ell for ell in frozen.SQUARES if frozen.local_read(E,p,ell,*native)]
    stock_gcds = [gcd(t,R[29]) for t in PROJECTED_PRIMES]
    frozen.check(17 in local and 19 in local and stock_gcds == [1,1,1] and N%e != 0,
                 "projected primes unexpectedly supply original stock")
    first_factor_hi = cube_floor(height_e[1]//E)
    prefix_count = (first_factor_hi-floors[29])//m+1
    frozen.check(floors[29] <= p1 <= first_factor_hi and prefix_count > 0,
                 "smallest-factor bound violated by literal projection")
    return dict(s=s,owner_multiset=[29,29,29],tag=17,prime_projection=list(PROJECTED_PRIMES),
                first_factor_projection=[floors[29],first_factor_hi,m,prefix_count],
                projected_e=e,last_prime_chart=[lo,hi,first,step],local_square_selectors=local,
                stock_gcds=stock_gcds,exact_quotient=False)


def literal_controls(P,raw,native,height_e,height_k):
    N,A,H,g,sigma = native
    q,_,p3 = frozen.MARKS
    controls = []
    for e,marked,j in ((frozen.ADVERSE_E,q*p3,2),(RAW_Q_CONTROL,q,1)):
        k = frozen.exact_div(N,e)
        s = frozen.exact_div(e,marked)
        trace = g*k-13*H*e
        lower = sigma-trace**2
        upper = lower+52*A
        m = 3**(2*j+1)
        frozen.check(gcd(e,prod(raw.values())) == marked and gcd(e,P) == s
                     and P%s == 0 and s > frozen.LOW_S and e%96 in (1,17)
                     and trace > 0 and lower > 0 and upper > 0
                     and lower%m == upper%m == 3**(2*j)
                     and isqrt(lower)**2 != lower and isqrt(upper)**2 != upper
                     and height_e[0] <= e <= height_e[1] and height_k[0] <= k <= height_k[1],
                     "archived exact divisor changed")
        controls.append(dict(e=e,s=s,marked_stock=marked,tag=e%96,local_depth=j,
                             k_hex_sha256=frozen.hex_sha(k),integer_square_flags=[False,False]))
    common = gcd(frozen.ORDERS[29],frozen.ORDERS[32])
    joined = lcm(frozen.ORDERS[29],frozen.ORDERS[32])
    frozen.check(common == 2448 and joined == 7344 and q*p3%common == 1
                 and q*p3%joined == 2449,"native counterexample to the combined owner order changed")
    controls[0].update(product_common_order=common,product_common_residue=1,
                       incorrect_lcm_order=joined,product_lcm_residue=2449)
    return controls


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps",type=Path)
    parser.add_argument("handoff",type=Path)
    parser.add_argument("closed_qp3_receipt",type=Path)
    args = parser.parse_args()
    prior = loads(frozen.pin(args.closed_qp3_receipt.read_bytes(),COVER_SHA))
    frozen.check(prior["coverage_scope"] == "original fixed-U j=9 high-s one-prime" and
                 prior["terminal_transition"] == {"before_open":[[29,1]],"closed_now":[29,1],"after_open":[]},
                 "wrong conditional prior coverage")
    handoff = loads(frozen.pin(args.handoff.read_bytes(),frozen.HANDOFF))
    caps = args.caps.read_bytes()
    packets,N,A,H,g,sigma,_,P,R,height_e,height_k = frozen.stock_inputs(caps,handoff)
    native = N,A,H,g,sigma
    f28,raw,owners = marked_stock(caps,N,P,R,height_e)
    q,p2,p3 = frozen.MARKS
    frozen.check(g % frozen.PHASE == 0 and (52*A) % frozen.PHASE == 0
                 and height_e == (frozen.ceil_div(N,height_k[1]),N//height_k[0]),
                 "wrong native trace or physical cut relation")
    roots = {tag:frozen.join(root,frozen.PHASE,tag%32,32)[0] for tag,root in frozen.ROOTS.items()}
    floors = {i:1+order*frozen.ceil_div(frozen.FLOOR-1,order) for i,order in frozen.ORDERS.items()}
    cap_rows = []
    for label,F in (("1",1),("q",q),("p2",p2),("p3",p3),("qp2",q*p2),("qp3",q*p3)):
        caps_m = [height_e[1]//(F*frozen.FLOOR**m) for m in range(2,6)]
        frozen.check(caps_m[-1] <= frozen.LOW_S,"unexpected high-s multiplicity beyond scope")
        cap_rows.append([label,F,*caps_m])
    best = min((cap,label,m,F) for label,F,*caps_m in cap_rows
               for m,cap in enumerate(caps_m,2) if cap > frozen.LOW_S)
    frozen.check(best == (4268939,"p3",3,p3),"smallest high-s stock multiplicity cap differs")
    smallest,menu = allocation_rows(p3,3,packets,height_e,native,roots,floors)
    q_pair,_ = allocation_rows(q,2,packets,height_e,native,roots,floors)
    q_triple,_ = allocation_rows(q,3,packets,height_e,native,roots,floors)
    frozen.check(smallest["first_by_row_count"] == (1,(29,29,29),17,[1893137])
                 and len(menu) == 10,"smallest surviving native marked branch differs")
    frozen.check(q_triple["first_by_row_count"] == (6,(33,33,33),17,
                 [23229617,400217009,2136485489,4353286577,8279300849,15101524337]),
                 "smallest mixed-q triple branch differs")
    out = dict(coverage_scope="necessary stock allocation in the original fixed-U j=9 high-s bridge",
               inherited=["witness-to-quotient and original square equations","f28 prime beyond the e cut",
                          "prime floor on unmarked stock","simultaneous p2,p3 exclusion","pure-stock exclusion"],
               orders=frozen.ORDERS,progression_floors=floors,native_mark_owners=owners,signed_product_roots=roots,
               caps_by_mark_and_unmarked_multiplicity=cap_rows,cap_columns=[2,3,4,5],
               smallest_cap_branch=smallest,smallest_cap_menu=menu,q_only_pair=q_pair,q_only_triple=q_triple,
               projected_prime_control=projected_control(p3,P,R,native,height_e,height_k,roots,floors),
               exact_archived_controls=literal_controls(P,raw,native,height_e,height_k),
               source_pins=dict(caps_sha256=frozen.CAPS,handoff_sha256=frozen.HANDOFF,
                                closed_qp3_coverage_sha256=COVER_SHA,original_N_hex_sha256=frozen.hex_sha(N),
                                f28_hex_sha256=frozen.hex_sha(f28),
                                reduced_stock_hex_sha256={i:frozen.hex_sha(v) for i,v in R.items()},
                                e_inclusive=list(height_e),k_endpoint_hex_sha256=[frozen.hex_sha(k) for k in height_k]))
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
