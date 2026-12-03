#!/usr/bin/env python3
"""Exact first-factor obstruction for p3, owners (29,29,29), tag 17, s=1893137."""
import argparse
from hashlib import sha256
from json import dumps,loads
from math import gcd,prod
from pathlib import Path

import check_multiprime_allocation as allocation
import check_owner35 as frozen

PRIOR_SHA = "fd3066632e4d667b44fbf2974fc71eb6c60ecc5198e1f3e623fe61105ae72555"
STOCK_SHA = "9bc2a885f424dd618528565550f322d0db06b4720b1423cc2010f949f662a2c8"
S = 1893137
TAG = 17
OWNERS = (29,29,29)
BATCH = 512
STRIDE = 7


def covers(count,tiles):
    cursor = 0
    for lo,hi in tiles:
        if lo != cursor or not lo < hi <= count:
            return False
        cursor = hi
    return cursor == count


def clipped_progression(root,step,low,high):
    first = low+(root-low) % step
    if first > high:
        return first,0
    return first,(high-first)//step+1


def contiguous_fold(first,step,count,stock):
    # Reduce exact products of consecutive half-open blocks.
    tiles = [(i,min(i+BATCH,count)) for i in range(0,count,BATCH)]
    frozen.check(covers(count,tiles),"wrong contiguous factor coverage")
    fold = 1
    transcript = sha256()
    for lo,hi in tiles:
        block = prod(range(first+step*lo,first+step*hi,step)) % stock
        fold = fold*block % stock
        transcript.update(f"{lo},{hi},{block:x}\n".encode("ascii"))
    return fold,tiles,transcript.hexdigest()


def transposed_fold(first,step,count,stock):
    # Regroup by index modulo STRIDE and reduce each literal factor.
    lines = []
    total = 0
    full,tail = divmod(count,STRIDE)
    fold = 1
    for r in range(STRIDE):
        n = full+(r<tail)
        if n:
            frozen.check(r+(n-1)*STRIDE < count <= r+n*STRIDE,
                         "wrong clipped tail of a strided class")
        else:
            frozen.check(r >= count,"strided class dropped a possible index")
        row = 1
        start = first+r*step
        stride_step = STRIDE*step
        for x in range(start,start+n*stride_step,stride_step):
            row = row*x % stock
        lines.append([r,n,format(row,"x")])
        fold = fold*row % stock
        total += n
    frozen.check(total == count,"residue-class traversal has incomplete coverage")
    return fold,lines


