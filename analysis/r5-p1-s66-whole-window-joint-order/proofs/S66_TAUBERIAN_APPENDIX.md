# s=66: what improves, and what the coarse formula cannot do

This appendix preserves the independently certified s=67 result and records the further s=66 extension. Its complete tail and the separate per-band 3/2 convolution interface have now both been independently checked. The final whole-window statement still explicitly inherits the previously audited physical AP, raw-square, low-history and endpoint theorems; it does not infer those theorems from scalar arithmetic.

## 1. Clean integer parameters and certified complete tail

Use

    Z=37*2^59=21329047835226669056,
    H3=59000^2=3481000000,
    H5=1000^2=1000000,
    Q=lcm(q_Z,L3(H3),L5(H5)).

The hypotheses require max(H3,H5)>=10^9, not both cutoffs >=10^9: the asymmetric prime theorem only needs the larger actual order to exceed 10^9. The original LCM and high-power bounds require each cutoff >=10^6. These conditions hold.

With the original proved constants 12/5 and 391/100, the complete mixed tail obeys

    sum_{(d,P0)=1,d∤Q} rho(d)/d < 2880/10^18.                    (A)

The standard-library verifier `verify_s66_quantile_tail.py` certifies the stronger rational ceiling

    ceil(10^24 * certified_upper_bound) = 2879925343.

The displayed decimal of that upper bound is 2.8799253429008095e-15. No floating-point value is used in the proof.

### The certified integration

Retain the exact two-CDF inverse envelopes from Section 5 of `GLOBAL_ENERGY_AND_TAUBERIAN.md`:

    u3(q)=max(H3,sqrt((q+B3 H3^2)/A3)),
    u5(q)=max(H5,sqrt((q+B5 H5^2)/A5)),
    b(q)=max(u3(q),u5(q)),
    h(q)=max(b(q),(q/(391/100))^(2/3)).

The main integrand is the decreasing function

    Phi((12/5)/(b(q)h(q))^(2/3)),

against the positive measure KZ*dq/(E+q), E=.9999Z. For q from 2^32 to 2^104, divide each interval [2^j,2^(j+1)] into 256 equal subintervals. Every endpoint is an actual integer. On each subinterval [q,q+delta], evaluate the integrand at q, and bound its measure by

    log(1+delta/(E+q))
      <= t-t^2/2+t^3/3,  t=delta/(E+q).

The function is decreasing because both inverse envelopes increase and Phi is increasing throughout this small-amplitude range. Every square root and cube root used in a denominator is rounded downward by exact integer arithmetic. Logarithms are bounded upward by a positive atanh series with a proved geometric remainder. Each summand is rounded upward to a fixed rational grid before summation; denominator growth cannot silently change its sign or rounding direction.

The range [0,2^32] costs at most Phi((12/5)/H^(4/3))*2^32/E, where H=max(H3,H5). For q>=2^104, dropping the retained shifts gives an amplitude at most D*q^(-7/9). Replacing 1/(E+q) by 1/q evaluates its remaining integral explicitly as

    [x/(7/9)]*[a0 log(1/x)+b0+a0], x=D*(2^104)^(-7/9).

The code evaluates this at a certified upper amplitude; the displayed function is increasing throughout the relevant amplitude range. Thus both infinite ends are included.

For the diagonal 1/(k3*k5), the same two-order quantile representation permits u3(q)>=H3 and u5(q)>=sqrt(q/A5). Set Cd=sqrt(A5)/(H3*sqrt(E)); the closed alpha=1/2 calculation bounds the full diagonal integral by

    KZ*r0*Cd*[(a0 log(1/Cd)+b0)*(22/7)+2a0].

This uses the axis-specific large cutoff H3. Replacing it by min(H3,H5) would introduce an unnecessary factor of 3481 at this point.

Finally add the original complete retained-prime high-power charge and 9/Z for the new 3/p baseline. These are the four positive components certified in (A).

## 2. A rigorous obstruction to the coarse closed formula

The unshifted, log-positive-part closed formula used to certify s=67 is convenient but too expensive at s=66. This statement is about that payment rule, not about the true exceptional set or the full quantile integral.

