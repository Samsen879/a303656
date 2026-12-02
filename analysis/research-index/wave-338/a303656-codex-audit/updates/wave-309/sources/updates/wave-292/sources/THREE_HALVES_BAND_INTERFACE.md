# Apply the existing 3/2 convolution theorem to every signed band

This is an interface derivation, not a new proof of the 3/2 theorem in#2284.
The raw full-Q prefix payment Phi remains unchanged. Only the signed-band
Gaussian discrepancy bounds change.

## 1. A band of actual whole conductors

Let

    Q_I=216 product_(p in A)p,

where A is any finite set of inert primes at least7. Let C be any collection
of divisors of Q_I. Use the actual prefix lengths L3>3,L5>=1, and the same
two whole exponents at every prime coordinate. For each d in C, set e=v3(d),
and let D3(d),D5(d) be the ordinary counting-L2 squared distances of the two
actual axis probabilities from their respective eventual uniform orbits.

The nonunit version of the existing3/2 theorem, obtained by isolating the
e/L3 transient mass, gives

    ||mu3_d*mu5_d-P3_d*P5_d||_2
       <=sqrt((3/2)(D3(d)+D5(d)))+sqrt(2)*e/L3.

Here5 is a unit at every Q_I-conductor, and e<=3<L3. Applying primitive
Gaussian Parseval, enlarging to all additive characters at each d, and then
Minkowski once in the positive direct-sum space gives

    Phi_C <= [sqrt((3/2)(E3_C+E5_C))+sqrt(2V_C)/L3]^2,
    Ej_C=sum_(d in C) w(d)Dj(d)/d,
    V_C=sum_(d in C) w(d)v3(d)^2/d.

All these sums are over whole conductors. The argument does not split a shared
exponent into independent prime coordinates.

## 2. Exact transient coefficient for the#2219 positive rows

The existing bands classify the squarefree inert core m, and include every
allowed low factor2^v3^e,0<=v,e<=3. Let R be any positive upper bound on the
reciprocal core mass sum_m1/m represented by a row of the existing polynomial
majorant. The exact low-factor sums are

    sum_(v=0..3) w(2^v)/2^v =5/2,
    sum_(e=0..3) e^2/3^e =10/9.

Consequently V_C<=(25/9)R. If the original row construction supplies bounds
E3_C<=d3,E5_C<=d5 at the length lower bound a=(9/10)c, the new valid band
payment is

    d_new=[sqrt((3/2)(d3+d5))+sqrt((50/9)R)/a]^2.     (B)

The original d3 and d5 are retained literally: d3 includes the3-preperiod
correction40R/(9a^2) and evaluates its cyclic envelope at a-3; the5-axis keeps
all four ternary-clock shifts. Formula(B) thus adds the transient norm required
by the convolution comparison without dropping the transient already present
in the axis error. This deliberate overpayment is harmless and explicit.

The existing row method is an upper positive measure, so using its R also
upper-bounds V_C. Overflow bins and the positive exponential tail remain in R.

## 3. The final complete-Q_I band

Write W_I for the existing upper bound on sum_(d|Q_I)w(d)/d. Exact low factors
give V_all=(3/4)W_I_exact<=3W_I/4. The generic original complete-band bound is

    PhiI_old=(50/9)W_I/c+(80/27)W_I/c^2.

Independently, the all-order axis bounds give

    E3_all+E5_all <=W_I[(25/9)/c+(25/27)/c^2]
                  <=PhiI_old/2.

Thus its valid replacement is

    PhiI_new=[sqrt(3PhiI_old/4)+sqrt(3W_I/2)/((9/10)c)]^2.       (F)

This pays the entire enlarged Q_I, including every target prime added by the
full order LCMs. No terminal band is discarded.

## 4. Signed clipping and all-real-X scope

The tail caps R_i for the adaptive signed test, the low-history moments,
the clipped test, and the conditional projections do not change. Substitute
the positive bounds(B),(F) for the old discrepancy bounds in the same
AM--GM/adjacent-pool allocation. The proof therefore still bounds the actual
signed cross term on the whole window.

At fixed Q and all other fixed parameters, each original d3,d5 decreases with
c, and R is independent of c. The extra term sqrt((50/9)R)/a also decreases.
Hence every new band bound decreases. For every larger real X, retain all
certified endpoint discrepancy bounds d_i(c0) themselves as valid constants,
and apply the identical endpoint signed argument. Equivalently, freeze the
certified nondecreasing dual theta at c0. Merely keeping the same pools while
recomputing theta(c) would not suffice, since its feasibility could change.
No monotonicity of the raw finite-prefix remainder itself is asserted.

## 5. A certified arithmetic point for s=66

Freeze the genuine integer parameters

    Z=37*2^59, H3=59000^2, H5=1000^2,
    Q=lcm(q_Z,L3(H3),L5(H5)),
    eta=99/100, w=13/100,
    cstar=1299601/250000, t=10400/11696409.

The full Q logarithmic margin exceeds 1.7503468185721325*10^17.
The new complete mixed-tail theorem, certified by
`../agent_order/verify_s66_quantile_tail.py`, gives the strict inequality

    B_Q < 2880/10^18.

Its actual rational upper bound has ceiling 2879925343 at scale 10^24.
A separate implementation with different partition, roots, logs and weights,
`../root_s66_tail_certificate.py`, also passes (ceiling 2878657486 at the
same scale). These are two complete positive integral bounds; neither
assertion uses floating numerical quadrature.

The self-contained independent exact gate `independent_s66_gate.py` yields

    ledger ceilings =
    [3690276,446277441,1,12919120,7573752,284662561,1],
    ceiling of total payment = 755123149,
    cap numerator = 224202340129559.

The numerator is over 10^18 for the proportion, equivalently a cap of
224.202340129559 ppm. It is below the inherited s=68 cap
224.202340770387 ppm by 0.000000640828 ppm. The total is rounded once;
the sum of the separately rounded displayed ledger entries is intentionally
slightly larger.

The quantified statement uses every real X >= 2^(2^66), this fixed full Q,
both physical endpoints X-t and 2X-t, and the actual integer denominator
floor(2X)-floor(X). The logarithmic and floor requirements are checked at
the endpoint and remain valid on the entire half-line. In the signed argument,
the whole endpoint d_i(c0) bounds (or its feasible dual theta) are frozen. The final physical
bridge and full-Q extension are documented in `FULL_Q_WINDOW_AUDIT.md`.
The inherited analytic ingredients remain dependencies; the arithmetic gate
alone does not substitute for their proofs.

The s=67 result does not depend on this additional signed-band extension.
