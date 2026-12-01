# Transfer the terminal CRT bound to real Sun representations

For the native 3/5 labels, the upper limiting fraction of integers in X<n≤2X with **no** representation n=a²+b²+3^c+5^d, with all four exponents/coordinates nonnegative integers, is **at most 664964/10^9, strictly below 665 per million**. The same bound holds within each fixed residue class modulo 216. This uses the squarefree terminal theorem of [#166, frozen head e758a42](https://github.com/Samsen879/a303656/tree/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665) and the actual Gaussian L² profile of [#208, frozen head 44bbb5b](https://github.com/Samsen879/a303656/tree/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile). The theorem is about a density bound on genuine integers. It does not establish density one, the exact unweighted pair-correlation asymptotic, or pointwise representation.

## Discard split coordinates without requiring a positive infinite product

On Haar target space Z-hat with independent prime coordinates, let H_Q=P_Q*nu_Q be the true common-exponent Gaussian profile, normalized to mean one. Both factors are compatible probability densities under reduction (nu_Q is the distribution of the norm of a pair of uniform residue variables, multiplied by Q). Thus H_Q is a nonnegative martingale along an exhausting divisibility sequence. The Gauss energy in #208 bounds its second moments, giving an L² and almost sure terminal limit H.

If p splits, choose a square root of −1 modulo p^k. The invertible change from (a,b) to (a+ib,a−ib) diagonalizes the norm to a product; choosing the first factor to be a unit gives nu_{p^k}(u)≥1−1/p for every u. For a finite split-prime set T, let F_T be the sigma-algebra of target coordinates outside T. Integrating over T removes exactly its kernels at any finite modulus, since each kernel has mean 1 for each fixed label. Multiplying the pointwise lower bounds and taking L² limits yields
```
H ≥ (product over p in T of (1−1/p)) E(H | F_T).
```
Nonnegativity gives the opposite implication for zeros: on E(H|F_T)=0 one has H=0 almost surely. Hence the zero event is F_T-measurable up to null sets for every finite T.

Let F be the sigma-algebra of all nonsplit coordinates. Enumerate the split primes and increase initial finite sets T. Given F and the coordinates in T, the conditional expectation of the zero event equals its expectation given F alone, by independence of the coordinates in T from the remaining split coordinates conditional on F (the event is F_T-measurable). As T exhausts the splits, this conditional expectation tends to the event indicator. Therefore {H=0} is F-measurable, and is exactly {E(H|F)=0} up to null sets. This step uses only finite positive products, not the potentially vanishing product over all split primes.

## Select a phase and compare with the full squarefree model

Use the 36 evenly weighted phases (c mod 2,d mod 18), arising by conditioning the same Haar exponents that generate the true labels in all rows. First select the parity of c and d to make the dyadic residual 1 mod 8 for odd n, or 2 mod 8 for even n; the four available label residues are all four even classes. The 3^c term is zero modulo 27 in the eventual cycle. If the chosen parity of d gives a unit ternary residual, use any d in that parity. Otherwise, since 5 generates the units mod 27 and each parity gives one residue class mod 3, choose d mod 18 so that n−5^d≡9 mod 27. The phase selection therefore depends only on n mod 216. At any precision ≥3 the dyadic and ternary kernels on this phase are 2 and 4/3 respectively. For the dyadic count use the four square roots of every unit 1 mod 8; for ternary (and any inert p), the nonzero unit kernel is 1+1/p, unchanged by scaling from a fixed even valuation less than the precision.

At a finite cutoff y≥5, project onto the nonsplit target coordinates, through y and with enough low-prime precision. Use any split coordinates as auxiliary target data. Restrict the common-exponent Haar integral in the selected phase to labels surviving ALL of #166's rows, inert modulo p and split modulo p² (at 5 use the eventual zero of 5^d). On those labels every inert residual above 3 is a unit. The resulting lower bound for the nonsplit profile is exactly the following coefficient times the squarefree normalized survivor:
```
(2/27) × product_{5≤p≤y}(1−p^−2) × S_y^SF.
```
Indeed the phase and two low kernels supply (1/36)*2*(4/3)=2/27; the inert survivor normalization multiplies (1−1/p)(1+1/p), and at a split p the Gaussian kernel has been integrated out while the normalization is 1−1/p². No independence of phase labels across rows is used. The explicit product has a positive limiting lower bound. Take an exhausting cutoff-and-depth chain; its projection on nonsplit coordinates tends to E(H|F), while S_y^SF tends to S∞ in the selected phase. The inequalities hold on the full Haar space, including the auxiliary split coordinates. In each of the 216 low-prime cells the conditional distribution of all target coordinates in the squarefree model is unchanged, and the phase is fixed there. Consequently
```
P(H=0) = P(E(H|F)=0) ≤ P(selected S∞=0) < 665/10^6
```
by the phase-uniform terminal bound of #166.

## Return to ordinary integers

Let V_X be the actual normalized weighted Gaussian count in #208 over the window X<n≤2X. Its finite-model error tends to zero in mean square at Q(X)=lcm(1,…,floor sqrt(log log X)). The target residues of actual n in this window are within O(Q(X)/X) in total variation of uniform residues. Along this exhausting Q(X), H_Q converges in L² on Haar space to H. Hence V_X converges in distribution to pi H. Portmanteau for the **closed** set {0} gives limsup P(V_X=0)≤P(H=0), and V_X=0 is precisely absence of an integer representation (taking absolute values of the signed square coordinates if needed).

Run `python3 verify.py` with assertions enabled for the 216-cell phase choice, residue-level checks of the four kernel families, and prime-power pushforward checks. The infinite terminal theorem and the actual L² approximation are the cited prerequisites, not finite experiments. The split-coordinate zero-set lemma is general; the numerical theorem here is only for the 3/5 native phases.

## Independent numeric and residue-slice replay

The independent replay rebuilt #166's complete finite 3,802-row certificate, all 36 phases and both 660,776-row directed-rounded prime tail computations. Its upper enclosure for the zero probability is 0.00066496385275898178…, below 664964/10^9. In the accompanying exact arithmetic check we use upward rational roundings of the finite tail and split product, still proving the same rounded bound. The product over p≥5 of (1−p^−2) is 9/pi², so the limiting comparison gives H^- ≥ (2/(3 pi²)) S∞. Using both valuation-two residues 9 and 18 mod 27, 72 low cells have two matching phases and 144 have nine.

For the conditional real-integer result fix the target cell modulo 216. Eventually 216 divides Q(X). The actual L² error in this cell is at most (216+o(1)) times the whole-window error. Residues of those actual integers modulo Q(X) are equidistributed up to O(Q(X)/X) in total variation on that cell, and the Haar profile converges in L² on the same fixed cell. Portmanteau now applies in each fixed residue class with the same phase-uniform terminal upper bound.