Freeze the #2219 signed allocation, its inverse moments, eta=.99, and its endpoint C0=(693147/10^6)*2^66. Allow any Z>2^64 and any cutoffs satisfying the method's hypotheses and modulus-size constraint, and any w>=beta. If the high tail is paid by the unshifted 7/9 closed formula with constants 12/5 and 391/100, then the total payment exceeds

    830000000 ticks.                                            (B)

`verify_s66_closed_obstruction.py` is an exact certificate. The modulus constraint implies Z<C0/2. Multiplication by the mandatory weight V cancels the logarithmic denominator in the closed tail. Monotonicity of its remaining amplitude gives a high-tail cost alone above 650000000 ticks.

For the signed cost, the verifier retains only the positive initial Euler coefficients from inert primes <=10000 and only the first eight positive terms in each subsequent block. It sets every omitted positive contribution to zero. At the minimum allowed cstar, the differences of successive clipped tail caps form a concrete feasible nonnegative energy vector. The signed bound must dominate its scalar inner product, which exceeds 180000000 ticks. Both lower bounds hold throughout the stated parameter family, so (B) is not an inference from a finite optimization grid.

The certificate's actual displayed lower components are approximately 652621035 and 182740887 ticks. The comparison targets are 755763977 ticks for #2219's best s=68 cap, and 792292770 ticks for the older historical comparison cap. The coarse formula misses both. Statement (B) does not constrain the full quantile integral or an improved signed interface.

## 3. Exploratory diagnostics, clearly separated

Floating optimization of the full quantile integral with the old signed rule found approximately 794408822 ticks near Z=2.15755613e19, H3=3.45001416e9, H5=1.6046e6, w=.13005. This is not an optimized theorem and not a proof of a minimum.

The already proved auxiliary-polynomial rounding permits an intersection constant 2.38254, and the rank-two proof permits 3.909. At the same floating point these constants gave approximately 791342327 ticks. This could cross the older comparison cap, while remaining about 35.58 million ticks above the best s=68 comparison. These exploratory constants are unnecessary for (A), which retains 2.4 and 3.91.

The large remaining cost at s=66 is therefore the signed finite-prefix interface, not an unproved missing mixed-conductor class. Applying the independently established 3/2 convolution estimate on each actual band is a mathematically distinct improvement to that cost. Its transient and whole-window audit is carried out separately. No primitive low shared-clock branch is used here.

## 4. Completed physical interface and resulting quantifier

The separate proof `agent_audit/THREE_HALVES_BAND_INTERFACE.md` applies the existing 3/2 convolution theorem to each whole-conductor band, paying its exact 3-adic transient moment. In a band with reciprocal inert-core mass R and the inherited axis upper bounds d3,d5, it uses

    [sqrt((3/2)(d3+d5))+sqrt((50/9)R)/((9/10)c)]^2.

The last band pays the entire enlarged Q_I, including added order-filter primes. The raw full-Q prefix payment is retained. At the genuine integer parameters in Section 1 and w=13/100, the independent exact replay with the certified input (A) gives

    cstar=1299601/250000,
    t=10400/11696409,
    payment_ceiling=755123149 ticks,
    old_head+payment_ceiling+2=224202340129559.

The individually rounded ledger is

    [3690276,446277441,1,12919120,7573752,284662561,1].

Its sum is not substituted for the ceiling of the total unrounded rational payment. The full-Q logarithmic size margin exceeds 1.75*10^17. The inherited AP theorem is applied at the two physical points X-s and 2X-s for each larger actual shift s, and the fixed endpoint pools give decreasing sufficient payments for every larger X.

Thus, writing E for the project's actual exceptional integers, the combined theorem is

    for every real X>=2^(2^66),
    #(E intersect (X,2X])/[floor(2X)-floor(X)]
      <224202340129559/10^18
      =224.202340129559 ppm.

The integer denominator is not replaced by X. The two inherited boundary ticks and the factor 1+10^(-18) still pay that conversion. The cap is smaller than #2219's s=68 cap by 640828 ticks, while the start is earlier. This is not a pointwise proof of A303656.

This extension does not contradict Section 2: that obstruction fixed both the coarse unshifted closed tail formula and the old signed allocation. The extension uses the full shifted correlated integral and the rigorously improved 3/2 band discrepancy bound.
