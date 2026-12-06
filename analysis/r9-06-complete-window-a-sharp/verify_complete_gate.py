#!/usr/bin/env python3
"""Independent rational verification of the R9 complete H-only endpoint gate.

No R8 implementation, scalar ledger, histogram or band vector is imported.
The analytic inequalities are in H_ONLY_COMPLETE_ENDPOINT.md. This checks
their exact constants and uniform endpoint majorants, not a finite sampling
of Z or X. Python standard library only.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from time import perf_counter
import argparse
import json


def floor(x):
    return x.numerator // x.denominator


def check_order_inputs():
    # Constants from the audited R8 half-divisor argument.
    half_divisor_coeff = F(1001, 500) + F(1503, 250 * 38) + F(1, 100)
    assert half_divisor_coeff < F(9, 4)
    fresh_half_coeff = (1+F(501,500)
                         +F(501,500)/(F(1,2)*(F(1,2)-F(10,69))*38)
                         +F(1,100))
    assert fresh_half_coeff == F(251431,116375) < F(9,4)
    assert F(154966, 2**27) < F(1, 100)
    assert 13700**4 < 2**55
    assert F(51, 40)**2 > F(203, 125)
    assert 55 * F(693147, 10**6) - F(2, 1000) > 38
    half_over_sqrtZ = F(9, 4) * F(51, 40) / 38
    # Independently bound the full Q, including both entire reservoirs.
    log3_upper, log5_upper = F(1098613, 10**6), F(1609438, 10**6)
    full_Q_coeff = (1+F(11,1000*38)+log3_upper/2+F(9,100)*log5_upper/2
                    +(log3_upper/2+F(3,10)*log5_upper/2)/2**27)
    assert 1-F(11,1000*38) > F(999,1000)
    assert full_Q_coeff < F(203,125)

    old23 = (F(6849, 6850) * F(693147, 6 * 10**6)
             - half_over_sqrtZ - F(56 * 7, 10 * 6 * 2**27))
    old0 = (F(6849, 6850) * F(693147, 2 * 10**6)
            - half_over_sqrtZ - F(56 * 7, 10 * 2 * 2**27))
    assert old23 > F(1, 25)
    assert old0 > F(1, 4)

    # New use of psi(H3) = log lcm(1,...,H3), BMOR Cor. 1.7 at q=1.
    logH3_above19 = F(55, 2) * F(693147, 10**6) - F(1, 6849) - 19
    assert logH3_above19 == F(168201833, 2739600000) > 0
    rho = F(6849, 6850) * (1 - F(11, 19000))
    assert rho == F(130055661, 130150000)
    new23 = rho / 6 - half_over_sqrtZ
    new0 = rho / 2 - half_over_sqrtZ
    assert new23 - F(9, 100) == F(547899, 520600000) > 0
    assert new0 - F(2, 5) == F(12569447, 520600000) > 0

    # New parameterized full divisor lemma, specialized at sigma=19/36.
    sigma, beta = F(19, 36), F(17, 36)
    assert 1 / (beta - F(10, 69)) == F(828, 271)
    assert beta * 38 == F(323, 18) > 25 * F(7, 10)
    assert F(154966, 2**25) < F(1, 200)
    frac_coeff = (1 + F(501, 500) * sigma / beta
                  + F(501, 500) / (beta * (beta-F(10, 69)) * 38)
                  + F(1, 200))
    assert frac_coeff == F(40186227, 17506600) < F(23, 10)
    assert 20**36 < 2**55 * 7**36
    frac23 = F(5, 36)*rho - F(23, 10)*F(51, 40)*F(7, 20)/38
    assert frac23 == F(23276723, 208240000) > F(1, 9)

    # Complete QI+ support comparison; log85<5 is used.
    split_margin = (F(1, 1000) - F(1, 840 * 38)) * 2**55 - 5
    assert split_margin > 0
    return {
        "half_divisor_coefficient": str(half_divisor_coeff),
        "fresh_half_divisor_coefficient_from_parameterized_lemma": str(fresh_half_coeff),
        "independent_full_Q_log_upper_over_Z": str(full_Q_coeff),
        "old_A23_saving_lower": str(old23),
        "old_A0_saving_lower": str(old0),
        "new_log_h_over_sqrtZ_lower": str(rho),
        "new_A23_saving_lower": str(new23),
        "new_A0_saving_lower": str(new0),
        "new_A23_margin_over_9_100": str(new23 - F(9, 100)),
        "new_A0_margin_over_2_5": str(new0 - F(2, 5)),
        "fractional_sigma": str(sigma),
        "fractional_complete_divisor_coefficient_upper": str(frac_coeff),
        "fractional_A23_saving_lower": str(frac23),
        "fractional_A23_margin_over_1_9": str(frac23 - F(1, 9)),
        "logH3_above19": str(logH3_above19),
        "signed_support_exact_margin": str(split_margin),
    }


def uniform_gate(shift, A23, A0):
    """Prove all six branches <= epsilon/8 for the entire Z range.

    C >= L - shift*sqrtZ, .999Z < L <= 1.624Z.
    sqrtZ > 2^27 and sqrtZ < Z/2^27 throughout Z>=2^55.
    The latter supplies positive coefficients times Z in branches 3--6,
    so their minima follow at Z=2^55; no numeric Z loop is used.
    """
    log2_upper = F(7, 10)
    z_min, sqrt_lower = 2**55, 2**27
    logM_binary, logtinv_binary, epsilon_binary = 26000, 20, 220
    # The coefficient of epsilon/8 is +3 binary logarithm units.
    H1_cost = (10 + 3 + 2 * logtinv_binary + epsilon_binary
               + F(7, 6) * logM_binary) * log2_upper
    H2_cost = (10 + 3 + 2 * logtinv_binary + epsilon_binary
               + F(1, 2) * logM_binary) * log2_upper
    H1_saving = A23 - F(2, 3) * shift
    H2_saving = A0 - shift / 2
    assert H1_saving > 0 and H2_saving > 0
    H1_margin = H1_saving * sqrt_lower - H1_cost
    H2_margin = H2_saving * sqrt_lower - H2_cost

    # log tau(D) <= log2 + logD/2; logD < L-.499Z.
    S1_coeff = (F(499, 1000) * (F(2, 3) + F(1, 2048))
                - F(203, 125 * 2048)
                - F(2, 3) * shift / sqrt_lower)
    S1_cost = (15 + 131072 + 3 + 2 * logtinv_binary + epsilon_binary
               + F(7, 6) * logM_binary) * log2_upper
    S2_coeff = F(499, 2000) - shift / (2 * sqrt_lower)
    S2_cost = (15 + 1 + 3 + 2 * logtinv_binary + epsilon_binary
               + F(1, 2) * logM_binary) * log2_upper
    S1_margin = S1_coeff * z_min - S1_cost
    S2_margin = S2_coeff * z_min - S2_cost

    # Since Z<2^76 and L<=1.624Z, 1+L<2^78 and log(1+L)<55.
    assert 78 * log2_upper < 55
    P_coeff = F(13, 16) * F(999, 1000) - shift / sqrt_lower
    P_cost = (786446 + 3 + 2 * logtinv_binary + epsilon_binary
              + F(3, 2) * logM_binary) * log2_upper + 3 * 55
    P_margin = P_coeff * z_min - P_cost

    # log10<7/3; AP coefficient is 2*10^39*(2M)^4*t^-2.
    AP_coeff = (F(999, 1000) - shift / sqrt_lower) / 8192
    AP_cost = ((1 + 3 + 4 * (1 + logM_binary)
                + 2 * logtinv_binary + epsilon_binary) * log2_upper
               + 39 * F(7, 3))
    AP_margin = AP_coeff * z_min - AP_cost
    margins = dict(H1=H1_margin, H2=H2_margin, S1=S1_margin,
                   S2=S2_margin, periodic=P_margin, AP=AP_margin)
    assert all(x > 0 for x in margins.values())
    return {
        "onset_logX": "L - (%s)*sqrtZ" % shift,
        "H_norm_savings": [str(A23), str(A0)],
        "each_of_six_prices_below": "2^-223",
        "total_below": "6*2^-223 < 2^-220",
        "uniform_log_margins_lower": {k: str(v) for k, v in margins.items()},
        "uniform_log_margins_lower_floor": {k: floor(v) for k, v in margins.items()},
        "uniform_argument": (
            "H margins increase with sqrtZ. Other margins have a positive "
            "coefficient times Z after sqrtZ<=Z/2^27; minima at Z=2^55. "
            "1+L<2^78 uses Z<2^76. Every price decreases in C."
        ),
    }


def coefficient_audit():
    # pi>3 suffices for both mixed coefficients.
    assert F(2048, 3) < 2**10
    assert F(1024 * 73, 3) < 2**15
    assert 8 + 864 + 576 < 2**11
    assert 2**13 + 10 < 2**14
    assert 3 * 262144 + 14 == 786446
    return {
        "raw_H_coefficient": "2^10",
        "signed_36_phase_coefficient": "2^15",
        "periodic_and_normalization_coefficient_after_divisor_bound": "2^786446",
        "constant_does_not_bound_AP_main": True,
    }


def ln2_enclosure():
    z = F(1, 3)
    terms = 70
    lower = 2 * sum((z**(2*j+1)/F(2*j+1) for j in range(terms)), F())
    upper = lower + 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return lower, upper


def frozen_point():
    """A concrete exact C0, not a multiplication by a coarse log(2)."""
    Z = 2**55
    L = F(24843179893882023351, 500)
    C = F(49686359756255167)
    E = 71682264820174295
    w = F(273, 1250)
    sqrtfloor = isqrt(Z)
    assert sqrtfloor == 189812531
    assert C - (L-F(83, 500)*sqrtfloor) == F(111, 250)
    lo, hi = ln2_enclosure()
    supplied_lo = F(69314718055994530941723212145817656807550013436025, 10**50)
    assert supplied_lo < lo < hi < supplied_lo + F(1, 10**50)
    assert E * supplied_lo > C
    assert E*lo-C > F(642, 1000)
    cstar = F(967771, 200000)
    t = F(8, 225)/cstar*w
    assert t == F(3328, 2073795)
    assert 0 < t < 1 and 1/t < 2**10
    # This uses the same broad M and t guards as the uniform theorem,
    # keeping the numerical guard independent from any old low table.
    l2u = F(7, 10)
    L_I = L - F(499, 1000)*Z
    assert L_I > 0
    margins = {
        "H1": F(sqrtfloor, 9)-F(2, 3)*(L-C)
              -(13+40+220+F(7, 6)*26000)*l2u,
        "H2": F(2, 5)*sqrtfloor-(L-C)/2
              -(13+40+220+13000)*l2u,
        "S1": F(2, 3)*C-(F(2, 3)+F(1, 2048))*L_I
              -(131090+40+220+F(7, 6)*26000)*l2u,
        "S2": (C-L_I)/2-(19+40+220+13000)*l2u,
        "periodic": C-F(3, 16)*L
              -(786449+40+220+39000)*l2u-3*55,
        "AP": C/8192-(4+4*26001+40+220)*l2u-39*F(7, 3),
    }
    assert all(x > 0 for x in margins.values())
    # The old qbar-based scalable G1 has an additional strictly positive
    # divisor overhead and coefficient. Already C-L<0 refutes that gate.
    old_gate_margin_before_its_positive_overhead = C-L
    assert old_gate_margin_before_its_positive_overhead < 0
    return {
        "Z": Z, "qbar": str(L), "C0": int(C), "binary_exponent_E": E,
        "w": str(w), "Cstar": str(cstar), "t": str(t), "sqrtZ_floor": sqrtfloor,
        "clean_gate_margin": str(C-(L-F(83, 500)*sqrtfloor)),
        "binary_conversion_margin_lower": str(E*supplied_lo-C),
        "binary_conversion_margin_lower_decimal_floor_1e6": floor((E*supplied_lo-C)*10**6),
        "six_log_margins": {k: str(v) for k,v in margins.items()},
        "six_log_margins_floor": {k: floor(v) for k,v in margins.items()},
        "old_qbar_scalable_G1_failure_before_overhead": str(old_gate_margin_before_its_positive_overhead),
        "negative_control_scope": "failure of the former qbar sufficient gate, not a lower bound on actual physical error",
        "full_exception_cap_not_verified_here": True,
    }
