# Separate continuation: the high tag frequencies of a long hard interval

This continuation uses the prerequisites of NOTE.md on the two leg cuts, the original h' selection and the signed outer weights. The leg cuts are independent of the summation tag at each fixed j,r,h'. The original label interval I is now allowed to be long. Write D(J) for the actual signed convolution of the two original Poisson–Kloosterman legs. The claim below applies to one original integer interval I per retained j,r,h', with the same signed endpoint and outer weights as in NOTE.md. It does not pay the entire long interval.

## Exact kernel and gluing

Choose a fixed smooth even cutoff χ supported in (-2,2), equal to 1 on [-1,1]. For B large let χ_B(θ)=χ(Bθ) on the circle, with θ measured near zero. Let k_B(j) be its inverse Fourier coefficients. Then

    sum_j k_B(j)=1,
    sum_j |j k_B(j)| ≪ B.

For the actual hard indicator f=1_I, the exact high tag mask is f_hi=f-k_B*f. Its label norm is bounded by

    ||f_hi||_1 ≤ sum_d |k_B(d)| ||f - f(.-d)||_1 ≪ B.

For I=[a,b] in integers and d>0, the difference is exactly
1_[a,a+d-1] - 1_[b+1,b+d]. The corresponding identity for negative d follows by reversing the shift. The identity also holds when |d| exceeds the length of I. In an adjacent partition of the actual interval, every interior endpoint contribution cancels with its neighbour for each d. Thus this charges the two original ends with no multiplicity for artificial partition edges. The equality is for the weighted signed sum against the actual D(J), for every j,r,h'. All factors multiplying D(J) are unchanged.

## Result and proof

Take B comparable to L_* in the dual-near rectangle. In the mixed rectangle take B comparable to (R/W)L_*, or just to L_* for the additional sqrt(W/R) saving. These are the same scales and depth requirements as in NOTE.md. The original long interval can have any position and length in its actual label support.

- On the good squarefull stratum s_i≤S_0 of NOTE.md, the high Fourier multiplier is (1-χ_B) times the original hard Fourier indicator. On its dyadic arcs, the effective scale L≈1/||θ|| is O(B), independently of the length of I. The multiplier size is O(L). Apply the common-frequency moment proof of (2) directly to these arcs. In particular this step completes the signed high-frequency sum of the entire hard interval at once.
- On the exceptional r class, the actual mask f_hi has label l¹ norm O(B). The original per-label Weil and interval-overlap bounds from NOTE.md can therefore be applied with B in place of a short interval length. Its sparse-r count is unchanged. For the shorter mixed scale the original W/R factor gives the same saving as in NOTE.md.

Thus the high tag part for a long original hard interval costs

    Oε(X^(-3/10+ε) sum_{q_j≤u, retained} ω_j²)

in the dual-near and mixed rectangles. With B comparable to L_* in the mixed rectangle, multiply this by sqrt(W/R). The proof keeps the original 53/77 twist, hard q prefix, both physical endpoints and the full unequal shared prime powers. This is a signed summation result across adjacent tag intervals, with an explicit frequency restriction.

## Exact remaining term

The complementary low mask is f_low=k_B*f. Equivalently the unpaid scalar is the integral of

    χ_B(θ) hat(1_I)(θ) S_+(θ) conjugate(S_-(-θ))

supported in ||θ||≤2/B, with all original outer j,r,h' phases and weights. In particular hat(1_I)(0)=|I|. The low-mask l¹ norm is at least |I| exactly, since its total mass is |I|. A proof using only a uniform per-label bound and a low-mask l¹ estimate therefore cannot reduce the long interval to O(B) tags. This is an obstruction to that procedure. It does not assert a signed lower bound for the native sum.

Do not transfer the high-frequency bound to the low component or to label-dependent leg cuts. Previously separated projection deductions and independent physical endpoint atoms remain separate. This note does not turn the short-interval theorem into a full central estimate.

## Gluing replay

Run python3 -IB check_gluing.py. This loads the pinned exact short-label fixture, retains both original phases and shared layers, and checks the endpoint-difference identities coefficient by coefficient on nine consecutive actual label intervals whose union exceeds the short-label cap near X^(1/100) in the native sample. The identities apply to every shift and therefore to the smooth kernel above by absolute convergence. The replay checks integer algebra, while the spectral bounds remain analytic.
