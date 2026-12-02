# Independent audit of the next-batch rectangle and 27-point block

## Verdict and scope

The local conditional-moment lemmas in
`../agent_endpoint/RECTANGLE_163_811_PROOF.md` and
`../agent_endpoint/CUBE_BLOCK_PROOF.md` pass this independent audit.
The three fresh digits, the posterior uniformity within each fixed old
fiber, the k=1 versus k>=2 branch combination, and the target convex-order
steps all have the required complete-old-history quantifiers.

The new checker `verify_rectangle_cube_independent.py` imports no producer
implementation. It authenticates the insertion ledger, independently proves
primality and multiplicative orders by integer modular powers, checks every
preceding inert row's 3-adic order restrictions, checks all three two-column
subsets and all 810 nonzero coefficient ratios, and recomputes the local
moments with a different integer polynomial convolution. All checks pass.

These lemmas are deliberately outside the frozen s=76 main certificate.
They give new local inverse-moment factors, not a new integer starting
point. The full physical product and its normalization remain separately
certified inputs; any new actual-window threshold needs a new complete gate.

## 1. Joint freshness under an arbitrary complete earlier history

The three consecutive moves really are

    {379,4159}: u digit at 3^3;
    {1783}:     v digit at 3^2;
    {163,811}:  u digit at 3^4.

The independent order calculation gives

    379:(189,7), 4159:(2079,3), 1783:(297,9),
    163:(81,3), 811:(405,45)

for the bases (9,5^18). Before the block, every earlier inert row has
v3(ord9)<=2 and v3(ord5^18)<=1. Thus it does not read any of the three
digits. Haar digits of the same 3-adic coordinate are independent before
they are read; fixing all other exponent coordinates preserves that fact.
No prime-by-prime exponent resampling is involved.

The original selected phase and its physical seed depend only on earlier
targets. They cannot read any of the three fresh exponent digits either.
For any complete earlier target history of positive surviving mass, the
old posterior can be an arbitrary mixture over the remaining fixed fibers,
but each individual fiber retains the independent uniform 27-point grid.

## 2. What is and is not uniform after row 1783

Just before 1783, the highest v mod9 digit is still uniform on three
values in every fixed other-coordinate fiber. The row map is injective
in that digit. Conditioning on its target therefore removes either zero
or one of those values. The posterior within that fiber is uniform on
the surviving subset V, whose size is 2 or 3.

The highest u mod81 digit is unread by all rows through 1783: its u order
has only 3-adic valuation 3. Hence that digit remains uniformly distributed
and independent of V. This proves the exact rectangle F3 x V used in the
two-target lemma.

This statement must not be strengthened to claim that different old fibers
have equal posterior weights, or that the distribution of |V| after fixing
the entire old target history is still an unconditional coupon law. Neither
is needed. The rectangle bound is uniform in V and every coefficient ratio,
and convex Jensen is applied to the arbitrary old-fiber mixture before the
two new targets are exposed.

## 3. Independent check of the rectangle geometry

In F_811 the six ordered nonzero differences between cube roots of unity
are distinct, because the characteristic is neither 2 nor 3. For any fixed
two-column subset and coefficient ratio a, its six labels either are all
distinct or have exactly one pair collision. The exceptional ratios are
precisely plus or minus the three cube roots.

In the exceptional case two of the three u-row deletions leave four
distinct labels, and the remaining deletion leaves one pair and two single
labels. The independent checker verifies this pattern for all 3 subsets
and all 810 ratios, before evaluating the resulting rational moment.
The three-column probability law is the average of its three two-column
laws. Its normalized survival ratio is the same pointwise average for
each pair of targets, so convex Jensen proves the same upper factor.

This justifies the closed rectangular factor for every r>0 and every
native old fiber. At r=10 it is below 247/100.

## 4. The 27-point branch calculation

After targets 379 and 4159, a fixed old fiber leaves k=1,2,3 values of
the lower fresh u digit. Their coupon distribution has the exact integer
coefficients

    ((p-3)(q-3), 3(p+q-5), 6)/(pq),
    p=379, q=4159,

for j=0,1,2 deleted values and k=3-j.

For k>=2, there are N=9k remaining points. The deletion counts at 1783,
163,811 are independent functions of three independent target residues.
Their respective pointwise caps are 3k,3,3, with exact means N/p.
The first cap uses unread u-high multiplicity three; the other two use
injectivity of their 3k u values, coming from the 3-adic order four.

Endpoint chords give the stated two-point convex-order replacements.
Their maximum total deletion is 3k+6<N, so the inverse-power function
is convex and finite throughout the entire comparison interval. No
truncation or positivity assumption is missing.

For k=1, row 1783 has its exact one-coupon factor. After it, the rectangle
lemma applies uniformly to V of size two or three, so multiplication of
these two conditional factors is legitimate.

For each fixed old fiber, first average over the two initial targets and
then over the final three. Only after this operation apply Jensen to the
mixture of fixed-fiber normalized survival ratios, using the posterior
weights from before the five new targets. Those weights are fixed and
independent of the new targets. This order of conditioning is what makes
the k-branch coupon weights valid for an arbitrary old posterior.

## 5. Independent rational results and promotion boundary

The alternative calculation uses closed coupon coefficients and integer
probability-polynomial multiplication, rather than the producer's eight
binary-mask enumeration. It proves

    r=10: F_new<12/5, F_old>829/100;
    r=11: F_new<651/125, F_old>3343/125.

The displayed, non-proof decimal values agree:

    r=10: F_new=2.3700959541402384..., F_old=8.29734687728784...;
    r=11: F_new=5.207521076531639..., F_old=26.744379225423973....

Replacing these particular factors in the explicit original conditional
products gives the claimed K10<7/5 and K11<15/2, provided the separately
certified original product caps K10<24/5 and K11<77/2 are used. This is an
identity between explicit product certificates followed by upper bounds;
it is not multiplication of an arbitrary moment inequality by a guessed
improvement ratio.

No move is reordered, and the target set at the block endpoint is identical
to the old one. Later uniform conditional factors therefore still apply.
The 35803-to-35801 conditional Jensen step and physical-address averages
are unchanged. A claim about s=75, or any new actual integer rate, remains
outside this local audit and must not be inferred from the improved K_r.
