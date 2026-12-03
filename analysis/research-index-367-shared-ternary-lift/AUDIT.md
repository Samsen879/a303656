# Shared 3-adic projection correction returns at the actual T=19 window

This extends the conditional Haar projection audit without using the earlier r=2 example. For the original schedule Q(T)=lcm(1,…,T), T=floor(sqrt(log log X)), the refinement error is identically zero throughout **9<=T<=18**. It becomes positive on the native r=11 slice at **T=19**. When **T>=27**, 216 divides Q and the refinement is the identity. Thus this correction on a fixed slice need not decrease as the original shared modulus grows. This concerns the conditional projection error, with the terminal Haar tail and the real Gaussian comparison kept separate.

The original kernel and analytic inputs are pinned at [#208](https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md) and [#212](https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md). The finite computations below do not change [#367](https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/README.md)'s limiting caps or give an effective onset.

## Fresh ternary lift through T=18

Use the original prior: the two exponents separately uniform on their true eventual whole-modulus cycles, and each kept common across every coordinate. Write nu_m for the Gaussian residue density with average one. Norm kernels factor under CRT. At T=9..18, Q contains 8 and 9, and L=lcm(216,Q)=3Q only raises 9 to 27. The 3-axis remains zero at both ternary depths, with unchanged outer period. The 5-axis at 5 is eventually zero. At all the other outer prime powers the 5-order has 3-adic valuation at most one, since those powers divide 16*7*11*13*17. The whole 5-axis period at Q is therefore divisible by 6 but not 9. The lift to L triples the period. Fix any old exponent address: its three lifts are exactly the three possible 5-label residues mod 27 above that old residue mod 9. The outer Gaussian factors are unchanged, and averaging the ternary factors gives nu_9 by pushforward of the norm law. Thus H_L(n)=H_Q(n) at every target.

At T=19 the actual order of 5 at 19 is 9. The same digit in its ternary lift is now read at 19. Both exponent periods at Q and L are 720, so there is no extra independent 5-digit. We use the genuine window X=2^(2^550), whose schedule has T=19. The points X=2^(2^500) and X=2^(2^1100) give T=18 and T=27 respectively. These assertions follow from 2/3<log 2<7/10 and −1<log(log 2)<0, verified in the replay.

## Native shared-clock witness

At T=19, Q=232792560 and L=698377680. Fix the outer target to 11 modulo L/19 and vary the target s modulo 19. This gives 19 actual addresses of the r=11 slice of the L-grid. Write D_s=H_L(t_s)−H_Q(t_s).

The local ternary density difference on the true 5-cycle is 1/3, 1/3, −2/3 for d=5,11,17 mod 18 respectively, and zero elsewhere. With 19 omitted, the common outer period is 240 on both axes. Lifting d by 240 preserves the outer data and cycles the three signed coefficients because 240=6 mod 18. Hence the outer signed mass is zero. At 19 the norm density for residue x is 20/19−1[x=0], so after summing the constant part away, only the signed hit mass of the genuine common label remains. Verify.py contracts this signed hit mass using 9,600 outer exponent pairs and their real 19-lifts. In particular it does not replace the shared digit by an independent draw.

The resulting exact values include D_1=512203/55135080 and D_3=−66719/13783770. The sum of D_s on this fibre is zero; the sum of D_s² is 6700482521/12990927549600. Averaging over the **full** r=11 slice, which has 3233230 cells, yields a Haar squared-correction lower bound of 6700482521/42002656681193208000. This is enough to detect positive transport cost with zero Haar signed mean on that fibre. It is a lower bound from a single outer fibre, not an enumeration of the other slice cells.

## Exact physical window remainder

For this same X, modular powering gives X=L*A+634954336 with an integer A. The total window population is floor(2X)−floor(X). The full slice denominator is
```
N_11 = floor((2X−11)/216) − floor((X−11)/216)
     = 3233230*A+2939603 .
```
For each chosen address t_s, its actual count is floor((2X−t_s)/L)−floor((X−t_s)/L). This admits the upper atom and excludes the lower atom. The s=1 and s=3 representatives are 257297051 and 624864251, receiving respectively A+1 and A occurrences. Completing all 19 such counts, the contribution of this fibre to the finite signed slice mean is
```
109817 / (13783770*N_11)
```
and its contribution to the finite mean squared correction is
```
(A*6700482521/12990927549600 + 733485554437/1519938523303200) / N_11 .
```
These expressions use the full physical slice denominator. The cancellation on complete turns does not cancel the last turn. The counts, corrections and scope are profile arithmetic. They do not imply a finite estimate for the exception count.

## Replay

`python3 -B verify.py | diff -u EXPECTED.txt -` and `sha256sum -c SHA256SUMS.txt`. Three optional arguments, in ANCHORS.json order, verify the immutable public proof blobs. The replay uses only the Python standard library.