def branch_box(F,N,A,H,g,sigma,height_e,height_k,order):
    # Keep both exact original height cuts for e=E*u and e*k=N.
    E = F*S
    elo,ehi = height_e
    klo,khi = height_k
    ul,uh = frozen.ceil_div(elo,E),ehi//E
    frozen.check((ul,uh) == (frozen.ceil_div(N,E*khi),N//(E*klo)),
                 "original e/k cuts no longer agree for this known factor")
    root,modulus = frozen.join(frozen.ROOTS[TAG],frozen.PHASE,TAG%32,32)
    frozen.check(modulus == frozen.MODULUS and g % frozen.PHASE == 0
                 and 52*A % frozen.PHASE == 0 and gcd(E,modulus) == 1
                 and (sigma-(13*H*root)**2) % frozen.PHASE == 3**18,
                 "wrong original signed phase data")
    u_residue,u_step = frozen.join(root*pow(E,-1,modulus) % modulus,modulus,1,order)
    first_u,n_u = clipped_progression(u_residue,u_step,ul,uh)
    frozen.check(n_u > 0,"pinned native product projection unexpectedly empty")
    last_u = first_u+u_step*(n_u-1)
    frozen.check(first_u-u_step < ul <= first_u <= last_u <= uh < last_u+u_step,
                 "wrong clipped original signed product interval")
    for u in (first_u,last_u):
        e = E*u
        frozen.check(elo <= e <= ehi and klo*e <= N <= khi*e
                     and e % modulus == root and e % 96 == TAG and u % order == 1,
                     "signed product endpoint left an original cut")
    return E,[ul,uh],[first_u,last_u,u_step,n_u]


def archive_controls(prior,E,N,R,raw,native,height_e,height_k,first,high,order):
    q,_,_ = frozen.MARKS
    frozen.check(raw[29] % q == 0 and raw[29] % (q*q) != 0 and gcd(R[29],q) == 1,
                 "native marked-prime multiplicity or reduced-stock control changed")
    projection = prior["projected_prime_control"]
    ps = projection["prime_projection"]
    e = E*prod(ps)
    frozen.check(projection["s"] == S and projection["owner_multiset"] == list(OWNERS)
                 and projection["tag"] == TAG and e == projection["projected_e"]
                 and ps == sorted(ps) and all(p % order == 1 and frozen.trial_prime(p) for p in ps)
                 and first <= ps[0] <= high and e % 96 == TAG and e % frozen.PHASE == frozen.ROOTS[TAG]
                 and height_e[0] <= e <= height_e[1] and height_k[0]*e <= N <= height_k[1]*e
                 and all(gcd(p,R[29]) == 1 for p in ps) and N % e != 0,
                 "native projected triple or its absent exact quotient changed")
    lower,flags = frozen.exact_read(frozen.ADVERSE_E,*native,*height_k,*height_e)
    frozen.check(flags == (False,False) and lower % 3**5 == 3**4,
                 "old exact-quotient square adverse control changed")
    return dict(raw_owner29_marked_q=q,raw_q_multiplicity=1,reduced_q_gcd=1,
                projected_prime_triple=ps,projected_e=e,exact_projected_quotient=False,
                archived_exact_nonsquare_divisor=frozen.ADVERSE_E)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps",type=Path)
    parser.add_argument("handoff",type=Path)
    parser.add_argument("allocation_receipt",type=Path)
    args = parser.parse_args()
    prior = loads(frozen.pin(args.allocation_receipt.read_bytes(),PRIOR_SHA))
    q,p2,p3 = frozen.MARKS
    frozen.check(prior["smallest_cap_branch"]["F"] == p3 and
                 prior["smallest_cap_branch"]["first_by_row_count"] == [1,list(OWNERS),TAG,[S]],
                 "wrong pinned multiprime predecessor or target branch")
    handoff = loads(frozen.pin(args.handoff.read_bytes(),frozen.HANDOFF))
    caps = args.caps.read_bytes()
    _,N,A,H,g,sigma,_,P,R,height_e,height_k = frozen.stock_inputs(caps,handoff)
    f28,raw,_ = allocation.marked_stock(caps,N,P,R,height_e)
    stock = R[29]
    native = N,A,H,g,sigma
    order = frozen.ORDERS[29]
    frozen.check(frozen.hex_sha(stock) == STOCK_SHA and stock.bit_length() == 1013
                 and P % S == 0 and S > frozen.LOW_S and order == 2448
                 and N == f28*P*q*p2*p3*prod(R.values()),
                 "wrong native reduced block, known factor, or literal quotient stock")
    E,product_box,signed_box = branch_box(p3,*native,height_e,height_k,order)
    last_u = signed_box[1]
    upper = allocation.cube_floor(last_u)
    first,count = clipped_progression(1,order,frozen.FLOOR,upper)
    frozen.check(upper**3 <= last_u < (upper+1)**3 and count > 0
                 and [first,upper,order,count] == prior["projected_prime_control"]["first_factor_projection"],
                 "wrong sorted smallest-prime projection")
    last = first+order*(count-1)
    frozen.check(first-order < frozen.FLOOR <= first <= last <= upper < last+order
                 and (last+order)**3 > last_u,"wrong endpoints or false upper successor")
    controls = archive_controls(prior,E,N,R,raw,native,height_e,height_k,first,upper,order)
    fold,blocks,block_sha = contiguous_fold(first,order,count,stock)
    alternative,classes = transposed_fold(first,order,count,stock)
    g0,g1 = gcd(fold,stock),gcd(alternative,stock)
    frozen.check(fold == alternative,f"independent exact factor folds disagree: {g0}, {g1}")
    frozen.check(g0 == g1 == 1,f"remaining genuine stock obstacle: product gcd {g0}")
    truncated = fold*pow(last,-1,stock) % stock
    frozen.check(gcd(truncated,stock) == 1 and truncated != fold and
                 not covers(count,[(0,count-1)]) and not covers(count,blocks[:-1]),
                 "literal omission controls failed")
    controls.update(upper_successor=last+order,omitted_last_address=last,
                    omitted_last_address_fold_sha256=frozen.hex_sha(truncated),
                    omitted_last_address_gcd=1,omitted_last_batch=list(blocks[-1]))
    result = dict(scope="F=p3, three unmarked owner-29 factors with multiplicity, tag 17, s=1893137",
                  marked_F=p3,known_s=S,owners=OWNERS,signed_tag=TAG,physical_u_box=product_box,
                  signed_u_progression=signed_box,smallest_factor=[first,upper,order,count],
                  last_factor_address=last,stock_hex_sha256=STOCK_SHA,stock_fold_gcd=g0,
                  fold_hex=format(fold,"x"),fold_hex_sha256=frozen.hex_sha(fold),
                  contiguous_batches=len(blocks),contiguous_batch_sha256=block_sha,
                  transposed_stride=STRIDE,transposed_classes=classes,controls=controls,
                  quotient_identity="k=f28*q*p2*(P/s)*prod(R_i for i!=29)*(R_29/u)",
                  source_pins=dict(caps_sha256=frozen.CAPS,handoff_sha256=frozen.HANDOFF,
                                   allocation_receipt_sha256=PRIOR_SHA,numerator_hex_sha256=frozen.hex_sha(N),
                                   e_inclusive=height_e,k_endpoint_hex_sha256=[frozen.hex_sha(k) for k in height_k]))
    print(dumps(result,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
