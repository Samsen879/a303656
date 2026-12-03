#!/usr/bin/env python3
"""Verify the frozen high-s one-prime sector for owner 33, signed tag 1."""
import argparse
from collections import Counter
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path

import audit_next_sector as previous
import check_owner35 as frozen

TARGET = (33, 1)
CLOSED_35 = {(35, 1), (35, 17)}
DIVISOR_SHA = "d16d6485c1faa29eaad86035a49e183a042e41ce0b8d00bac42b06bba22d1e41"
PRIOR_RECEIPT_SHA = "b1376adfee0aeab1186eee084a60dad89036e47a6f252ff575e138548c391bd9"
PLAN = [33, 1, 134, 717752883, 20855622, 8516027]
Q = 17
Q2 = Q**2
Q3 = Q**3
SQUARES_Q = {x*x % Q for x in range(Q)}
SQUARES_Q3 = {x*x % Q3 for x in range(Q3)}


def depth_one_upper(E, p, native):
    """Retest the original upper square modulo 17³ after exact cancellation."""
    N, A, H, g, sigma = native
    frozen.check(N % Q3 == Q2*(N//Q2 % Q) and N//Q2 % Q != 0
                 and (sigma+52*A) % Q2 == 0, "wrong native 17-adic constants")
    frozen.check(E % Q == 0 and E % Q2 != 0 and p % Q != 0, "wrong depth-one address")
    divisor = (E//Q)*p % Q3
    trace = (g*(N//Q)*pow(divisor, -1, Q3)-13*H*E*p) % Q3
    upper = (sigma+52*A-trace*trace) % Q3
    scaled_trace = (g*(N//Q)-13*H*E*p*divisor) % Q3
    scaled_upper = ((sigma+52*A)*divisor*divisor-scaled_trace*scaled_trace) % Q3
    frozen.check(trace % Q == 0 and upper % Q2 == 0 and scaled_upper % Q2 == 0,
                 "depth-one upper normalization fails")
    unit = divisor % Q
    normalized = upper//Q2
    normalized_scaled = scaled_upper//Q2
    frozen.check(normalized_scaled == normalized*unit*unit % Q and
                 (normalized in SQUARES_Q) == (upper in SQUARES_Q3) ==
                 (scaled_upper in SQUARES_Q3), "independent depth-one 17³ reads differ")
    return normalized, normalized in SQUARES_Q


def moving_gate_control(row, masks):
    s, first, step, count = row
    accepted, period = masks[17]
    if not accepted or len(accepted) == period or count < period:
        return None
    bad = next(j for j in range(period) if j not in accepted)
    good = accepted[0]
    # An even sharper countercontrol is a mask with different unit residues,
    # so this exercises the two square tests beyond the zero-denominator guard.
    if (first+step*bad) % 17 == 0:
        bad = next((j for j in range(period) if j not in accepted and (first+step*j) % 17), None)
        if bad is None:
            return None
    return [s, good, first+step*good, bad, first+step*bad, list(accepted)]


def checked_plan(receipt, table, F, masks_for):
    prior = loads(frozen.pin(receipt, PRIOR_RECEIPT_SHA))
    frozen.check(prior["lane_inventory_sha256"] == previous.LANE_SHA and
                 prior["known_divisor_sha256"] == DIVISOR_SHA and
                 prior["selected"][:2] == [35, 1] and prior["stock_fold_gcd"] == 1 and
                 prior["previously_verified"] == [35, 17], "wrong prior sector receipt")
    scores = [row for row in prior["predictions"] if tuple(row[:2]) not in CLOSED_35]
    frozen.check(len(scores) == 10 and {tuple(row[:2]) for row in scores} == set(table)-CLOSED_35
                 and all(row[2:4] == [len(table[tuple(row[:2])]),
                                       sum(lane[3] for lane in table[tuple(row[:2])])]
                         for row in scores), "wrong open-sector score inventory")
    choice = min(scores, key=lambda row: (sum(row[-2:]), *row[:2]))
    lanes = table[TARGET]
    frozen.check(choice == PLAN and previous.prediction(lanes, F, masks_for) == PLAN[-2:],
                 "predicted wheel workload no longer matches")
    return scores


def audit(lanes, F, native, modulus, masks_for):
    records, addresses, depth_controls = [], [], {}
    visits = [0, 0]
    shape, refinement = Counter(), Counter()
    direct_fold = 1
    moving = None
    for row in lanes:
        s, first, step, count = row
        E = F*s
        masks = masks_for(E, first, step)
        cleared = previous.cleared_masks(E, first, step, native)
        frozen.check(masks == cleared, f"square masks disagree for s={s}")
        frozen.check(step % 19 == 0 and first % 19 == 1 and masks[19][1] == 1 and
                     step % 17 != 0 and masks[17][1] == 17,
                     f"wrong owner-33 forced/moving mask geometry at s={s}")
        shape["forced19_pass" if masks[19][0] else "forced19_fail"] += 1
        if moving is None and masks[19][0]:
            moving = moving_gate_control(row, masks)
        indices = previous.survivors(count, masks, frozen.WHEEL, False)
        independent = previous.survivors(count, cleared, frozen.ALT_WHEEL, True)
        frozen.check(indices == independent and len(set(indices)) == len(indices) and
                     all(0 <= j < count for j in indices), f"wheel coverage disagreement at s={s}")
        for ix, (wheel, local) in enumerate(((frozen.WHEEL, masks), (frozen.ALT_WHEEL, cleared))):
            offsets, period = previous.wheel_plan(local, wheel, ix == 1)
            visits[ix] += previous.clipped_visits(offsets, period, count)
        points = [(s, j, first+step*j) for j in indices]
        accepted_depth = 0
        total_depth = 0
        for _, j, p in points:
            stock_gcd = gcd(p, modulus)
            frozen.check(stock_gcd == 1, f"nonunit stock intersection at s={s}, p={p}")
            direct_fold = direct_fold*p % modulus
            if E % Q == 0 and E % Q2:
                normal, ok = depth_one_upper(E, p, native)
                total_depth += 1
                accepted_depth += int(ok)
                depth_controls.setdefault("pass" if ok else "fail", [s, j, p, normal])
        if E % Q == 0 and E % Q2:
            refinement["pass"] += accepted_depth
            refinement["fail"] += total_depth-accepted_depth
        records.append([s, first, step, count, len(points), previous.digest(points),
                        len(masks[17][0]), bool(masks[19][0]), total_depth, accepted_depth])
        addresses.extend(points)
    product = prod(p for _, _, p in addresses)
    frozen.check(visits == PLAN[-2:] and sum(shape.values()) == PLAN[2] and
                 len(records) == PLAN[2] and sum(r[3] for r in records) == PLAN[3],
                 "receipt omitted part of the frozen sector")
    frozen.check(len(addresses) == sum(r[4] for r in records) and
                 product % modulus == direct_fold and gcd(product, modulus) == 1 and
                 gcd(direct_fold, modulus) == 1, "fold or direct-product disagreement")
    frozen.check(addresses and moving is not None, "missing native address controls")
    last = addresses[-1]
    without_last = previous.digest(addresses[:-1])
    full = previous.digest(addresses)
    frozen.check(without_last != full, "address digest did not detect omission")
    return dict(per_lane=records, survivor_count=len(addresses), survivor_sha256=full,
                omitting_last_survivor_sha256=without_last, last_survivor=last,
                lane_shape=shape, moving_17_control=moving, depth_one_upper_17_cubed=refinement,
                depth_one_controls=depth_controls, stock_fold_gcd=1, stock_individual_gcd=1,
                fold_hex=format(direct_fold, "x")), addresses


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps", type=Path)
    parser.add_argument("handoff", type=Path)
    parser.add_argument("prior_receipt", type=Path)
    args = parser.parse_args()
    handoff = loads(frozen.pin(args.handoff.read_bytes(), frozen.HANDOFF))
    packets, N, A, H, g, sigma, F, P, R, height_e, height_k = frozen.stock_inputs(args.caps.read_bytes(), handoff)
    native = N, A, H, g, sigma
    frozen.check(frozen.ORDERS[33] == 8208 == 432*19 and 8208 % 17 != 0
                 and all(q < frozen.FLOOR and frozen.trial_prime(q) for q in frozen.SQUARES),
                 "wrong native order or selector primes")
    menu, table = previous.reconstruct_inventory(packets, F, P, height_e)
    frozen.check(previous.digest((s,) for s in menu) == DIVISOR_SHA, "prior divisor digest changed")
    masks_for = previous.make_primary_masks(native)
    scores = checked_plan(args.prior_receipt.read_bytes(), table, F, masks_for)
    modulus = R[33]
    result, addresses = audit(table[TARGET], F, native, modulus, masks_for)
    s, j, p = addresses[0]
    E, e = F*s, F*s*p
    frozen.check(P % s == 0 and
                 height_e[0] <= e <= height_e[1] and height_k[0]*e <= N <= height_k[1]*e and
                 e % 96 == 1 and e % frozen.PHASE == frozen.ROOTS[1] and
                 p % frozen.ORDERS[33] == 1 and
                 all(frozen.local_read(E, p, q, *native) for q in frozen.SQUARES) and
                 N % e != 0 and modulus % p != 0, "wrong native signed projection control")
    ms, _, good, _, bad, _ = result["moving_17_control"]
    frozen.check(frozen.local_read(F*ms, good, 17, *native) and
                 not frozen.local_read(F*ms, bad, 17, *native) and
                 good % 19 == bad % 19 == 1, "wrong moving-gate adverse control")
    lower, flags = frozen.exact_read(frozen.ADVERSE_E, *native, *height_k, *height_e)
    frozen.check(flags == (False, False) and lower % 3**5 == 3**4,
                 "bad original exact-quotient control")
    result.update(target=TARGET, scheduler_choice=PLAN, previously_open_scores=scores,
                  known_divisors=len(menu), known_divisor_sha256=DIVISOR_SHA,
                  lane_inventory_sha256=previous.LANE_SHA, prior_tag1_receipt_sha256=PRIOR_RECEIPT_SHA,
                  reduced_stock_sha256=frozen.hex_sha(modulus), reduced_stock_bits=modulus.bit_length(),
                  native_projection_control=[s,j,p,1], archived_nonsquare_divisor=frozen.ADVERSE_E,
                  still_open=[list(key) for key in frozen.TABLE if key not in CLOSED_35 and key != TARGET])
    print(dumps(result, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
